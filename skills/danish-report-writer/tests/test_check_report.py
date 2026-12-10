from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import check_report as cr  # noqa: E402

CLI = SCRIPTS / "check_report.py"
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")


def make_ws(root: Path, files: dict, name: str = "ws") -> Path:
    ws = root / name
    ws.mkdir(parents=True, exist_ok=True)
    for fname, content in files.items():
        (ws / fname).write_text(content, encoding="utf-8")
    return ws


def make_workspace(rapport: str) -> cr.Workspace:
    return cr.Workspace(brief={}, status={}, rapport=rapport, fakta=None, kilder=None, status_text="")


class ParseHeaderTests(unittest.TestCase):
    def test_parse_header_reads_block(self):
        self.assertEqual(
            cr.parse_header("---\nmode: coach\nprofile: srp\n---\nrest"),
            {"mode": "coach", "profile": "srp"},
        )

    def test_parse_header_without_block_is_empty(self):
        self.assertEqual(cr.parse_header("# Titel\nmode: coach\n"), {})


class StripCodeTests(unittest.TestCase):
    def test_strip_code_keeps_line_count_and_removes_content(self):
        text = "Tekst `[@x]` her.\n```\n1.234,5 <!-- x -->\n```\nSlut\n"
        out = cr.strip_code(text)
        self.assertNotIn("1.234,5", out)
        self.assertNotIn("<!-- x -->", out)
        self.assertNotIn("[@x]", out)
        self.assertEqual(len(out.splitlines()), len(text.splitlines()))
        self.assertIn("Tekst", out)
        self.assertIn("Slut", out)


class ParseFaktaTests(unittest.TestCase):
    def test_parse_fakta_table(self):
        text = (
            "# Fakta\n\n"
            "| ID | Fakta | Værdi | Kilde | Placering |\n"
            "|---|---|---|---|---|\n"
            "| F1 | Befolkning | «5.903.000» | [@dst2025] | 2.1 |\n"
            "| F2 | Andel | «12 %» | [@dst2025] | 2.2 |\n"
            "| X | Note | «ingen» | - | - |\n"
        )
        fakta = cr.parse_fakta(text)
        self.assertEqual(set(fakta.keys()), {"F1", "F2"})
        self.assertEqual(fakta["F1"]["Værdi"], "«5.903.000»")
        self.assertEqual(fakta["F2"]["Værdi"], "«12 %»")


class ParseKilderTests(unittest.TestCase):
    def test_parse_kilder_entries(self):
        text = (
            "# Kilder\n\n"
            "- [@dst2025] Danmarks Statistik, *Befolkningens udvikling* 2025.\n"
            "- ugyldig linje\n"
        )
        kilder = cr.parse_kilder(text)
        self.assertEqual(set(kilder.keys()), {"dst2025"})
        self.assertTrue(kilder["dst2025"].startswith("Danmarks Statistik"))


