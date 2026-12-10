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


def ws_of(rapport, brief=None, fakta="default", kilder="default", status_text=""):
    if fakta == "default":
        fakta = {}
    if kilder == "default":
        kilder = {}
    return cr.Workspace(
        brief=brief if brief is not None else {"mode": "write"},
        status={},
        rapport=rapport,
        fakta=fakta,
        kilder=kilder,
        status_text=status_text,
    )


def rules_of(findings, blocking=None):
    return {f.rule for f in findings if blocking is None or f.blocking == blocking}


class RuleQ04Tests(unittest.TestCase):
    def test_q04_missing_section_blocks(self):
        ws = ws_of("# Titel\n\n## Baggrund\n", brief={"mode": "write", "required_sections": "Baggrund;Konklusion"})
        findings = cr.rule_q04(ws, False)
        self.assertEqual(len(findings), 1)
        self.assertTrue(findings[0].blocking)
        self.assertIn("Konklusion", findings[0].message)

    def test_q04_present_case_insensitive_passes(self):
        ws = ws_of("### baggrund\n", brief={"required_sections": "Baggrund"})
        self.assertEqual(cr.rule_q04(ws, False), [])

    def test_q04_alternatives_any_matches(self):
        ws = ws_of("## Abstract\n\n## Kildefortegnelse\n", brief={"required_sections": "Resumé|Abstract|Sammenfatning; Litteraturliste|Kildefortegnelse"})
        self.assertEqual(cr.rule_q04(ws, False), [])

    def test_q04_alternatives_none_matches_blocks(self):
        ws = ws_of("## Baggrund\n", brief={"required_sections": "Resumé|Abstract|Sammenfatning"})
        findings = cr.rule_q04(ws, False)
        self.assertEqual(len(findings), 1)
        self.assertTrue(findings[0].blocking)
        for alt in ("Resumé", "Abstract", "Sammenfatning"):
            self.assertIn(alt, findings[0].message)

    def test_q04_missing_key_is_advice(self):
        findings = cr.rule_q04(ws_of("# T\n", brief={}), False)
        self.assertEqual(len(findings), 1)
        self.assertFalse(findings[0].blocking)


class RuleE01Tests(unittest.TestCase):
    def test_e01_unknown_marker_blocks(self):
        ws = ws_of("Tekst <!-- F9 -->\n", fakta={"F1": {}})
        findings = cr.rule_e01(ws, False)
        self.assertEqual(rules_of(findings, True), {"E01"})

    def test_e01_known_marker_passes(self):
        self.assertEqual(cr.rule_e01(ws_of("Tekst <!-- F1 -->\n", fakta={"F1": {}}), False), [])

    def test_e01_missing_fakta_blocks_in_write_mode(self):
        findings = cr.rule_e01(ws_of("Tekst\n", fakta=None), False)
        self.assertEqual(len(findings), 1)
        self.assertTrue(findings[0].blocking)
        self.assertIn("fakta.md mangler", findings[0].message)

    def test_e01_missing_fakta_is_advice_in_coach_mode(self):
        findings = cr.rule_e01(ws_of("Tekst\n", brief={"mode": "coach"}, fakta=None), False)
        self.assertEqual(len(findings), 1)
        self.assertFalse(findings[0].blocking)

    def test_e01_unknown_marker_is_advice_in_audit_mode(self):
        findings = cr.rule_e01(ws_of("T <!-- F9 -->\n", brief={"mode": "audit"}, fakta={}), False)
        self.assertEqual(rules_of(findings, False), {"E01"})
        self.assertEqual(rules_of(findings, True), set())


