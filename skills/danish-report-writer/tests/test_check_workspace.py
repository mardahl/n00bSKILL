from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import check_workspace as cw  # noqa: E402

CLI = SCRIPTS / "check_workspace.py"
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")

_DEFAULT_HOME = tempfile.TemporaryDirectory()
(Path(_DEFAULT_HOME.name) / ".claude" / "skills" / "danisher").mkdir(parents=True)


def home_env(home: Path) -> dict:
    return dict(ENV, HOME=str(home), USERPROFILE=str(home))


def run_cli(cwd: Path, *args: str, home: Path = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CLI), *args],
        cwd=str(cwd),
        env=home_env(home or Path(_DEFAULT_HOME.name)),
        capture_output=True,
        text=True,
        timeout=120,
    )


class PythonVersionTests(unittest.TestCase):
    def test_python_version_floor(self):
        self.assertFalse(cw.python_ok((3, 8)))
        self.assertTrue(cw.python_ok((3, 9)))
        self.assertTrue(cw.python_ok((3, 9, 1, "final", 0)))
        self.assertTrue(cw.python_ok((3, 12)))


class ReadyTests(unittest.TestCase):
    def test_ready_in_temp_cwd(self):
        with tempfile.TemporaryDirectory() as tmp:
            cwd = Path(tmp).resolve()
            result = run_cli(cwd)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            lines = [line for line in result.stdout.splitlines() if line.strip()]
            self.assertEqual(lines[-1], "KLAR")
            self.assertTrue(all(line.startswith("OK") or line.startswith("FEJL") or line == "KLAR" for line in lines))
            # Only the created workspace dir may exist afterwards.
            self.assertEqual(sorted(p.name for p in cwd.iterdir()), ["rapport"])
            self.assertTrue((cwd / "rapport").is_dir())
            self.assertEqual(list((cwd / "rapport").iterdir()), [])

    def test_existing_workspace_is_reused(self):
        with tempfile.TemporaryDirectory() as tmp:
            cwd = Path(tmp).resolve()
            (cwd / "mine").mkdir()
            result = run_cli(cwd, "mine")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(result.stdout.splitlines()[-1], "KLAR")
            self.assertEqual(sorted(p.name for p in cwd.iterdir()), ["mine"])


class WritableTests(unittest.TestCase):
    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root ignores file permissions")
    def test_not_writable_reports_ikke_klar(self):
        with tempfile.TemporaryDirectory() as tmp:
            cwd = Path(tmp).resolve()
            ws = cwd / "ro"
            ws.mkdir()
            ws.chmod(0o555)
            try:
                result = run_cli(cwd, "ro")
            finally:
                ws.chmod(0o755)
            self.assertEqual(result.returncode, 1)
            last = result.stdout.splitlines()[-1]
            self.assertTrue(last.startswith("IKKE KLAR: "), last)
            self.assertEqual(list(ws.iterdir()), [])


