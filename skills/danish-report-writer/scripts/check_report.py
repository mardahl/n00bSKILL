#!/usr/bin/env python3
"""Statisk tjek af en rapportarbejdsmappe.

Brug: python3 scripts/check_report.py <arbejdsmappe> [--final]

Exit: 0 = ingen blokerende fund, 1 = blokerende fund, 2 = fejl i arbejdsmappen.
Kun stdlib. Læser brief.md, status.md, rapport.md, fakta.md og kilder.md.
Skriver kun tjek.md (sektionen "## Statisk tjek").
"""

from __future__ import annotations

import argparse
import os
import re
import stat
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

MAX_BYTES = 10 * 1024 * 1024
STATIC_HEADING = "## Statisk tjek"

FACT_MARKER_RE = re.compile(r"<!--\s*F\d+\s*-->")
COMMENT_START = "<!--"
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
FAKTA_ID_RE = re.compile(r"F\d+")
KILDE_RE = re.compile(r"^\s*-\s*\[@([A-Za-z0-9_-]+)\]\s*(.*?)\s*$")
TABLE_SEP_RE = re.compile(r"^:?-+:?$")
UNCLOSED_FENCE_MSG = "Kodeblok er ikke lukket. Luk den, ellers kan tjekket ikke læse resten korrekt."


class WorkspaceError(Exception):
    def __init__(self, message_da: str) -> None:
        super().__init__(message_da)
        self.message_da = message_da


@dataclass
class Finding:
    rule: str
    blocking: bool
    location: str
    message: str


@dataclass
class Workspace:
    brief: Dict[str, str]
    status: Dict[str, str]
    rapport: str
    fakta: Optional[Dict[str, Dict[str, str]]]
    kilder: Optional[Dict[str, str]]
    status_text: str


def parse_header(text: str) -> Dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    header: Dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return header
        if ":" in line:
            key, _, value = line.partition(":")
            key = key.strip()
            if key:
                header[key] = value.strip()
    return {}


def _scan_fences(lines: List[str]) -> Tuple[List[bool], Optional[int]]:
    """Markerer linjer i fenced kode. Returnerer (maske, 1-baseret linje for første ulukkede fence)."""
    mask = [False] * len(lines)
    i = 0
    n = len(lines)
    while i < n:
        m = FENCE_RE.match(lines[i])
        if not m:
            i += 1
            continue
        fence = m.group(1)
        close = None
        for j in range(i + 1, n):
            stripped = lines[j].strip()
            if stripped.startswith(fence) and set(stripped) <= {fence[0]}:
                close = j
                break
        if close is None:
            return mask, i + 1
        for k in range(i, close + 1):
            mask[k] = True
        i = close + 1
    return mask, None


def find_unclosed_fence(text: str) -> Optional[int]:
    return _scan_fences(text.splitlines())[1]


def strip_code(text: str) -> str:
    lines = text.splitlines()
    mask, _ = _scan_fences(lines)
    out: List[str] = []
    for line, in_code in zip(lines, mask):
        if in_code:
            out.append("")
        else:
            out.append(INLINE_CODE_RE.sub(lambda m: " " * len(m.group(0)), line))
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def _table_cells(line: str) -> Optional[List[str]]:
    stripped = line.strip()
    if not stripped.startswith("|"):
        return None
    body = stripped[1:]
    if body.endswith("|"):
        body = body[:-1]
    return [cell.strip() for cell in body.split("|")]


def parse_fakta(text: str) -> Dict[str, Dict[str, str]]:
    header: Optional[List[str]] = None
    result: Dict[str, Dict[str, str]] = {}
    for line in text.splitlines():
        cells = _table_cells(line)
        if cells is None:
            continue
        if header is None:
            if cells and cells[0] == "ID":
                header = cells
            continue
        if all(TABLE_SEP_RE.match(c) for c in cells if c):
            continue
        if not cells or not FAKTA_ID_RE.fullmatch(cells[0]):
            continue
        row = {name: (cells[i] if i < len(cells) else "") for i, name in enumerate(header)}
        result[cells[0]] = row
    return result


def parse_kilder(text: str) -> Dict[str, str]:
    entries: Dict[str, str] = {}
    for line in text.splitlines():
        m = KILDE_RE.match(line)
        if m:
            entries[m.group(1)] = m.group(2)
    return entries


def _is_within(path: Path, root: Path) -> bool:
    return path == root or root in path.parents


def _read_text(path: Path, name: str) -> Optional[str]:
    """Læs en fil sikkert. Returnerer None hvis filen ikke findes."""
    if not os.path.lexists(path):
        return None
    if os.path.islink(path):
        raise WorkspaceError(f"{name} er et symlink. Det må ikke bruges.")
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
    try:
        fd = os.open(path, flags)
    except OSError:
        raise WorkspaceError(f"{name} kunne ikke læses.")
    try:
        with os.fdopen(fd, "rb") as fh:
            st = os.fstat(fh.fileno())
            if not stat.S_ISREG(st.st_mode):
                raise WorkspaceError(f"{name} er ikke en almindelig fil.")
            if st.st_size > MAX_BYTES:
                raise WorkspaceError(f"{name} er større end 10 MB.")
            data = fh.read(MAX_BYTES + 1)
    except OSError:
        raise WorkspaceError(f"{name} kunne ikke læses.")
    if len(data) > MAX_BYTES:
        raise WorkspaceError(f"{name} er større end 10 MB.")
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        raise WorkspaceError(f"{name} er ikke gyldig UTF-8.")