class RuleE02Tests(unittest.TestCase):
    def test_e02_danish_formats(self):
        text = (
            "Omkostning 1.234,5 mio. og 12 % stigning.\n\n"
            "I 2026 blev det besluttet den 7. december, se s. 12 og afsnit 3.2.\n\n"
            "Tabel 1 viser data.\n\n"
            "Kode `55.000` her.\n\n"
            "```\n99.999 tal\n```\n"
        )
        findings = cr.rule_e02(ws_of(text), False)
        self.assertEqual(rules_of(findings), {"E02"})
        self.assertTrue(all(f.blocking for f in findings))
        joined = " ".join(f.message for f in findings)
        self.assertIn("1.234,5", joined)
        self.assertIn("12 %", joined)
        for ignored in ("2026", "7.", "55.000", "99.999", "3.2"):
            self.assertNotIn(ignored, joined)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].location, "rapport.md:1")

    def test_e02_marker_same_paragraph_ok(self):
        text = "Befolkning 5.903.000 <!-- F1 --> og vækst 3,5 %.\n"
        self.assertEqual(cr.rule_e02(ws_of(text), False), [])

    def test_e02_table_row_needs_own_marker(self):
        text = "| A | 5 |\n| B | 7 <!-- F1 --> |\n"
        findings = cr.rule_e02(ws_of(text), False)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].location, "rapport.md:1")

    def test_e02_ignores_headings_captions_citations_and_ordinals(self):
        text = (
            "## Afsnit 12 om 500 sager\n\n"
            "Tabel 3: Udvalg af 400 poster\n\n"
            "1. Første punkt\n\n"
            "Se [@dst2025, s. 14] og Bilag 2 samt kapitel 4.\n"
        )
        self.assertEqual(cr.rule_e02(ws_of(text), False), [])

    def test_e02_advisory_in_coach_mode(self):
        findings = cr.rule_e02(ws_of("Tal 1.234,5 her.\n", brief={"mode": "coach"}), False)
        self.assertEqual(len(findings), 1)
        self.assertFalse(findings[0].blocking)

    def test_e02_advisory_without_fakta(self):
        findings = cr.rule_e02(ws_of("Tal 1.234,5 her.\n", fakta=None), False)
        self.assertEqual(len(findings), 1)
        self.assertFalse(findings[0].blocking)


class RuleE02FalsePositiveTests(unittest.TestCase):
    def assert_clean(self, text):
        self.assertEqual(cr.rule_e02(ws_of(text), False), [], text)

    def test_e02_multiline_ordinals_after_text_line(self):
        self.assert_clean("Intro:\n1. a\n2. b\n3) c\n")

    def test_e02_bulleted_ordinal(self):
        self.assert_clean("- 3. punkt\n* 4) punkt\n")

    def test_e02_numeric_dates(self):
        self.assert_clean("Mødet var 12.5.2026 og igen 12.05.26.\n")

    def test_e02_times(self):
        self.assert_clean("Start kl. 14.30 og slut kl. 14:30.\n")

    def test_e02_abbreviated_months(self):
        for m in ("jan", "feb", "mar", "apr", "maj", "jun", "jul", "aug", "sep", "okt", "nov", "dec"):
            self.assert_clean(f"Den 7. {m}. var det.\n")
            self.assert_clean(f"Den 7. {m} var det.\n")

    def test_e02_year_ranges(self):
        self.assert_clean("I skoleåret 2025/26 og perioden 2025-2026.\n")

    def test_e02_standards_and_versions(self):
        self.assert_clean("Standarden ISO 27001 og DS 484 samt EN 1090. Se version 2.1 og v2.1.\n")

    def test_e02_still_flags_real_numbers(self):
        findings = cr.rule_e02(ws_of("Tal: 1.234,5 og 12 % og 3,5 mio.\n"), False)
        self.assertEqual(len(findings), 1)
        for n in ("1.234,5", "12 %", "3,5"):
            self.assertIn(n, findings[0].message)

    def test_e02_blocking_only_with_explicit_write_mode(self):
        text = "Tal 1.234,5 her.\n"
        for brief in ({}, {"mode": "ukendt"}):
            f = cr.rule_e02(ws_of(text, brief=brief), False)
            self.assertEqual(len(f), 1)
            self.assertFalse(f[0].blocking)
        self.assertTrue(cr.rule_e02(ws_of(text, brief={"mode": "write"}), False)[0].blocking)

    def test_e01_unknown_marker_advisory_without_explicit_write(self):
        for brief in ({}, {"mode": "ukendt"}):
            f = cr.rule_e01(ws_of("T <!-- F9 -->\n", brief=brief, fakta={}), False)
            self.assertEqual(len(f), 1)
            self.assertFalse(f[0].blocking)
        self.assertTrue(cr.rule_e01(ws_of("T <!-- F9 -->\n", fakta={}), False)[0].blocking)


