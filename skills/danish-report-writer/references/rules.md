Load when: you run or read a check, brief the reviewer, fix findings, or must know which rules block.

Maintainers: the blocking list in SKILL.md repeats mode/profile scope hints; update it whenever a Level or Mode effects cell here changes.

# Rules

Static rules run in `scripts/check_report.py` (`python3 <skill-folder>/scripts/check_report.py <workspace> [--final]`). Review rules are run by a fresh reviewer subagent (`reviewer.md`). Finding format: `- [<RULE>] <BLOKERENDE|RÅD> <location>: <Danish message>`. Reviewer findings (not script findings) may add a second indented line `  Fix: <Danish, one concrete step>`.

Exit codes of the script: `0` no blocking finding, `1` blocking finding, `2` workspace error. It writes only `## Statisk tjek` in `tjek.md`.

Modes come from `mode:` in `brief.md`: `write`, `coach`, `audit`. A missing or unknown `mode` behaves like `coach` and `audit` (advisory). Only an explicit `mode: write` makes `E01` and `E02` blocking.

| ID | Type | Level | Rule | Mode effects |
|---|---|---|---|---|
| Q01 | review | blocking | `problemformulering` exists and is one answerable, bounded question (not yes/no, not "noget om") | all modes |
| Q02 | review | blocking | The `konklusion` answers the `problemformulering` directly | all modes |
| Q03 | review | blocking | No finding, cause or recommendation without support in `fakta.md` or the analysis | all modes |
| Q04 | static | blocking | Every heading in `required_sections` of `brief.md` exists in `rapport.md` (case-insensitive, any level; a leading number such as `1.` or `2.1`, surrounding `*`/`_` and a trailing colon are ignored; `A\|B` = one alternative suffices). Missing `required_sections` key: advisory finding, check skipped | all modes |
| Q05 | review | advisory | Analysis follows the argument, not source order | all modes |
| E01 | static | blocking | Every fact marker `<!-- F<n> -->` in `rapport.md` has a row in `fakta.md`. `fakta.md` missing: blocking in `write`, advisory otherwise | blocking only when `mode: write`; advisory in `coach`, `audit` and when `mode` is missing |
| E02 | static | blocking | Every number in body text has a fact marker in the same paragraph or table row. Excluded: lone years, dates, `s. N`, `§ N`, `stk. N`, `nr. N`, section/bilag/tabel/figur numbers, list and text ordinals (`2. halvår`), `COVID-19`-style letter-hyphen-number words, URLs, versions, standards, times, code. Derived numbers need their own `fakta.md` row (`beregnet: F3/F4`) | blocking only when `mode: write` and `fakta.md` exists; otherwise advisory: the findings list numbers for the writer to verify |
| E03 | static | blocking | Every `[@key]` exists in `kilder.md`; every entry in `kilder.md` is cited at least once. Citations present but `kilder.md` missing: blocking | all modes. Audit with native (non-`[@key]`) citations: compare by hand |
| E04 | static | blocking | No search engine, image search or chatbot as a source in `kilder.md` (entry text matches e.g. `google.…/search`, `chatgpt`, `claude.ai`, `bing.com/search`, `billedsøgning`) | all modes. A genuine source whose title mentions a chatbot is flagged too: review, accept as known gap in `status.md` |
| E05 | static | blocking at `--final` only | No `[MANGLER: …]` placeholders remain | advisory without `--final`; blocking with `--final` |
| E06 | review | advisory | Each source's contribution is clear | all modes |
| E07 | static | blocking | Only fact markers as HTML comments in `rapport.md` (any other `<!--` is a finding); no unclosed code fence. Code blocks are ignored | all modes |
| L01 | review | blocking (workplace profiles) | Main answer in a summary at the start | only profiles under `Workplace and public-sector profiles` in `profiles.md` |
| L02 | static | advisory | Abbreviation (2–6 capitals) defined at first use: a `(` in the same sentence. Allowed: EU, DK, FN, USA, OK, PDF | all modes |
| L03 | review | advisory | Terms explained before use | all modes |
| L04 | static | blocking | Every `Tabel N:` / `Figur N:` caption (also `**Tabel 1:**` and `Tabel 2.1:`) is mentioned in the preceding, same or next paragraph. Mentioned only elsewhere: advisory | all modes |
| L05 | review | advisory | Headings state the point (workplace profiles) | workplace profiles only |
| L06 | review | advisory | Each section answers one question; transitions lead to the next | all modes |
| L07 | static + review | advisory | Cross-references (`se afsnit`, `jf. afsnit`, `se kapitel`, `se bilag`) are listed; the reviewer checks that none points forward to content the reader needs now | all modes |
| L08 | static | blocking | Every `Bilag N` appendix heading (any level) is mentioned as `bilag N` in body text outside the appendix section | all modes |
| I01 | review | blocking | Coach and audit mode: no report prose written by the agent in `rapport.md`. The reviewer reads the file-write log in `status.md` `## AI-hjælp` and flags any agent write to `rapport.md` | `mode: coach` and `mode: audit`. Authorship of pasted text is not detected |
| I02 | static | advisory | `ai_declaration: ja` in `brief.md` and `status.md` has no heading `AI-hjælp` | when `ai_declaration` is `ja` |

## Known limits (E02)

- A year range with spaces (`2020 - 15 %`) is read as a range and hidden.
- All-caps `EN 5` is read as a standard and hidden (Danish `En 5` is not).
- One fact marker covers its whole paragraph or table row.
- A number joined to a word by a hyphen (`DKK-500`, `COVID-19`) is read as a code and hidden.
- A day-style ordinal followed by a lowercase word (`25. medarbejdere`) is read as an ordinal and hidden.

## Blocking list (for the hub)

Static: `Q04`, `E01` and `E02` (write mode), `E03`, `E04`, `E05` (final), `E07`, `L04`, `L08`.
Review: `Q01`, `Q02`, `Q03`, `L01` (workplace), `I01` (coach, audit).

## Fix loop

1. Run the script; rewrite findings for the writer in plain Danish. Post-check reply recipe: one line per blocking finding, `[<ID>] <sted>: <problem>. Fix: <skridt>.`, then advisory findings, then the closing line `Rapporten er ikke klar til eksport: N blokerende fund.` (or `Rapporten er klar til eksport: 0 blokerende fund.` when 0).
2. Run the reviewer; it writes `## Faglig gennemgang` with the same finding format and a fix per finding.
3. Fix: for E01/E02 add or correct the fact entry or marker (never invent a fact); for E03 add or remove the source; for `[MANGLER: …]` ask for the missing evidence; for L04/L08 add the reference or remove the item. In `coach` or `audit` mode, propose the fix to the writer; the writer applies it. Never edit `rapport.md`, `fakta.md` markers or prose yourself in those modes.
4. Rerun both. Stop when no blocking finding remains.
5. A blocking finding the writer chooses to keep: add a line to `## Kendte huller` in `status.md` with the rule ID and the writer's words, and say it in the final message. Never claim the report is clean.
