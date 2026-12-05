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

- OpenCode Desktop
- `python3` on `PATH`
- the `opencode` CLI on `PATH`

Built and tested on OpenCode v2.4.4 on macOS.

## Install

Install both parts. The skill without the plugin still starts the new session, but nothing opens the tab and nothing prompts the offer.

This folder holds both parts. They go to two different places:

| Part | Files in this folder | Install to |
| --- | --- | --- |
| Skill | `SKILL.md`, `scripts/` | `~/.config/opencode/skills/ocdhandoff/` |
| Plugin | everything in `plugin/` | `~/.config/opencode/plugins/ocdhandoff/` |

Do not copy `plugin/` into the skills folder, and do not copy `SKILL.md` or `scripts/` into the plugins folder.

### Steps

Run from the root of a clone of this repository:

```sh
mkdir -p ~/.config/opencode/skills/ocdhandoff ~/.config/opencode/plugins/ocdhandoff
cp -R skills/ocdhandoff/SKILL.md skills/ocdhandoff/scripts ~/.config/opencode/skills/ocdhandoff/
cp skills/ocdhandoff/plugin/index.js skills/ocdhandoff/plugin/gui-experimental.cjs ~/.config/opencode/plugins/ocdhandoff/
```

Then restart OpenCode Desktop.

OpenCode discovers both folders by itself. No entry in `opencode.json` is needed.

### Check the install

After the steps, these files exist:

```text
~/.config/opencode/skills/ocdhandoff/SKILL.md
~/.config/opencode/skills/ocdhandoff/scripts/launch.py
~/.config/opencode/skills/ocdhandoff/scripts/context.py
~/.config/opencode/plugins/ocdhandoff/index.js
~/.config/opencode/plugins/ocdhandoff/gui-experimental.cjs
```

This command prints the session that would be created, without creating it, and exits 0:

```sh
summary=$(mktemp)
echo test > "$summary"
python3 ~/.config/opencode/skills/ocdhandoff/scripts/launch.py --title test --summary "$summary" --dry-run
```

The output contains `"metadata": {"handoff": true}`.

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

The skill ID `ocdhandoff`, the plugin ID `ocdhandoff`, the metadata `{"handoff": true}` and the entry key `handoff` link the parts. Changing one of them breaks the others.

## Files

- `SKILL.md`: the skill
- `scripts/launch.py`: creates the new session and sends the summary as its first prompt
- `scripts/context.py`: prints the current session's context size in tokens
- `plugin/index.js`: server part of the plugin (context watch and handoff offer)
- `plugin/gui-experimental.cjs`: desktop part of the plugin (background tab)
- `LICENSE.txt`: licence terms and a ready-made credit line
- `README.md`: this landing page

There is no `.skill` package. `ocdhandoff` only works in OpenCode Desktop with its plugin, so a hosted Claude upload has no use.

## Changelog

- **1.0.0:** First release.

## Attribution

Written by Michael Mardahl as part of `n00bSKILL`.

Licence: skill text CC BY-SA 4.0, code MIT. See [`LICENSE.txt`](LICENSE.txt) for the terms and how to credit this skill.