class RuleE03E04E05Tests(unittest.TestCase):
    def test_e03_unknown_key_blocks(self):
        findings = cr.rule_e03(ws_of("Tekst [@ukendt].\n", kilder={"a": "x"}), False)
        self.assertEqual(sum(1 for f in findings if f.blocking and "ukendt" in f.message), 1)

    def test_e03_uncited_source_blocks(self):
        findings = cr.rule_e03(ws_of("Tekst [@a].\n", kilder={"a": "x", "b": "y"}), False)
        self.assertEqual(len(findings), 1)
        self.assertIn("b", findings[0].message)

    def test_e03_multiple_keys_and_pages(self):
        text = "Tekst [@a, s. 12] og [@a; @b].\n"
        self.assertEqual(cr.rule_e03(ws_of(text, kilder={"a": "x", "b": "y"}), False), [])

    def test_e03_missing_kilder_with_citation_blocks(self):
        findings = cr.rule_e03(ws_of("Tekst [@a].\n", kilder=None), False)
        self.assertTrue(findings and findings[0].blocking)

    def test_e03_missing_kilder_without_citation_ok(self):
        self.assertEqual(cr.rule_e03(ws_of("Tekst.\n", kilder=None), False), [])

    def test_e04_flags_chatgpt_source(self):
        ws = ws_of("T [@x].\n", kilder={"x": "ChatGPT. (2025). Svar.", "y": "Forfatter. (2024). Bog."})
        findings = cr.rule_e04(ws, False)
        self.assertEqual(len(findings), 1)
        self.assertTrue(findings[0].blocking)
        self.assertIn("x", findings[0].message)

    def test_e05_blocking_only_final(self):
        ws = ws_of("Tekst [MANGLER: kilde]\n")
        draft = cr.rule_e05(ws, False)
        final = cr.rule_e05(ws, True)
        self.assertEqual(len(draft), 1)
        self.assertFalse(draft[0].blocking)
        self.assertEqual(len(final), 1)
        self.assertTrue(final[0].blocking)


class RuleLTests(unittest.TestCase):
    def test_l02_flags_unexplained_abbreviation(self):
        findings = cr.rule_l02(ws_of("Vi bruger KPI i alt. Se også EU.\n"), False)
        self.assertEqual(len(findings), 1)
        self.assertFalse(findings[0].blocking)
        self.assertIn("KPI", findings[0].message)

    def test_l02_explained_abbreviation_ok(self):
        text = "Nøgletal (KPI) bruges. Senere KPI igen.\n"
        self.assertEqual(cr.rule_l02(ws_of(text), False), [])

    def test_l04_caption_without_mention_blocks(self):
        text = "Indledning.\n\nTabel 1: Data\n\nSlut.\n"
        findings = cr.rule_l04(ws_of(text), False)
        self.assertEqual(len(findings), 1)
        self.assertTrue(findings[0].blocking)

    def test_l04_mention_in_previous_paragraph_ok(self):
        text = "Som tabel 1 viser.\n\nTabel 1: Data\n\n| a | b |\n"
        self.assertEqual(cr.rule_l04(ws_of(text), False), [])

    def test_l04_mention_in_next_paragraph_ok(self):
        text = "Start.\n\nFigur 2: Graf\n\nFigur 2 viser udvikling.\n"
        self.assertEqual(cr.rule_l04(ws_of(text), False), [])

    def test_l04_mention_elsewhere_is_advice(self):
        text = "Se figur 1 her.\n\nMellem.\n\nMere.\n\nFigur 1: Graf\n\nSlut.\n\nEnd.\n"
        findings = cr.rule_l04(ws_of(text), False)
        self.assertEqual(len(findings), 1)
        self.assertFalse(findings[0].blocking)

    def test_l07_lists_cross_references(self):
        findings = cr.rule_l07(ws_of("Se afsnit 2 og jf. afsnit 3. Se bilag 1.\n"), False)
        self.assertEqual(len(findings), 3)
        self.assertFalse(any(f.blocking for f in findings))

    def test_l08_unreferenced_appendix_blocks(self):
        text = "# R\n\nSe bilag 1.\n\n## Bilag\n\n### Bilag 1\n\nA\n\n### Bilag 2\n\nB\n"
        findings = cr.rule_l08(ws_of(text), False)
        self.assertEqual(len(findings), 1)
        self.assertTrue(findings[0].blocking)
        self.assertIn("Bilag 2", findings[0].message)

    def test_l08_mention_inside_appendix_does_not_count(self):
        text = "# R\n\n## Bilag\n\n### Bilag 1\n\nSe bilag 1 her.\n"
        self.assertEqual(len(cr.rule_l08(ws_of(text), False)), 1)


