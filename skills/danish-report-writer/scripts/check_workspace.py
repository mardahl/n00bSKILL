"""Kontrollerer at arbejdsmappen og værktøjerne virker, før rapportarbejdet starter.

Brug:  python3 scripts/check_workspace.py [<arbejdsmappe>]   (standard: rapport)

Exit 0 = klar, exit 1 = ikke klar. Skriver ingen filer uden for arbejdsmappen,
bruger ikke netværk, og opretter kun arbejdsmappen (inde i den aktuelle mappe).
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import List, Optional, Tuple

DEFAULT_WORKSPACE = "rapport"
WORKSPACE_MARKERS = ("status.md", "brief.md")
MIN_PYTHON = (3, 9)
SELFTEST_TIMEOUT = 30
SELFTEST_SCRIPT = Path(__file__).resolve().parent / "check_report.py"
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")


def python_ok(version_info: Tuple[int, ...]) -> bool:
    """True når Python-versionen er mindst 3.9."""
    return tuple(version_info[:2]) >= MIN_PYTHON


def _resolve_inside_cwd(arg: str, cwd: Path) -> Tuple[Optional[Path], Optional[str]]:
    """Returnerer (sti, None) hvis stien ligger inde i cwd uden symlinks, ellers (None, årsag)."""
    raw = Path(arg)
    candidate = Path(os.path.normpath(str(raw if raw.is_absolute() else cwd / raw)))
    try:
        rel = candidate.relative_to(cwd)
    except ValueError:
        return None, "arbejdsmappen ligger uden for den aktuelle mappe"
    if rel == Path("."):
        return None, "arbejdsmappen må ikke være den aktuelle mappe"
    current = cwd
    for part in rel.parts:
        current = current / part
        if current.is_symlink():
            return None, "arbejdsmappen er eller indeholder en symlink"
    return current, None


def _probe_writable(ws: Path) -> Optional[str]:
    """Returnerer None hvis der kan skrives i ws, ellers en fejlbesked."""
    try:
        with tempfile.NamedTemporaryFile(dir=str(ws), delete=True) as handle:
            handle.write(b"probe")
    except OSError as err:
        return f"kan ikke skrive i arbejdsmappen ({err.strerror or err})"
    return None


def _run_selftest() -> Optional[str]:
    """Kører check_report.py --selftest. Returnerer None ved succes, ellers en årsag."""
    try:
        result = subprocess.run(
            [sys.executable, str(SELFTEST_SCRIPT), "--selftest"],
            cwd=str(SELFTEST_SCRIPT.parent),
            env=ENV,
            capture_output=True,
            text=True,
            timeout=SELFTEST_TIMEOUT,
        )
    except subprocess.TimeoutExpired:
        return "selvtesten fik tidsgrænse"
    except OSError as err:
        return f"selvtesten kunne ikke startes ({err.strerror or err})"
    if result.returncode != 0:
        return "selvtesten fejlede"
    return None


def run(arg: str, cwd: Path) -> Tuple[List[str], List[str]]:
    """Kører alle kontroller. Returnerer (linjer til output, årsager til IKKE KLAR)."""
    lines: List[str] = []
    failures: List[str] = []

    def record(label: str, problem: Optional[str]) -> None:
        if problem is None:
            lines.append(f"OK    {label}")
        else:
            lines.append(f"FEJL  {label}: {problem}")
            failures.append(problem)

    version = sys.version_info
    record(
        f"Python {version[0]}.{version[1]} (krav: 3.9 eller nyere)",
        None if python_ok(version) else "Python 3.9 eller nyere er påkrævet",
    )

    ws, path_problem = _resolve_inside_cwd(arg, cwd)
    record(f"Arbejdsmappen '{arg}' er inde i den aktuelle mappe", path_problem)
    if ws is not None:
        if ws.exists() and not ws.is_dir():
            record(f"Arbejdsmappen '{arg}' findes", "stien er ikke en mappe")
        else:
            try:
                ws.mkdir(parents=True, exist_ok=True)
                record(f"Arbejdsmappen '{arg}' er klar", None)
            except OSError as err:
                record(f"Arbejdsmappen '{arg}' er klar", f"kan ikke oprettes ({err.strerror or err})")
                ws = None
    if ws is not None:
        record("Skrivetest i arbejdsmappen", _probe_writable(ws))

    record("Selvtest af tjekscriptet (check_report.py)", _run_selftest())
    return lines, failures


def cwd_is_workspace(cwd: Path) -> bool:
    """True når den aktuelle mappe selv er en arbejdsmappe (indeholder status.md eller brief.md)."""
    return any((cwd / name).is_file() for name in WORKSPACE_MARKERS)


def main(argv: Optional[List[str]] = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    arg = args[0] if args else DEFAULT_WORKSPACE
    cwd = Path.cwd().resolve()
    if cwd_is_workspace(cwd):
        print("FEJL  Den aktuelle mappe er selv en arbejdsmappe (status.md eller brief.md findes)")
        print("IKKE KLAR: Kør fra projektmappen, ikke fra rapportmappen.")
        return 1
    lines, failures = run(arg, cwd)
    for line in lines:
        print(line)
    if failures:
        print(f"IKKE KLAR: {'; '.join(failures)}")
        return 1
    print("KLAR")
    return 0


if __name__ == "__main__":
    sys.exit(main())