def load_workspace(path: Path, cwd: Path) -> Workspace:
    path = Path(path)
    if os.path.islink(path):
        raise WorkspaceError("Arbejdsmappen må ikke være et symlink.")
    try:
        resolved = path.resolve(strict=True)
    except (FileNotFoundError, RuntimeError):
        raise WorkspaceError(f"Arbejdsmappen findes ikke: {path}")
    if not resolved.is_dir():
        raise WorkspaceError(f"Arbejdsmappen er ikke en mappe: {path}")
    cwd_resolved = Path(cwd).resolve(strict=True)
    if not _is_within(resolved, cwd_resolved):
        raise WorkspaceError("Arbejdsmappen skal ligge under den aktuelle mappe.")

    rapport = _read_text(resolved / "rapport.md", "rapport.md")
    if rapport is None:
        raise WorkspaceError("rapport.md mangler i arbejdsmappen.")
    brief_text = _read_text(resolved / "brief.md", "brief.md")
    status_text = _read_text(resolved / "status.md", "status.md")
    fakta_text = _read_text(resolved / "fakta.md", "fakta.md")
    kilder_text = _read_text(resolved / "kilder.md", "kilder.md")

    return Workspace(
        brief=parse_header(brief_text) if brief_text is not None else {},
        status=parse_header(status_text) if status_text is not None else {},
        rapport=rapport,
        fakta=parse_fakta(fakta_text) if fakta_text is not None else None,
        kilder=parse_kilder(kilder_text) if kilder_text is not None else None,
        status_text=status_text if status_text is not None else "",
    )


def rule_e07(ws: Workspace, final: bool) -> List[Finding]:
    findings: List[Finding] = []
    unclosed = find_unclosed_fence(ws.rapport)
    if unclosed is not None:
        findings.append(
            Finding(
                rule="E07",
                blocking=True,
                location=f"rapport.md:{unclosed}",
                message=UNCLOSED_FENCE_MSG,
            )
        )
    text = strip_code(ws.rapport)
    pos = text.find(COMMENT_START)
    while pos != -1:
        if not FACT_MARKER_RE.match(text, pos):
            line = text.count("\n", 0, pos) + 1
            findings.append(
                Finding(
                    rule="E07",
                    blocking=True,
                    location=f"rapport.md:{line}",
                    message="HTML-kommentar, der ikke er et faktamarkør (<!-- F<nummer> -->). Fjern den.",
                )
            )
        pos = text.find(COMMENT_START, pos + len(COMMENT_START))
    return findings


RULES: List[Callable[[Workspace, bool], List[Finding]]] = [rule_e07]


def run_checks(ws: Workspace, final: bool) -> List[Finding]:
    findings: List[Finding] = []
    for rule in RULES:
        findings.extend(rule(ws, final))
    return findings


def render_findings(findings: List[Finding]) -> str:
    lines = [STATIC_HEADING, ""]
    if not findings:
        lines.append("Ingen fund.")
    for f in findings:
        level = "BLOKERENDE" if f.blocking else "RÅD"
        lines.append(f"- [{f.rule}] {level} {f.location}: {f.message}")
    return "\n".join(lines) + "\n"


def write_tjek(path: Path, section: str) -> None:
    path = Path(path)
    try:
        _write_tjek(path, section)
    except OSError:
        raise WorkspaceError("tjek.md kunne ikke skrives.")


def _write_tjek(path: Path, section: str) -> None:
    if os.path.islink(path):
        raise WorkspaceError("tjek.md er et symlink. Det må ikke skrives.")
    existed = os.path.lexists(path)
    existing = _read_text(path, "tjek.md")
    body = section.rstrip("\n") + "\n"

    if existing is None:
        new_text = body
    else:
        lines = existing.splitlines(keepends=True)
        start = next((i for i, l in enumerate(lines) if l.rstrip("\r\n") == STATIC_HEADING), None)
        if start is None:
            prefix = existing if existing.endswith("\n") or not existing else existing + "\n"
            new_text = (prefix + "\n" if prefix else "") + body
        else:
            end = next(
                (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
                len(lines),
            )
            replacement = body + ("\n" if end < len(lines) else "")
            new_text = "".join(lines[:start]) + replacement + "".join(lines[end:])

    fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=".tjek-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as fh:
            fh.write(new_text)
        if existed:
            os.chmod(tmp, stat.S_IMODE(os.stat(path).st_mode))
        else:
            os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        if os.path.lexists(tmp):
            os.unlink(tmp)
        raise


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Statisk tjek af rapportarbejdsmappe.")
    parser.add_argument("workspace")
    parser.add_argument("--final", action="store_true")
    args = parser.parse_args(argv)
    ws_path = Path(args.workspace)
    try:
        ws = load_workspace(ws_path, cwd=Path.cwd())
        findings = run_checks(ws, args.final)
        section = render_findings(findings)
        write_tjek(ws_path.resolve(strict=True) / "tjek.md", section)
    except WorkspaceError as err:
        print(err.message_da, file=sys.stderr)
        return 2
    sys.stdout.write(section)
    return 1 if any(f.blocking for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