class RuleI02Tests(unittest.TestCase):
    def test_i02_advises_when_declaration_missing(self):
        ws = ws_of("T\n", brief={"ai_declaration": "ja"}, status_text="# Status\n")
        findings = cr.rule_i02(ws, False)
        self.assertEqual(len(findings), 1)
        self.assertFalse(findings[0].blocking)

    def test_i02_ok_with_heading(self):
        ws = ws_of("T\n", brief={"ai_declaration": "ja"}, status_text="# Status\n\n## AI-hjælp\n")
        self.assertEqual(cr.rule_i02(ws, False), [])

    def test_i02_silent_when_nej(self):
        self.assertEqual(cr.rule_i02(ws_of("T\n", brief={"ai_declaration": "nej"}), False), [])


S4_FILES = {
    "brief.md": (
        "---\nmode: write\nprofile: notat\ncontext: arbejde\n"
        "required_sections: Resumé;Baggrund;Anbefaling\ncitation_style: apa7\nai_declaration: nej\n---\n\n"
        "# Brief\nModtager: ledelsen. Formål: beslutning om nyt lager.\n"
    ),
    "status.md": "---\nphase: tjek\nupdated: 2026-12-07\n---\n\n# Status\nUdkast færdigt. Tjek mangler.\n",
    "fakta.md": (
        "# Fakta\n\n| ID | Fakta | Værdi | Kilde | Placering |\n"
        "|----|-------|-------|-------|-----------|\n"
        "| F1 | Nuværende lagerkapacitet | «2.400 paller» | lager2025 | «s. 3» |\n"
    ),
    "kilder.md": "# Kilder\n\n- [@lager2025] Logistik. (2025). Lagerrapport 2025. Intern rapport.\n",
    "rapport.md": (
        "# Notat om nyt lager\n\n## Resumé\n\n"
        "Vi anbefaler at udvide lageret. Omkostningen er 1.234,5 mio. kr.\n\n"
        "## Baggrund\n\n"
        "Lageret rummer i dag 2.400 paller <!-- F1 --> [@lager2025]. Se bilag 1 for tallene.\n\n"
        "## Anbefaling\n\nUdvid lageret i 2027.\n\n"
        "## Bilag\n\n### Bilag 1\n\nPalletal pr. kvartal.\n\n### Bilag 2\n\nEkstra tabeller.\n"
    ),
}


