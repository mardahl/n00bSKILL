# Danish Report Writer

`danish-report-writer` is an agent skill that helps you plan, write, coach and check Danish reports. It interviews you first (reader, purpose, local rules, the question), keeps facts and sources in files, runs static checks with a Python script, and has a fresh reviewer read the result.

It is for students, workplace writers and business owners who have data, notes or figures and need a report from them. It works from a topic, from raw material, or from an existing report you want audited.

## Install in short

- **What do I install or upload?** The folder `skills/danish-report-writer/`, or the ready-made file [`package/danish-report-writer.skill`](package/danish-report-writer.skill).
- **Where?** In OpenCode, Claude Code, Codex or Antigravity: copy the folder to the skill folder in [Install](#install). In hosted Claude (Team/Enterprise or claude.ai): upload the `.skill` file under Customize → Skills.
- **Source or package?** `SKILL.md`, `references/` and `scripts/` are the source. The `.skill` file is a zip renamed for upload. It contains `SKILL.md`, `README.md`, `LICENSE.txt`, `references/` (including the source notes) and `scripts/` (including the test fixtures).
- **Credit:** Michael Mardahl. See [Attribution](#attribution) and [`LICENSE.txt`](LICENSE.txt).

## Kort på dansk

Brug `danish-report-writer`, når du skal skrive en rapport på dansk og vil have styr på tingene i den rigtige rækkefølge: hvem læser den, hvad skal den bruges til, hvilke krav gælder, og hvad er det egentlige spørgsmål. Først derefter kommer selve teksten.

Skillen stiller spørgsmålene samlet, foreslår et svar til hvert og skriver dine "ved ikke" ind som åbne antagelser. Tal og påstande bliver knyttet til en faktaliste og en kildeliste, så ingenting står uden belæg. Til sidst tjekker den rapporten og peger på det, der skal rettes.

Du vælger selv, hvor meget den skriver. I en uddannelsesopgave er standarden, at du skriver, og agenten coacher. På arbejdet kan den skrive udkastet, hvis du siger til. Til sidste sprogpudsning kan du bruge [`danisher`](../danisher/).

## Requirements

- An agentic session with file access and a shell: Claude Cowork, Claude Code, OpenCode, Codex or Antigravity. A plain chat window is not enough. The skill checks this at the start and stops with a Danish message if the session cannot run it.
- Python 3.9 or later (`python3`) for the check scripts. They use only the standard library.
- Optional: the [`danisher`](../danisher/) skill for the final language pass. Without it the skill does a basic pass from `references/readability.md`.

## Install

Copy or symlink the whole folder, then restart the program (or reload skills).

| Program | Folder |
|---|---|
| OpenCode | `~/.config/opencode/skills/danish-report-writer/` (also reads `~/.claude/skills/` and `~/.agents/skills/`) |
| Claude Code | `~/.claude/skills/danish-report-writer/` (personal skills; not read by Cowork or cloud sessions) |
| Codex | `$HOME/.agents/skills/danish-report-writer/` |
| Antigravity (App, CLI, IDE) | `~/.gemini/config/skills/danish-report-writer/` |

On Windows, `~` and `$HOME` mean your user profile folder.

Hosted Claude (claude.ai, Cowork, Team/Enterprise): download [`package/danish-report-writer.skill`](package/danish-report-writer.skill), go to Customize → Skills, choose "+" → "Create skill" → "Upload a skill", and enable it. Organization admins upload it under organization skills.

## Files

- `SKILL.md`: the hub: start sequence, entry modes, phases, blocking rules, stop-and-fix list
- `references/interview.md`: the interview, "ved ikke" answers, coach mode, AI-use question
- `references/workspace.md`: workspace files, shared formats, phases, resume, export
- `references/rules.md`: all check rules, levels, mode effects, fix loop
- `references/profiles.md`: report types (SRP, SOP, bachelorprojekt, notat, beslutningsoplæg and more)
- `references/sections.md`: problemformulering, introduction, analysis, conclusion, support sections
- `references/sources-and-citations.md`: what counts as a source, citation forms, kildefortegnelse
- `references/method-and-data.md`: what a report says about method and data
- `references/readability.md`: read-once test and language rules
- `references/danisher-handoff.md`: detecting, installing and handing over to `danisher`
- `references/agents/`: briefs for the material reader, section writer and reviewer subagents
- `references/source-notes.md`: paraphrased source notes and profile sources (attribution, not needed for report work)
- `scripts/check_workspace.py`, `scripts/check_report.py`, `scripts/fixtures/`: environment and report checks with their self-test fixtures
- `LICENSE.txt`: licence terms, credit line and third-party notices
- `README.md`: this landing page
- `package/danish-report-writer.skill`: upload-ready package
- `evals/` and `tests/`: scenarios, results and unit tests for maintainers. Not part of the package.

## Changelog

- **2.0.0:** Rewritten as a workspace-based skill. Breaking changes: it now needs an agentic session with files and a shell (it stops with a Danish message in a plain chat) and Python 3.9 or later. It starts with a batched interview instead of a menu of working modes, supports topic-first, material-first and existing-report starts, and offers `write`, `coach` and `audit` modes. Work is kept in a `rapport/` folder (`brief.md`, `fakta.md`, `kilder.md`, `rapport.md`, `status.md` and more) and can be resumed. Adds a Python check of facts, citations, sections, tables and appendices, reviewer and section-writer briefs, 14 report-type profiles, a hand-off to `danisher`, and export steps. The reference files were renamed and merged; `SKILL.md` now points to the new ones.
- **1.0.1:** Licence changed from MIT to CC BY-SA 4.0 for the skill text. Adds `LICENSE.txt` with the terms and a credit line; it is also inside the package. Versions released before this one stay MIT.
- **1.0.0:** First numbered release. Earlier changes were not versioned.

## Attribution

Written by Michael Mardahl as part of `n00bSKILL`.

- Based primarily on Per Salling's `Skriv bedre rapporter!` article series on [Omatskrive.dk](https://www.omatskrive.dk/rapportteknik/skriv-bedre-rapporter-serie/). Source notes are paraphrased and linked in `references/source-notes.md`; no text is reproduced.
- The interview method (asking one question at a time with a recommended answer, and settling decisions step by step) is paraphrased from Matt Pocock's grilling skill in [mattpocock/skills](https://github.com/mattpocock/skills), MIT licence. No text is copied; his licence notice is in `LICENSE.txt`.
- Report-type profiles use facts from public Danish sources (ministry guides, university and agency pages), listed with links in `references/source-notes.md` under "Profile sources". All are paraphrased. The synopsis page on skrivopgave.dk (Københavns Biblioteker) is CC BY-NC-SA 2.5 DK: only facts were paraphrased and no text was copied.

Licence: skill text CC BY-SA 4.0, scripts MIT. See [`LICENSE.txt`](LICENSE.txt) for the terms and how to credit this skill.
