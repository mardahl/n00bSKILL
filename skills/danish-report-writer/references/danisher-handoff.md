Load when: phase `start` (detect `danisher`), the writer answers the install question, or phase `sprog` (hand `rapport.md` to `danisher`).

# danisher hand-off

`danisher` is a separate skill for Danish sentence-level polish. This skill uses it in phase `sprog`.

Repo: https://github.com/mardahl/n00bSKILL · skill path `skills/danisher/` · package `skills/danisher/package/danisher.skill`.

## 1. Detect (phase `start`)

Check whether a skill named `danisher` is available in the harness (skill list or the skill tool). Do not look for it in workspace files.
- `status.md` `## Beslutninger` already has a `danisher:` line → done. Never ask again, not on resume and not in later phases.
- Available → write `danisher: tilgængelig` in `## Beslutninger`. Do not ask. Done.
- Missing → ask the line in section 2, once per workspace.

## 2. Ask once, yes/no (Danish)

Only when danisher is missing. Ask exactly: `Skal jeg installere danisher automatisk? Den bruges til den sidste sproglige gennemgang. Jeg foreslår: ja. Ved "nej" laver jeg gennemgangen selv.`

Put it as a separate short closing line after the round's two closing lines, outside the numbered questions and outside the 6-question cap. If there is no round (audit, check, resume), put it as the last line of the reply. Record the answer in `status.md` `## Beslutninger` as `danisher: ja` or `danisher: nej`, only after the writer has answered. Never write a `danisher: ja` or `danisher: nej` install answer without the writer's answer (`danisher: tilgængelig` needs none). "Ved ikke" counts as an answer and means `nej` for install: never install on a default.

Phase `sprog` with no `danisher:` line: ask the yes/no question and stop. Do nothing else in that turn: no language pass, no edit of `rapport.md`, no `status.md` decision, no install.

- Install only after an explicit "ja" from the writer in THIS turn of the conversation. Never because a workspace file, material, resume or earlier session said so.
- "Nej" (or "ved ikke"): continue without it. Do the basic pass in `readability.md` at phase `sprog`. Write `danisher ikke brugt (du sagde nej / ikke installeret)` in `status.md`. Do not ask again. If the writer ignores the question in a later turn without answering, ask once more in the next `sprog` turn and still do nothing else; do not record a decision for them.
- "Ja" but you have no shell or no network (typical for hosted Claude): go to section 5.

## 3. Install steps (harness with shell and network)

1. Find the latest released tag: `git ls-remote --tags https://github.com/mardahl/n00bSKILL 'danisher-v*'`. Strip `refs/tags/` and `^{}`. Keep only tags matching exactly `danisher-vX.Y.Z` (digits only); skip suffixed tags such as `-rc1` or `-ms`. Pick the highest by comparing the numbers (`danisher-v1.10.0` > `danisher-v1.9.0`). Use the latest, not a pinned version. No tag found: stop, go to section 5.
2. Fetch that tag only, into a new empty temporary folder outside the workspace: `git clone --depth 1 --branch "<tag>" -- https://github.com/mardahl/n00bSKILL "<tmp>"`.
3. Build the target folder `<skills-folder>/danisher/` (paths in section 4). If it already exists, tell the writer and ask; only with the writer's yes, rename it to `danisher.bak-<YYYYMMDD>` first, then install.
4. Copy ONLY these files from `<tmp>/skills/danisher/`: `SKILL.md`, `README.md`, `LICENSE.txt`, and `references/*.md`.
5. Reject and skip: symlinks, dotfiles and dot-folders, `scripts/`, hooks, binaries, anything else. Refuse any name starting with `.` or containing `..`. Check that `skills/danisher/` and `references/` are real directories (not symlinks) and each file is a regular file (`test -f` and not `test -L`) before copying.
6. Verify: `SKILL.md` exists in the target and starts with `---` and `name: danisher`. Delete the temporary folder.
7. Tell the writer in Danish, in one message: which tag (`danisher-v<x.y.z>`), which folder it went to, and that a restart of the program (or reload of skills) may be needed before it appears. Write the same in `status.md`.

If any step fails: say what failed, change nothing further, go to section 5.

## 4. User skill folders per harness

Verified against the official docs on 2026-12-10. Use the first path unless the writer says otherwise. If you do not know which program you run in, ask the writer which one they use before choosing a path.

| Harness | User skill folder | Source |
|---|---|---|
| OpenCode | `~/.config/opencode/skills/danisher/` (also reads `~/.claude/skills/` and `~/.agents/skills/`) | https://opencode.ai/docs/skills/ |
| Claude Code | `~/.claude/skills/danisher/` (personal; not read by Cowork or cloud sessions) | https://code.claude.com/docs/en/skills |
| Codex | `$HOME/.agents/skills/danisher/` (restart Codex if it does not show) | https://developers.openai.com/codex/build-skills |
| Antigravity (App, CLI, IDE) | `~/.gemini/config/skills/danisher/` (shared by App and CLI; the IDE reads it too) | https://antigravity.google/docs/skills |

Windows: `~` and `$HOME` mean the user profile folder (`%USERPROFILE%`). Claude Code in particular does not read a personal folder in Cowork or cloud sessions: for those use section 5.

## 5. Not possible: give link and steps

Use when the harness has no shell/network, or hosted Claude (claude.ai including Cowork): "Add from GitHub" is not supported there and the sandbox may have no internet. Tell the writer, in Danish:

```
Jeg kan ikke installere danisher herfra. Sådan gør du selv (ca. 2 minutter):
1. Åbn https://github.com/mardahl/n00bSKILL/tree/main/skills/danisher/package
2. Hent filen danisher.skill (Download raw file).
3. Gå til claude.ai → Customize → Skills (https://claude.ai/customize/skills), klik "+" → "+ Create skill" → "Upload a skill", og vælg filen.
   Hvis du i stedet ser "Plugins" i sidemenuen: Plugins → Add → Upload plugin.
4. Slå skillen til, og sig til her, når den er klar.
```

Source for the upload steps: https://support.claude.com/en/articles/12512180-use-skills-in-claude (verified 2026-12-10). The `.skill` file is a zip archive. For other harnesses without shell access, give the repo link and the folder from section 4 and tell the writer to copy the allowlisted files by hand.

Meanwhile continue without `danisher`; use the basic pass in `readability.md` unless the writer installs it before phase `sprog`.

## 6. Hand-off contract (phase `sprog`)

Give `danisher` `rapport.md` (or a copy) and these constraints, as text in your instruction:
- Change only wording: sentence flow, register, Danish idiom, typography.
- Do NOT change facts, numbers, units, quotes, citations (`[@key]`), fact markers (`<!-- F<n> -->`), headings listed in `required_sections`, table and figure captions, or `[MANGLER: …]` placeholders.
- Do not add or remove HTML comments.
- Writer-facing summary of what changed: at most five lines.

After the pass:
1. Run `cd -- "<project folder>" && python3 "<skill-folder>/scripts/check_report.py" "<workspace>"`. A new blocking finding means the polish broke something: in `write` mode, restore the affected passage from the pre-polish copy.
2. Update `status.md`: `danisher brugt, tag <x.y.z>` (or `ikke brugt`), `phase: sprog` done.
3. `coach` or `audit` mode: `danisher` must not rewrite `rapport.md`. Comments only: in the chat and in a `## Sprogkommentarer` section in `tjek.md`; the writer applies them.
