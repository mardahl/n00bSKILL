# Local LLM Turbo

`local-llm-turbo` is an OpenCode plugin that makes local LLMs work better in OpenCode: steering and mid-generation corrections, adaptive reasoning control, context compaction, token-savings tracking, and background task management.

It is for OpenCode users who run local models — ollama, LM Studio, llama.cpp, vLLM, SGLang, or a LAN inference box — and want the agent to steer them, keep them lean, and report what it saved. The plugin detects the local providers on its own and keeps cloud providers out of that registry.

`local-llm-turbo` is one item made of two parts that are installed together:

- a **skill**, which tells the agent when to use the plugin's interfaces
- a **plugin**, which provides the interfaces and does the steering, compaction and savings tracking itself

The plugin works without the skill. The skill adds guidance so the agent uses `steer`, `steer-now`, `turbo_stats` and `shell_task` at the right moments and does not restate what the plugin already does automatically.

## What to install

This folder holds both parts. They go to two different places:

| Part | Files in this folder | Install to |
| --- | --- | --- |
| Skill | `SKILL.md` | `~/.config/opencode/skills/local-llm-turbo/` |
| Plugin | everything in `plugin/` | `~/.config/opencode/plugins/local-llm-turbo/` |

On Windows, `~` is your user folder (`%USERPROFILE%`, `$HOME` in PowerShell).

Do not copy `plugin/` into the skills folder, and do not copy `SKILL.md` into the plugins folder.

### Steps

Run from the root of a clone of this repository.

macOS (zsh or sh):

```sh
mkdir -p ~/.config/opencode/skills/local-llm-turbo ~/.config/opencode/plugins/local-llm-turbo
cp -R skills/local-llm-turbo/SKILL.md ~/.config/opencode/skills/local-llm-turbo/
cp -R skills/local-llm-turbo/plugin/. ~/.config/opencode/plugins/local-llm-turbo/
```

Windows (PowerShell 7):

```powershell
$skill = "$HOME/.config/opencode/skills/local-llm-turbo"
$plugin = "$HOME/.config/opencode/plugins/local-llm-turbo"
New-Item -ItemType Directory -Force -Path $skill, $plugin | Out-Null
Copy-Item -Path skills/local-llm-turbo/SKILL.md -Destination $skill -Force
Copy-Item -Path skills/local-llm-turbo/plugin/* -Destination $plugin -Recurse -Force
```

Then restart OpenCode.

## Files

- `SKILL.md`: the source skill for opencode
- `plugin/index.js`: the plugin bundle
- `plugin/package.json`: plugin module metadata
- `plugin/gui/`: experimental GUI variant (`init.js`, `plugin.toml`), needs the `server-write` capability
- `LICENSE.txt`: licence terms and a ready-made credit line
- `README.md`: this landing page

Source versus artifact: the plugin in `plugin/` is a compiled bundle of the plugin's TypeScript sources. It is not a separate skill. There is no `.skill` package: this item installs as a plugin plus a skill, the way `ocdhandoff` does.

## How the agent uses it

The plugin loads automatically and does three things without being asked: it detects the local model providers in the session, compacts tool schemas and injects a "Local Coding Efficiency" directive so every session works leaner, and tracks token savings from cleaned tool output.

The agent reaches for its interfaces when the task calls for them:

| Interface | When |
| --- | --- |
| `steer` | Send a correction at the next model step without stopping tools |
| `steer-now` | Interrupt the current local LLM generation and send the correction |
| `turbo_stats` | Report session efficiency stats, detected local models and estimated token savings; change reasoning effort only on explicit request |
| `shell_task` | List, read, wait on or kill a background task by id |

After an interrupt, the plugin sends a continuation prompt and reduces or disables thinking for the next step. The savings figures are estimates: 4 bytes per token, excluding reasoning and cache.

## Changelog

- **2.0.0:** First release in n00bSKILL. Bundles the plugin at its own version 2.0.0: local LLM steering (`steer`, `steer-now`), adaptive reasoning control, context compaction, token-savings tracking (`turbo_stats`), background task management (`shell_task`), and an experimental GUI variant. The version number follows the plugin, not the repo item, so it matches what `update-from-panda` syncs from Panda.

## Attribution

- The plugin is built from the TypeScript plugin sources published from Mac Studio Panda and synced to machines with the `update-from-panda` skill. This folder holds a snapshot of that build; the live version comes from Panda.

Licence: skill text CC BY-SA 4.0, plugin code MIT. See [`LICENSE.txt`](LICENSE.txt) for the terms and how to credit this skill.