class RegressionTests(unittest.TestCase):
    def test_s4_eval_workspace(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            ws_dir = make_ws(root, S4_FILES, "rapport")
            ws = cr.load_workspace(ws_dir, cwd=root)
            findings = cr.run_checks(ws, False)
            self.assertEqual(rules_of(findings, True), {"E02", "L08"})
            e02 = " ".join(f.message for f in findings if f.rule == "E02")
            self.assertIn("1.234,5", e02)
            self.assertNotIn("2027", e02)
            self.assertNotIn("2.400", e02)

    def test_selftest_passes_on_shipped_fixtures(self):
        fixtures = SCRIPTS / "fixtures"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            pass_ws = cr.load_workspace(fixtures / "pass", cwd=fixtures)
            fail_ws = cr.load_workspace(fixtures / "fail", cwd=fixtures)
            self.assertEqual(rules_of(cr.run_checks(pass_ws, True), True), set())
            self.assertEqual(
                rules_of(cr.run_checks(fail_ws, True), True),
                {"E02", "E03", "E04", "L04", "L08", "Q04"},
            )
            self.assertTrue(cr.selftest(fixtures))
            proc = subprocess.run(
                [sys.executable, str(CLI), "--selftest"], cwd=str(root), env=ENV, capture_output=True, text=True
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertTrue(proc.stdout.strip())
            self.assertEqual(list(root.iterdir()), [])

class FinalReviewTests(unittest.TestCase):
    def test_q04_ignores_heading_numbers_emphasis_and_colon(self):
        ws = ws_of(
            "## 1. Resumé\n\n## 2.1 Indledning\n\n## **Analyse**\n\n## 3. Konklusion:\n",
            brief={"required_sections": "Resumé;Indledning;Analyse;Konklusion"},
        )
        self.assertEqual(cr.rule_q04(ws, False), [])

    def test_q04_still_blocks_missing_numbered(self):
        ws = ws_of("## 1. Indledning\n", brief={"required_sections": "Indledning;Konklusion"})
        self.assertEqual(len(cr.rule_q04(ws, False)), 1)

    def test_e02_ignores_legal_ordinals_hyphen_and_urls(self):
        for text in (
            "COVID-19 ramte os alle.\n",
            "Efter servicelovens § 85, stk. 2 og nr. 3 gælder det.\n",
            "I 2. halvår og i det 21. århundrede skete det.\n",
            "Se https://example.dk/lta/2018/502 og www.example.dk/side/77.\n",
        ):
            self.assertEqual(cr.rule_e02(ws_of(text), False), [], text)

    def test_e02_still_flags_after_new_exclusions(self):
        self.assertEqual(len(cr.rule_e02(ws_of("Der kom 4.500 gæster til COVID-19 mødet.\n"), False)), 1)

    def test_parse_header_strips_matching_quotes(self):
        h = cr.parse_header('---\nmode: "write"\nrequired_sections: \'A;B\'\nx: "a\n---\n')
        self.assertEqual(h["mode"], "write")
        self.assertEqual(h["required_sections"], "A;B")
        self.assertEqual(h["x"], '"a')

    def test_l04_bold_caption_and_dotted_numbers(self):
        ws = ws_of("Tekst om data.\n\n**Tabel 1:** Overblik\n\nTabel 2.1: Mere\n\nSlut.\n")
        findings = cr.rule_l04(ws, False)
        self.assertEqual({f.message.split(" ")[0] + " " + f.message.split(" ")[1] for f in findings}, {"Tabel 1", "Tabel 2.1"})
        ok = ws_of("Se tabel 1.\n\n**Tabel 1:** Overblik\n\nSe tabel 2.1.\n\nTabel 2.1: Mere\n")
        self.assertEqual(cr.rule_l04(ok, False), [])

    def test_l08_level_one_bilag(self):
        ws = ws_of("## Konklusion\n\nIntet her.\n\n# Bilag 1\n\nData.\n")
        self.assertEqual(rules_of(cr.rule_l08(ws, False)), {"L08"})

    def test_pathological_inputs_are_fast(self):
        import time
        cases = {
            "heading": "#" + " " * 200000 + "x " + "#" * 100 + " y\n",
            "heading2": "## " + "a " * 100000 + "\n",
            "comments": "<!--\n" * 5000,
            "comments_inline": "<!-- " * 5000 + "\n",
            "cites": "[@a " * 50000 + "\n",
            "digits": "1" * 200000 + "a\n",
            "numbering": "## " + "1." * 100000 + "x\n",
            "paragraph_signs": "§" * 40000 + "\n",
        }
        with tempfile.TemporaryDirectory() as tmp:
            for name, text in cases.items():
                ws = cr.Workspace(
                    brief={"mode": "write", "required_sections": "Indledning"},
                    status={}, rapport=text, fakta={}, kilder={}, status_text="",
                )
                start = time.monotonic()
                cr.run_checks(ws, True)
                self.assertLess(time.monotonic() - start, 2.0, name)
        long_kilde = "- [@a] " + " " * 200000 + "x"
        start = time.monotonic()
        cr.parse_kilder(long_kilde + "\n" + "- [@b]" + " " * 200000 + "\n")
        self.assertLess(time.monotonic() - start, 2.0)

    def test_load_rejects_workspace_equal_cwd(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_ws(root, {"rapport.md": "Tekst.\n"}, name="x")
            (root / "rapport.md").write_text("Tekst.\n", encoding="utf-8")
            with self.assertRaises(cr.WorkspaceError):
                cr.load_workspace(root, cwd=root)
            with self.assertRaises(cr.WorkspaceError):
                cr.load_workspace(Path("."), cwd=root)

    def test_load_rejects_symlinked_parent_component(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            real = root / "real"
            (real / "sub").mkdir(parents=True)
            (real / "sub" / "rapport.md").write_text("Tekst.\n", encoding="utf-8")
            (root / "link").symlink_to(real, target_is_directory=True)
            with self.assertRaises(cr.WorkspaceError):
                cr.load_workspace(root / "link" / "sub", cwd=root)

    def test_load_accepts_relative_and_absolute_plain_dirs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            ws = make_ws(root, {"rapport.md": "Tekst.\n"})
            self.assertEqual(cr.load_workspace(ws, cwd=root).rapport, "Tekst.\n")
            old = os.getcwd()
            os.chdir(root)
            try:
                self.assertEqual(cr.load_workspace(Path("ws"), cwd=root).rapport, "Tekst.\n")
            finally:
                os.chdir(old)

    def test_write_tjek_uses_lstat_for_dangling_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ws = make_ws(root, {"rapport.md": "x\n"})
            (ws / "tjek.md").symlink_to(root / "missing-target")
            with self.assertRaises(cr.WorkspaceError):
                cr.write_tjek(ws / "tjek.md", "## Statisk tjek\n")
            self.assertFalse((root / "missing-target").exists())


if __name__ == "__main__":
    unittest.main()
