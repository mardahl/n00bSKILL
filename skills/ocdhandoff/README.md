# OCD Handoff

`ocdhandoff` hands a long conversation off to a fresh OpenCode session instead of letting it be compacted. "ocd" stands for OpenCode Desktop: it is made for OpenCode Desktop only.

`ocdhandoff` is one item made of two parts that are always installed together:

- a **skill**, which writes the handoff summary and starts the new session
- a **plugin**, which opens the new session as a background tab and asks the model to offer a handoff when the context grows large

It is for OpenCode Desktop users who run long sessions and want to keep working without losing detail to automatic compaction.

It exists for three reasons:

1. Large sessions outgrow their context. A written handoff summary keeps more of the work than automatic compaction.
2. The new session must be visible. It is a top-level session that opens as a background tab in OpenCode Desktop, never a hidden subagent, and it does not take focus.
3. The model should offer a handoff by itself when the subject changes or the context reaches about 400k tokens. It only launches after the user says yes.

It uses the OpenCode server API, so it works with any provider (Claude Agent, GitHub Copilot and others).

## Requirements

Works on macOS and Windows.

- OpenCode Desktop.
- Python 3.9 or later. On macOS the command is `python3`. On Windows, install Python from python.org; it provides the `py` launcher and `python`. Do not use `python3` on Windows: it usually opens the Microsoft Store stub.
- The OpenCode CLI. It does not need to be on `PATH`. The scripts look for it in this order:
  1. the `OPENCODE_BIN` environment variable (full path to `opencode` or `opencode-cli`)
  2. `opencode` on `PATH`
  3. `opencode-cli` on `PATH`
  4. the copy inside OpenCode Desktop: `/Applications/OpenCode.app/Contents/Resources/opencode-cli` (or `~/Applications/...`) on macOS, `%LOCALAPPDATA%\Programs\@opencode-aidesktop\resources\opencode-cli.exe` on Windows

  On Windows only `.exe` files count; `.cmd` and `.ps1` shims from an npm install are skipped. For such an install, set `OPENCODE_BIN` to the real executable.

Tested with OpenCode v2.4.5 on macOS (Python 3.9.6, zsh) and on Windows 11 (Python 3.12.10, PowerShell 7.7.0, CLI found inside OpenCode Desktop, not on `PATH`). On Windows the system code page was UTF-8 (65001); a cp1252 code page was only simulated through Python's I/O settings.

## Install

Install both parts. The skill without the plugin still starts the new session, but nothing opens the tab and nothing prompts the offer.

This folder holds both parts. They go to two different places:

| Part | Files in this folder | Install to |
| --- | --- | --- |
| Skill | `SKILL.md`, `scripts/` | `~/.config/opencode/skills/ocdhandoff/` |
| Plugin | everything in `plugin/` | `~/.config/opencode/plugins/ocdhandoff/` |

On Windows, `~` is your user folder (`%USERPROFILE%`, `$HOME` in PowerShell).

Do not copy `plugin/` into the skills folder, and do not copy `SKILL.md` or `scripts/` into the plugins folder.

### Steps

Run from the root of a clone of this repository.

macOS (zsh or sh):

```sh
mkdir -p ~/.config/opencode/skills/ocdhandoff ~/.config/opencode/plugins/ocdhandoff
cp -R skills/ocdhandoff/SKILL.md skills/ocdhandoff/scripts ~/.config/opencode/skills/ocdhandoff/
cp skills/ocdhandoff/plugin/index.js skills/ocdhandoff/plugin/gui-experimental.cjs ~/.config/opencode/plugins/ocdhandoff/
```

Windows (PowerShell 7):

```powershell
$skill = "$HOME/.config/opencode/skills/ocdhandoff"
$plugin = "$HOME/.config/opencode/plugins/ocdhandoff"
New-Item -ItemType Directory -Force -Path $skill, $plugin | Out-Null
Copy-Item -Path skills/ocdhandoff/SKILL.md -Destination $skill -Force
New-Item -ItemType Directory -Force -Path "$skill/scripts" | Out-Null
Get-ChildItem -Path skills/ocdhandoff/scripts -File | Copy-Item -Destination "$skill/scripts" -Force
Copy-Item -Path skills/ocdhandoff/plugin/index.js, skills/ocdhandoff/plugin/gui-experimental.cjs -Destination $plugin -Force
```

Then restart OpenCode Desktop.

OpenCode discovers both folders by itself. No entry in `opencode.json` is needed.

