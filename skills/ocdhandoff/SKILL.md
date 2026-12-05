---
name: ocdhandoff
description: Use in OpenCode Desktop when the user asks to hand off, pass on, or continue the current conversation in a fresh OpenCode session, for example "hand this off", "handoff", "ocdhandoff", "start a new session with this context". Also use when a long conversation turns to a new subject that does not need the earlier history, or when the conversation has grown very large (around 400k tokens or more, many hours of work, or compaction is near) and a handoff would preserve more than compaction.
license: CC-BY-SA-4.0 AND MIT
metadata:
  version: "1.1.0"
---

# OCD Handoff (OpenCode Desktop)

Hand the current conversation off to a fresh OpenCode session that picks up the work immediately. Built for OpenCode Desktop ("ocd"), where the companion `ocdhandoff` plugin opens the new session as a background tab and asks for a handoff offer when the context grows large. The new session runs on the OpenCode server, so the steps are the same whichever provider serves the current session (Claude Agent, GitHub Copilot, or any other).

## Python command

The scripts run on macOS and Windows. In the commands below, `<python>` means:

- macOS: `python3`
- Windows: `py -3`; if `py` is not found, `python`. Do not use `python3` on Windows: it usually opens the Microsoft Store stub.

The scripts find the OpenCode CLI by themselves, including the copy inside OpenCode Desktop, so `opencode` does not need to be on PATH. If they cannot find it, they list every place they tried; set `OPENCODE_BIN` to the full path of `opencode` or `opencode-cli` and run again.

## When the user did not ask for it

If this skill was loaded because the subject changed or the conversation is large, get the context size first. If the session's instructions hold a `<context key="handoff">` entry, it states the size. Otherwise measure:

```sh
<python> scripts/context.py
```

Then make a one-line suggestion that states the reason and the measured size, for example "This session is at about 430k tokens and we are moving to a new subject. Want me to hand off to a fresh session?" Continue with the user's request in the same reply. Go to step 1 only after the user says yes.

## When the user asked for it

Text the user wrote alongside the handoff request describes what the next session will focus on. Tailor the summary to it.

## 1. Write the summary

Write a handoff summary so an agent with none of this conversation can continue the work. Save it as UTF-8 to a new file in the OS temporary directory, using your file-write tool. Get the directory with `<python> -c "import tempfile; print(tempfile.gettempdir())"` and name the file `handoff-<short-topic>-<time>.md`, so it does not overwrite an earlier summary.

The summary is the new session's first prompt. It contains, in order:

1. **Goal** — what the next session must achieve, stated as an instruction to the reader.
2. **State** — what is done, what is in progress, what is left.
3. **Decisions and constraints** — rulings made in this conversation that the next session must respect.
4. **References** — paths and URLs of specs, plans, ADRs, issues, commits and diffs that hold the detail. Point to them; the summary carries only what exists nowhere else.
5. **Suggested skills** — the skill IDs the next agent should load with the `skill` tool.
6. **Next step** — the first concrete action to take.

Replace API keys, passwords, tokens and personal data with a placeholder that says where to find the real value. The summary is stored as a message in the new session.

## 2. Launch the session

Run the bundled script through its interpreter, from this skill's base directory:

```sh
<python> scripts/launch.py --title "Fix login bug" --summary "<summary file>"
```

`--title` is required: a short, specific name for the work, shown in the session list.

The script reads the summary from the file, so backticks, `$`, `%` and other shell characters in it are never run or expanded by the shell, and its length is not limited by the command line. It returns as soon as the prompt is queued and prints the new session's ID, agent, model and directory.

The new session inherits the current session's agent, model and working directory.

- If the work lives in a repository or folder other than the current session's directory, pass `--directory <path>` with that folder.
- If the user named a different agent or model for the next session, pass `--agent <id>` or `--model <provider/model#variant>`.

## 3. Report

Tell the user the new session's title and ID, and that it is running now as its own top-level session, not as a subagent of this one. In OpenCode Desktop it opens as a background tab in the tab strip. In other clients they open it from the session list (`/sessions`, or **Ctrl+O** for recent sessions) by its title, or start a client on it with `opencode --session <sessionID>`. Permission requests the new session raises wait there until answered.

## Common mistakes

| Mistake | Fix |
| ------- | --- |
| Launching with `claude --bg` or `opencode run "$(cat file)"` | Use `scripts/launch.py`; it works for every provider and does not block the current turn |
| Pasting spec, plan or diff content into the summary | Reference the path or URL |
| Passing the summary text on the command line | Pass the file path with `--summary` |
| Running `python3` or `mktemp` on Windows | Use `py -3` (or `python`), and write the summary file with the file-write tool |
| Stopping the current session's work after launch without saying so | Report the handoff; the user decides what happens to this session |