class SecurityTests(unittest.TestCase):
    def test_rejects_workspace_outside_cwd(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            cwd = base / "work"
            cwd.mkdir()
            result = run_cli(cwd, "../outside")
            self.assertEqual(result.returncode, 1)
            self.assertTrue(result.stdout.splitlines()[-1].startswith("IKKE KLAR: "))
            self.assertFalse((base / "outside").exists())

    def test_rejects_absolute_workspace_outside_cwd(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            cwd = base / "work"
            cwd.mkdir()
            target = base / "elsewhere"
            result = run_cli(cwd, str(target))
            self.assertEqual(result.returncode, 1)
            self.assertFalse(target.exists())

    def test_rejects_symlinked_workspace(self):
        with tempfile.TemporaryDirectory() as tmp:
            cwd = Path(tmp).resolve() / "work"
            cwd.mkdir()
            real = cwd / "real"
            real.mkdir()
            link = cwd / "link"
            link.symlink_to(real, target_is_directory=True)
            result = run_cli(cwd, "link")
            self.assertEqual(result.returncode, 1)
            self.assertTrue(result.stdout.splitlines()[-1].startswith("IKKE KLAR: "))
            self.assertEqual(list(real.iterdir()), [])


class CwdGuardTests(unittest.TestCase):
    def test_refuses_when_cwd_is_a_workspace(self):
        for name in ("status.md", "brief.md"):
            with self.subTest(marker=name):
                with tempfile.TemporaryDirectory() as tmp:
                    cwd = Path(tmp).resolve()
                    (cwd / name).write_text("# x\n", encoding="utf-8")
                    result = run_cli(cwd, "rapport")
                    self.assertEqual(result.returncode, 1)
                    self.assertIn("FEJL", result.stdout)
                    self.assertIn(
                        "IKKE KLAR: Kør fra projektmappen, ikke fra rapportmappen.",
                        result.stdout,
                    )
                    self.assertFalse((cwd / "rapport").exists())


PROMPT = cw.DANISHER_PROMPT


def prompt_lines(result: subprocess.CompletedProcess) -> list:
    return [line for line in result.stdout.splitlines() if line.startswith("SPØRG:")]


class DanisherPromptTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name).resolve()
        self.home = self.root / "home"
        self.home.mkdir()
        self.cwd = self.root / "proj"
        self.cwd.mkdir()

    def tearDown(self):
        self._tmp.cleanup()

    def status(self, text: str) -> None:
        ws = self.cwd / "rapport"
        ws.mkdir(exist_ok=True)
        (ws / "status.md").write_text(text, encoding="utf-8")

    def test_prompt_constant(self):
        self.assertTrue(PROMPT.startswith("SPØRG: "))
        self.assertTrue(PROMPT.endswith("➡️ Ja"))
        self.assertNotIn("\n", PROMPT)

    def test_neither_prints_exactly_one_prompt_after_klar(self):
        result = run_cli(self.cwd, home=self.home)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(prompt_lines(result), [PROMPT])
        self.assertEqual(result.stdout.splitlines()[-2:], ["KLAR", PROMPT])

    def test_decision_ja_no_prompt(self):
        self.status("## Beslutninger\n- danisher: ja\n")
        self.assertEqual(prompt_lines(run_cli(self.cwd, home=self.home)), [])

    def test_decision_nej_case_insensitive_no_prompt(self):
        self.status("## Beslutninger\n  - Danisher: NEJ\n")
        self.assertEqual(prompt_lines(run_cli(self.cwd, home=self.home)), [])

    def test_decision_without_dash_no_prompt(self):
        self.status("danisher: nej\n")
        self.assertEqual(prompt_lines(run_cli(self.cwd, home=self.home)), [])

    def test_other_danisher_line_is_not_a_decision(self):
        self.status("- danisher: tilgængelig\n")
        self.assertEqual(prompt_lines(run_cli(self.cwd, home=self.home)), [PROMPT])

    def test_installed_user_paths_no_prompt(self):
        for rel in (".config/opencode/skills/danisher", ".claude/skills/danisher",
                    ".agents/skills/danisher", ".gemini/config/skills/danisher"):
            with self.subTest(rel=rel):
                home = self.root / ("h" + rel.replace("/", "_"))
                (home / rel).mkdir(parents=True)
                self.assertEqual(prompt_lines(run_cli(self.cwd, home=home)), [])

    def test_installed_project_path_no_prompt(self):
        for rel in (".opencode/skills/danisher", ".claude/skills/danisher", ".agents/skills/danisher"):
            with self.subTest(rel=rel):
                cwd = self.root / ("p" + rel.replace("/", "_"))
                cwd.mkdir()
                (cwd / rel).mkdir(parents=True)
                self.assertEqual(prompt_lines(run_cli(cwd, home=self.home)), [])

    def test_installed_as_file_does_not_count(self):
        (self.home / ".claude" / "skills").mkdir(parents=True)
        (self.home / ".claude" / "skills" / "danisher").write_text("x")
        self.assertEqual(prompt_lines(run_cli(self.cwd, home=self.home)), [PROMPT])

    def test_ikke_klar_no_prompt(self):
        (self.cwd / "status.md").write_text("x", encoding="utf-8")
        result = run_cli(self.cwd, home=self.home)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(prompt_lines(result), [])

    def test_ikke_klar_outside_cwd_no_prompt(self):
        result = run_cli(self.cwd, "..", home=self.home)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(prompt_lines(result), [])

    @unittest.skipIf(os.name == "nt", "symlinks need privileges on Windows")
    def test_symlinked_status_is_no_decision_and_not_read(self):
        target = self.root / "secret.md"
        target.write_text("- danisher: ja\n", encoding="utf-8")
        ws = self.cwd / "rapport"
        ws.mkdir()
        (ws / "status.md").symlink_to(target)
        result = run_cli(self.cwd, home=self.home)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(prompt_lines(result), [PROMPT])

    def test_oversized_status_is_no_decision(self):
        self.status("x" * (cw.MAX_STATUS_BYTES + 1) + "\n- danisher: ja\n")
        self.assertEqual(prompt_lines(run_cli(self.cwd, home=self.home)), [PROMPT])

    def test_has_decision_unit(self):
        ws = self.cwd / "rapport"
        ws.mkdir()
        self.assertFalse(cw.danisher_decision_recorded(ws))
        (ws / "status.md").write_text("- danisher: ja\n", encoding="utf-8")
        self.assertTrue(cw.danisher_decision_recorded(ws))


if __name__ == "__main__":
    unittest.main()