The repository keeps LF line endings for this folder on every platform (see `.gitattributes`), so the installed files match the repository byte for byte, also with Git for Windows' default `core.autocrlf=true`.

### Check the install

After the steps, these files exist under `~/.config/opencode/`:

```text
skills/ocdhandoff/SKILL.md
skills/ocdhandoff/scripts/launch.py
skills/ocdhandoff/scripts/context.py
skills/ocdhandoff/scripts/opencode_server.py
plugins/ocdhandoff/index.js
plugins/ocdhandoff/gui-experimental.cjs
```

The commands below print the session that would be created, without creating it, and exit 0. The output contains `"metadata": {"handoff": true}`.

macOS (zsh or sh):

```sh
summary=$(mktemp)
echo test > "$summary"
python3 ~/.config/opencode/skills/ocdhandoff/scripts/launch.py --title test --summary "$summary" --dry-run
```

Windows (PowerShell 7):

```powershell
$summary = New-TemporaryFile
Set-Content -Path $summary -Value test -Encoding utf8NoBOM
py -3 "$HOME/.config/opencode/skills/ocdhandoff/scripts/launch.py" --title test --summary $summary --dry-run
```

If `py` is not found, use `python` instead of `py -3`.

### Update or remove

To update, repeat the steps; they overwrite the old files. To remove, delete both folders and restart OpenCode Desktop.

## Options

The plugin has two optional options:

| Option | Default | Meaning |
| --- | --- | --- |
| `threshold` | `400000` | Context size in tokens at which the model is first told to offer a handoff. |
| `step` | `100000` | Further growth in tokens after which the offer is requested again. |

To change them, add a plugin entry in `opencode.json` or `opencode.jsonc`:

```json
{ "package": "./plugins/ocdhandoff", "options": { "threshold": 400000, "step": 100000 } }
```

## How the parts work together

- `scripts/launch.py` creates a top-level session through the OpenCode server, marks it with the session metadata `{"handoff": true}` and sends the handoff summary as its first prompt.
- `plugin/gui-experimental.cjs` is the desktop part of the plugin. It opens every new top-level session marked `{"handoff": true}` as a background tab.
- `plugin/index.js` is the server part of the plugin. It watches the context size of top-level sessions and, past the threshold, sets a session instruction entry with the key `handoff` that tells the model to offer a handoff. `SKILL.md` reads that entry.
- `scripts/context.py` prints the current session's context size in tokens. The skill uses it when the instruction entry is missing.
- `scripts/opencode_server.py` is shared by both scripts. It finds the OpenCode CLI, asks it for the running server's address (`opencode service status`) and state folder (`opencode debug paths state`), reads the server password from the service file in that folder, and then sends every request to the server over HTTP. The summary therefore never passes through a command line: its length is not limited, and no shell changes its characters.
- With `--directory`, `launch.py` sends the folder's real on-disk letter case, with `.` and `..` removed, so `c:/work` and `C:\Work` open the same project.

The skill ID `ocdhandoff`, the plugin ID `ocdhandoff`, the metadata `{"handoff": true}` and the entry key `handoff` link the parts. Changing one of them breaks the others.

## Files

- `SKILL.md`: the skill
- `scripts/launch.py`: creates the new session and sends the summary as its first prompt
- `scripts/context.py`: prints the current session's context size in tokens
- `scripts/opencode_server.py`: shared helper that finds the CLI and calls the OpenCode server
- `plugin/index.js`: server part of the plugin (context watch and handoff offer)
- `plugin/gui-experimental.cjs`: desktop part of the plugin (background tab)
- `LICENSE.txt`: licence terms and a ready-made credit line
- `README.md`: this landing page

There is no `.skill` package. `ocdhandoff` only works in OpenCode Desktop with its plugin, so a hosted Claude upload has no use.

## Changelog

- **1.1.0:** Works on Windows as well as macOS. The scripts find the OpenCode CLI without `opencode` on `PATH`, including the copy inside OpenCode Desktop, and send requests to the server over HTTP, so summaries of any length and with any characters arrive unchanged. Output is UTF-8 on every code page. `--directory` uses the folder's real spelling, so one folder no longer turns into two projects. The skill names the Python command per OS and no longer needs `mktemp`. On Windows the plugin matches folder paths without regard to letter case or slash style. The README has install and check steps for PowerShell.
- **1.0.0:** First release.

## Attribution

Written by Michael Mardahl as part of `n00bSKILL`.

Licence: skill text CC BY-SA 4.0, code MIT. See [`LICENSE.txt`](LICENSE.txt) for the terms and how to credit this skill.
