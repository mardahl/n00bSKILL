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
KILDE_RE = re.compile(r"^\s*-\s*\[@([A-Za-z0-9_-]+)\]\s*(.*)$")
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


def _unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1].strip()
    return value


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
                header[key] = _unquote(value.strip())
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
            entries[m.group(1)] = m.group(2).strip()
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
    cwd_resolved = Path(cwd).resolve(strict=True)
    rel: Optional[Path] = None
    bases = [Path(os.path.normpath(str(cwd))), cwd_resolved]
    for base in bases:
        candidate = Path(os.path.normpath(str(path if path.is_absolute() else base / path)))
        try:
            rel = candidate.relative_to(base)
            break
        except ValueError:
            pass
        # Absolut sti via en symlinket forfader over cwd (fx /var -> /private/var på macOS).
        for anc in candidate.parents:
            if os.path.realpath(anc) == str(cwd_resolved):
                rel = candidate.relative_to(anc)
                break
        if rel is not None:
            break
    if rel is None:
        raise WorkspaceError("Arbejdsmappen skal ligge under den aktuelle mappe.")
    if rel == Path("."):
        raise WorkspaceError("Arbejdsmappen må ikke være den aktuelle mappe.")
    current = cwd_resolved
    for part in rel.parts:
        current = current / part
        if os.path.islink(current):
            raise WorkspaceError("Arbejdsmappen er eller indeholder et symlink.")
    try:
        resolved = current.resolve(strict=True)
    except (FileNotFoundError, RuntimeError):
        raise WorkspaceError(f"Arbejdsmappen findes ikke: {path}")
    if not resolved.is_dir():
        raise WorkspaceError(f"Arbejdsmappen er ikke en mappe: {path}")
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


HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
CAPTION_RE = re.compile(r"^\s*[*_]*(Tabel|Figur)\s+(\d+(?:\.\d+)*)[*_]*\s*:", re.IGNORECASE)
NUMBERED_RE = re.compile(r"^\d+(?:\.\d+)*\.?\s+")
MARKER_ID_RE = re.compile(r"<!--\s*(F\d+)\s*-->")
CITE_RE = re.compile(r"\[(@[^\[\]\n]*)\]")
CITE_KEY_RE = re.compile(r"@([A-Za-z0-9_-]+)")
NUMBER_RE = re.compile(
    r"(?<!\w)(?<!\d[.,])(\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?)(?:(\s?%))?(?!\w)"
)
MONTHS = (
    "januar|februar|marts|april|maj|juni|juli|august|september|oktober|november|december"
    "|jan|feb|mar|apr|jun|jul|aug|sept|sep|okt|nov|dec"
)
E02_EXCLUDE_RES = [
    re.compile(r"https?://\S+|www\.\S+", re.IGNORECASE),
    re.compile(r"(?<!§)§{1,2}\s*\d+[a-z]?"),
    re.compile(r"\b(?:stk|nr)\.\s*\d+", re.IGNORECASE),
    re.compile(r"\b[A-Za-zÆØÅæøå]+-\d+\b"),
    re.compile(r"\b\d{1,2}\.[ \t]+(?=[a-zæøå])"),
    re.compile(r"\b\d{1,2}\.\d{1,2}\.(?:\d{4}|\d{2})\b"),
    re.compile(r"\bkl\.?\s*\d{1,2}[.:]\d{2}\b", re.IGNORECASE),
    re.compile(r"\b(?:19|20)\d\d\s*[/–-]\s*(?:(?:19|20)\d\d|\d\d)\b"),
    re.compile(r"\b(?:ISO|DS|EN)\s*\d+(?:[:-]\d+)*\b"),
    re.compile(r"\b(?:version\s+|v)\d+(?:\.\d+)*\b", re.IGNORECASE),
    re.compile(r"\b(?:bilag|tabel|figur)\s+\d+", re.IGNORECASE),
    re.compile(r"\bs\.\s*\d+(?:\s*[-–]\s*\d+)?", re.IGNORECASE),
    re.compile(r"\b(?:afsnit|kapitel|sektion)\s+\d+(?:\.\d+)*", re.IGNORECASE),
    re.compile(r"\b\d{1,2}\.\s*(?:" + MONTHS + r")\b\.?", re.IGNORECASE),
    re.compile(r"^\s*(?:[-*+]\s+)?\d{1,2}[.)](?=\s)", re.MULTILINE),
]
YEAR_RE = re.compile(r"(?:19|20)\d\d")
BAD_SOURCE_RE = re.compile(
    r"google\.[a-z.]+/search|images\.google|chatgpt|chat\.openai|claude\.ai|gemini\.google"
    r"|copilot\.microsoft|bing\.com/search|billedsøgning",
    re.IGNORECASE,
)
ABBREV_RE = re.compile(r"\b[A-ZÆØÅ]{2,6}\b")
ABBREV_ALLOW = {"EU", "DK", "FN", "USA", "OK", "PDF"}
XREF_RE = re.compile(r"\b(?:se afsnit|jf\. afsnit|se kapitel|se bilag)\b", re.IGNORECASE)
BILAG_HEADING_RE = re.compile(r"^bilag\s+(\d+)\b", re.IGNORECASE)


