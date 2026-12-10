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


def run_cli(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CLI), *args],
        cwd=str(cwd),
        env=ENV,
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


if __name__ == "__main__":
    unittest.main()