class LoadWorkspaceTests(unittest.TestCase):
    def test_load_rejects_outside_cwd(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ws = make_ws(root, {"rapport.md": "Tekst.\n"})
            cwd = root / "elsewhere"
            cwd.mkdir()
            with self.assertRaises(cr.WorkspaceError):
                cr.load_workspace(ws, cwd=cwd)

    def test_load_rejects_symlinked_dir_and_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            real = make_ws(root, {"rapport.md": "Tekst.\n"}, name="real")
            link = root / "link"
            link.symlink_to(real, target_is_directory=True)
            with self.assertRaises(cr.WorkspaceError):
                cr.load_workspace(link, cwd=root)

            ws = make_ws(root, {}, name="ws2")
            outside = root / "outside.md"
            outside.write_text("Tekst.\n", encoding="utf-8")
            (ws / "rapport.md").symlink_to(outside)
            with self.assertRaises(cr.WorkspaceError):
                cr.load_workspace(ws, cwd=root)

    def test_load_rejects_oversize(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ws = make_ws(root, {})
            with open(ws / "rapport.md", "wb") as fh:
                fh.truncate(10 * 1024 * 1024 + 1)
            with self.assertRaises(cr.WorkspaceError):
                cr.load_workspace(ws, cwd=root)

    def test_missing_optional_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ws = make_ws(root, {"rapport.md": "Tekst.\n"})
            loaded = cr.load_workspace(ws, cwd=root)
            self.assertEqual(loaded.brief, {})
            self.assertIsNone(loaded.fakta)
            self.assertIsNone(loaded.kilder)
            self.assertEqual(loaded.rapport, "Tekst.\n")

    def test_missing_rapport(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ws = make_ws(root, {"brief.md": "---\nmode: coach\n---\n"})
            with self.assertRaises(cr.WorkspaceError) as cm:
                cr.load_workspace(ws, cwd=root)
            self.assertIn("rapport.md", cm.exception.message_da)


class RuleE07Tests(unittest.TestCase):
    def test_e07_allows_fact_marker(self):
        self.assertEqual(cr.rule_e07(make_workspace("Tal <!-- F3 --> her.\n"), False), [])

    def test_e07_flags_other_html_comment(self):
        findings = cr.rule_e07(make_workspace("Tekst\n<!-- note -->\n"), False)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].rule, "E07")
        self.assertTrue(findings[0].blocking)

    def test_e07_ignores_comment_inside_fence(self):
        text = "Tekst\n```\n<!-- note -->\n```\n"
        self.assertEqual(cr.rule_e07(make_workspace(text), False), [])


class WriteTjekTests(unittest.TestCase):
    def test_write_tjek_replaces_only_static_section(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ws = make_ws(root, {})
            tjek = ws / "tjek.md"
            tail = "## Faglig gennemgang\n\nReviewer-tekst æøå\n"
            original = "# Tjek\n\n## Statisk tjek\n\n- gammel\n\n" + tail
            tjek.write_text(original, encoding="utf-8")
            section = "## Statisk tjek\n\n- [E07] BLOKERENDE rapport.md:3: Ny besked.\n"
            cr.write_tjek(tjek, section)
            after = tjek.read_text(encoding="utf-8")
            self.assertEqual(
                after,
                "# Tjek\n\n" + section + "\n" + tail,
            )
            self.assertNotIn("gammel", after)
            self.assertTrue(after.endswith(tail))

    def test_write_tjek_creates_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = make_ws(Path(tmp), {})
            tjek = ws / "tjek.md"
            cr.write_tjek(tjek, "## Statisk tjek\n\nIngen fund.\n")
            self.assertEqual(tjek.read_text(encoding="utf-8"), "## Statisk tjek\n\nIngen fund.\n")

    def test_write_tjek_refuses_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ws = make_ws(root, {})
            target = root / "target.md"
            target.write_text("x\n", encoding="utf-8")
            (ws / "tjek.md").symlink_to(target)
            with self.assertRaises(cr.WorkspaceError):
                cr.write_tjek(ws / "tjek.md", "## Statisk tjek\n\nIngen fund.\n")
            self.assertEqual(target.read_text(encoding="utf-8"), "x\n")


class CliTests(unittest.TestCase):
    def run_cli(self, ws: Path, cwd: Path):
        return subprocess.run(
            [sys.executable, str(CLI), str(ws)],
            cwd=str(cwd),
            env=ENV,
            capture_output=True,
            text=True,
        )

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            blocking = make_ws(root, {"rapport.md": "Tekst\n<!-- note -->\n"}, name="blocking")
            clean = make_ws(root, {"rapport.md": "Ren tekst.\n"}, name="clean")
            elsewhere = root / "elsewhere"
            elsewhere.mkdir()

            self.assertEqual(self.run_cli(blocking, root).returncode, 1)
            self.assertEqual(self.run_cli(clean, root).returncode, 0)
            self.assertEqual(self.run_cli(clean, elsewhere).returncode, 2)


class UnclosedFenceTests(unittest.TestCase):
    def test_find_unclosed_fence_returns_fence_line(self):
        self.assertEqual(cr.find_unclosed_fence("Tekst\n```\nfortsat\n"), 2)

    def test_find_unclosed_fence_none_when_closed(self):
        self.assertIsNone(cr.find_unclosed_fence("Tekst\n```\nkode\n```\nSlut\n"))

    def test_strip_code_keeps_content_after_unclosed_fence(self):
        out = cr.strip_code("Tekst\n```\n<!-- note -->\n")
        self.assertIn("<!-- note -->", out)

    def test_unclosed_fence_flags_fence_and_later_comment(self):
        findings = cr.rule_e07(make_workspace("Tekst\n```\nfortsat\n<!-- note -->\n"), False)
        self.assertEqual([f.location for f in findings], ["rapport.md:2", "rapport.md:4"])
        self.assertEqual([f.rule for f in findings], ["E07", "E07"])
        self.assertTrue(all(f.blocking for f in findings))
        self.assertIn("ikke lukket", findings[0].message)


class WriteErrorTests(unittest.TestCase):
    def test_write_tjek_preserves_existing_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = make_ws(Path(tmp), {"tjek.md": "## Statisk tjek\n\nGammel.\n"})
            tjek = ws / "tjek.md"
            tjek.chmod(0o600)
            cr.write_tjek(tjek, "## Statisk tjek\n\nIngen fund.\n")
            self.assertEqual(os.stat(tjek).st_mode & 0o777, 0o600)

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "kører som root")
    def test_cli_write_error_exits_2_with_danish_message(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ws = make_ws(root, {"rapport.md": "Ren tekst.\n"}, name="ro")
            ws.chmod(0o555)
            try:
                proc = subprocess.run(
                    [sys.executable, str(CLI), str(ws)],
                    cwd=str(root),
                    env=ENV,
                    capture_output=True,
                    text=True,
                )
            finally:
                ws.chmod(0o755)
            self.assertEqual(proc.returncode, 2)
            self.assertIn("tjek.md kunne ikke skrives.", proc.stderr)
            self.assertNotIn("Traceback", proc.stderr)


if __name__ == "__main__":
    unittest.main()