def _mode(ws: Workspace) -> str:
    return ws.brief.get("mode", "").strip().lower()


def _blank(pattern: "re.Pattern[str]", text: str) -> str:
    """Erstat match med mellemrum, men bevar linjeskift (linjetal ændres ikke)."""
    return pattern.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), text)


def _lineno(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def _headings(stripped: str) -> List[Tuple[int, int, str]]:
    result: List[Tuple[int, int, str]] = []
    for i, line in enumerate(stripped.splitlines(), start=1):
        m = HEADING_RE.match(line)
        if m:
            result.append((i, len(m.group(1)), m.group(2).rstrip().rstrip("#").strip()))
    return result


def _blocks(stripped: str, split_rows: bool) -> List[List[Tuple[int, str]]]:
    """Afsnit som lister af (linjenummer, tekst). Overskrifter og tomme linjer skiller afsnit."""
    blocks: List[List[Tuple[int, str]]] = []
    current: List[Tuple[int, str]] = []
    for i, line in enumerate(stripped.splitlines(), start=1):
        if not line.strip() or HEADING_RE.match(line):
            if current:
                blocks.append(current)
                current = []
            continue
        if split_rows and line.strip().startswith("|"):
            if current:
                blocks.append(current)
                current = []
            blocks.append([(i, line)])
            continue
        current.append((i, line))
    if current:
        blocks.append(current)
    return blocks


def _body_text(stripped: str) -> str:
    """Brødtekst: uden overskrifter og billedtekster, linjetal bevaret."""
    lines = []
    for line in stripped.splitlines():
        lines.append("" if HEADING_RE.match(line) or CAPTION_RE.match(line) else line)
    return "\n".join(lines)


def _norm_heading(text: str) -> str:
    """Små bogstaver uden omsluttende */_, forudgående afsnitsnummer og afsluttende kolon."""
    t = text.strip().strip("*_ \t")
    t = NUMBERED_RE.sub("", t, count=1).strip("*_ \t")
    return t.rstrip(":").strip().lower()


def rule_q04(ws: Workspace, final: bool) -> List[Finding]:
    raw = ws.brief.get("required_sections")
    if raw is None:
        return [Finding("Q04", False, "brief.md", "required_sections mangler i brief.md. Tjek af obligatoriske afsnit er sprunget over.")]
    required = [s.strip() for s in raw.split(";") if s.strip()]
    present = {_norm_heading(h[2]) for h in _headings(strip_code(ws.rapport))}
    findings = []
    for item in required:
        # "A|B|C": ét af alternativerne skal findes som overskrift.
        alts = [a.strip() for a in item.split("|") if a.strip()]
        if not alts or any(a.lower() in present for a in alts):
            continue
        label = " | ".join(alts) if len(alts) > 1 else alts[0]
        findings.append(Finding("Q04", True, "rapport.md", f"Obligatorisk afsnit mangler: {label}."))
    return findings


def rule_e01(ws: Workspace, final: bool) -> List[Finding]:
    advisory = _mode(ws) != "write"
    if ws.fakta is None:
        blocking = _mode(ws) == "write"
        return [Finding("E01", blocking, "fakta.md", "fakta.md mangler. Faktamarkører kan ikke tjekkes.")]
    text = strip_code(ws.rapport)
    findings: List[Finding] = []
    seen = set()
    for m in MARKER_ID_RE.finditer(text):
        fid = m.group(1)
        if fid in ws.fakta or fid in seen:
            continue
        seen.add(fid)
        findings.append(
            Finding("E01", not advisory, f"rapport.md:{_lineno(text, m.start())}", f"Faktamarkør {fid} findes ikke i fakta.md.")
        )
    return findings


def _numbers_in(text: str) -> List[str]:
    for rx in E02_EXCLUDE_RES:
        text = rx.sub(" ", text)
    found: List[str] = []
    for m in NUMBER_RE.finditer(text):
        num, pct = m.group(1), m.group(2)
        if not pct and YEAR_RE.fullmatch(num):
            continue
        found.append(num + (" %" if pct else ""))
    return found


def rule_e02(ws: Workspace, final: bool) -> List[Finding]:
    advisory = _mode(ws) != "write" or ws.fakta is None
    stripped = strip_code(ws.rapport)
    findings: List[Finding] = []
    for block in _blocks(stripped, split_rows=True):
        raw = "\n".join(t for _, t in block if not CAPTION_RE.match(t))
        if FACT_MARKER_RE.search(raw):
            continue
        cleaned = CITE_RE.sub(" ", FACT_MARKER_RE.sub(" ", raw))
        nums = _numbers_in(cleaned)
        if not nums:
            continue
        line = block[0][0]
        for ln, t in block:
            if _numbers_in(CITE_RE.sub(" ", FACT_MARKER_RE.sub(" ", t))):
                line = ln
                break
        if advisory:
            msg = "Tal at kontrollere mod kilde: " + ", ".join(nums) + "."
        else:
            msg = "Tal uden faktamarkør i samme afsnit eller tabelrække: " + ", ".join(nums) + "."
        findings.append(Finding("E02", not advisory, f"rapport.md:{line}", msg))
    return findings


def _cited_keys(text: str) -> List[Tuple[str, int]]:
    out: List[Tuple[str, int]] = []
    for m in CITE_RE.finditer(text):
        line = _lineno(text, m.start())
        for km in CITE_KEY_RE.finditer(m.group(1)):
            out.append((km.group(1), line))
    return out


def rule_e03(ws: Workspace, final: bool) -> List[Finding]:
    cited = _cited_keys(strip_code(ws.rapport))
    if ws.kilder is None:
        if not cited:
            return []
        return [Finding("E03", True, f"rapport.md:{cited[0][1]}", "Der er henvisninger, men kilder.md mangler.")]
    findings: List[Finding] = []
    seen = set()
    for key, line in cited:
        if key not in ws.kilder and key not in seen:
            seen.add(key)
            findings.append(Finding("E03", True, f"rapport.md:{line}", f"Henvisning [@{key}] findes ikke i kilder.md."))
    used = {k for k, _ in cited}
    for key in ws.kilder:
        if key not in used:
            findings.append(Finding("E03", True, "kilder.md", f"Kilden [@{key}] bruges ikke i rapporten."))
    return findings


def rule_e04(ws: Workspace, final: bool) -> List[Finding]:
    if not ws.kilder:
        return []
    return [
        Finding("E04", True, "kilder.md", f"Kilden [@{key}] er en søgemaskine eller AI-tjeneste, ikke en kilde.")
        for key, entry in ws.kilder.items()
        if BAD_SOURCE_RE.search(entry)
    ]


def rule_e05(ws: Workspace, final: bool) -> List[Finding]:
    text = strip_code(ws.rapport)
    findings: List[Finding] = []
    pos = text.find("[MANGLER:")
    while pos != -1:
        findings.append(
            Finding("E05", final, f"rapport.md:{_lineno(text, pos)}", "Markeret som manglende ([MANGLER: …]). Løs det før aflevering.")
        )
        pos = text.find("[MANGLER:", pos + 1)
    return findings


def rule_l02(ws: Workspace, final: bool) -> List[Finding]:
    text = _blank(CITE_RE, _blank(FACT_MARKER_RE, _body_text(strip_code(ws.rapport))))
    findings: List[Finding] = []
    seen = set()
    for m in ABBREV_RE.finditer(text):
        tok = m.group(0)
        if tok in seen or tok in ABBREV_ALLOW:
            continue
        seen.add(tok)
        start = max(text.rfind(c, 0, m.start()) for c in ".!?\n") + 1
        ends = [e for e in (text.find(c, m.end()) for c in ".!?\n") if e != -1]
        end = min(ends) if ends else len(text)
        if "(" not in text[start:end]:
            findings.append(
                Finding("L02", False, f"rapport.md:{_lineno(text, m.start())}", f"Forkortelsen {tok} er ikke forklaret ved første brug.")
            )
    return findings


def _mentions(text: str, kind: str, num: str) -> bool:
    return re.search(r"\b" + kind + r"\s+" + re.escape(num) + r"(?!\w|\.\d)", text, re.IGNORECASE) is not None


def rule_l04(ws: Workspace, final: bool) -> List[Finding]:
    stripped = strip_code(ws.rapport)
    blocks = _blocks(stripped, split_rows=False)
    texts = ["\n".join(t for _, t in b if not CAPTION_RE.match(t)) for b in blocks]
    findings: List[Finding] = []
    for idx, block in enumerate(blocks):
        for ln, t in block:
            m = CAPTION_RE.match(t)
            if not m:
                continue
            kind, num = m.group(1).lower(), m.group(2)
            near = texts[max(0, idx - 1) : idx + 2]
            label = f"{m.group(1).capitalize()} {num}"
            if any(_mentions(x, kind, num) for x in near):
                continue
            if any(_mentions(x, kind, num) for x in texts):
                findings.append(
                    Finding("L04", False, f"rapport.md:{ln}", f"{label} nævnes i teksten, men ikke ved siden af billedteksten.")
                )
            else:
                findings.append(Finding("L04", True, f"rapport.md:{ln}", f"{label} henvises ikke til i teksten."))
    return findings


def rule_l07(ws: Workspace, final: bool) -> List[Finding]:
    text = strip_code(ws.rapport)
    return [
        Finding("L07", False, f"rapport.md:{_lineno(text, m.start())}", f"Krydshenvisning «{m.group(0)}». Tjek at målet findes.")
        for m in XREF_RE.finditer(text)
    ]


def rule_l08(ws: Workspace, final: bool) -> List[Finding]:
    stripped = strip_code(ws.rapport)
    heads = _headings(stripped)
    appendices = [(ln, lvl, m.group(1)) for ln, lvl, txt in heads for m in [BILAG_HEADING_RE.match(txt)] if m]
    if not appendices:
        return []
    total = len(stripped.splitlines())
    start, end = appendices[0][0], total + 1
    for ln, lvl, txt in heads:
        if lvl <= 2 and txt.lower() == "bilag":
            start = ln
            end = next((l2 for l2, v2, _ in heads if l2 > ln and v2 <= lvl), total + 1)
            break
    lines = _body_text(stripped).splitlines()
    outside = "\n".join(t for i, t in enumerate(lines, start=1) if i < start or i >= end)
    return [
        Finding("L08", True, f"rapport.md:{ln}", f"Bilag {num} nævnes ikke i brødteksten.")
        for ln, _, num in appendices
        if not _mentions(outside, "bilag", num)
    ]


def rule_i02(ws: Workspace, final: bool) -> List[Finding]:
    if ws.brief.get("ai_declaration", "").strip().lower() != "ja":
        return []
    for line in ws.status_text.splitlines():
        m = HEADING_RE.match(line)
        if m and m.group(2).rstrip().rstrip("#").strip().lower() == "ai-hjælp":
            return []
    return [Finding("I02", False, "status.md", "AI-erklæring er sat til ja, men status.md har ingen overskrift «AI-hjælp».")]


RULES: List[Callable[[Workspace, bool], List[Finding]]] = [
    rule_e07, rule_q04, rule_e01, rule_e02, rule_e03, rule_e04, rule_e05,
    rule_l02, rule_l04, rule_l07, rule_l08, rule_i02,
]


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
    try:
        st_link = os.lstat(path)
    except FileNotFoundError:
        st_link = None
    if st_link is not None and stat.S_ISLNK(st_link.st_mode):
        raise WorkspaceError("tjek.md er et symlink. Det må ikke skrives.")
    existed = st_link is not None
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
            os.chmod(tmp, stat.S_IMODE(st_link.st_mode))
        else:
            os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        if os.path.lexists(tmp):
            os.unlink(tmp)
        raise


EXPECTED_FAIL_RULES = {"E02", "E03", "E04", "L04", "L08", "Q04"}


def selftest(fixtures_dir: Path) -> bool:
    """Kør tjekket på de medfølgende eksempler. Skriver ingen filer."""
    fixtures_dir = Path(fixtures_dir)
    try:
        pass_ws = load_workspace(fixtures_dir / "pass", cwd=fixtures_dir)
        fail_ws = load_workspace(fixtures_dir / "fail", cwd=fixtures_dir)
    except WorkspaceError as err:
        print(f"Selvtest fejlede: {err.message_da}")
        return False
    pass_rules = {f.rule for f in run_checks(pass_ws, True) if f.blocking}
    fail_rules = {f.rule for f in run_checks(fail_ws, True) if f.blocking}
    ok = True
    if pass_rules:
        ok = False
        print("Selvtest fejlede: godkendt eksempel har blokerende fund: " + ", ".join(sorted(pass_rules)))
    else:
        print("Godkendt eksempel: ingen blokerende fund (som forventet).")
    if fail_rules != EXPECTED_FAIL_RULES:
        ok = False
        print(
            "Selvtest fejlede: fejlende eksempel gav "
            + (", ".join(sorted(fail_rules)) or "ingen")
            + "; forventet "
            + ", ".join(sorted(EXPECTED_FAIL_RULES))
            + "."
        )
    else:
        print("Fejlende eksempel: " + ", ".join(sorted(fail_rules)) + " (som forventet).")
    print("Selvtest bestået." if ok else "Selvtest ikke bestået.")
    return ok


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Statisk tjek af rapportarbejdsmappe.")
    parser.add_argument("workspace", nargs="?")
    parser.add_argument("--final", action="store_true")
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args(argv)
    if args.selftest:
        return 0 if selftest(Path(__file__).resolve().parent / "fixtures") else 1
    if not args.workspace:
        parser.error("arbejdsmappe mangler")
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
