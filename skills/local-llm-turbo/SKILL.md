---
name: local-llm-turbo
description: Use when the local-llm-turbo plugin is loaded in an OpenCode session and the task touches its interfaces — correcting or interrupting a local LLM mid-generation (steer, steer-now), checking session token savings, detected local models, or reasoning effort (turbo_stats), or listing, reading, waiting on, or killing background tasks (shell_task). The plugin detects local models, compacts tool schemas, injects the Local Coding Efficiency directive, and adapts reasoning effort on its own; load this skill before using or explaining those interfaces.
license: CC-BY-SA-4.0 AND MIT
metadata:
  version: "2.0.0"
---

# Local LLM Turbo

The `local-llm-turbo` plugin makes local models behave better in OpenCode. It loads automatically with the agent. This skill says when to use the interfaces it exposes and what it has already changed without being asked.

## What the plugin does on its own

- Detects local model providers — ollama, LM Studio, llama.cpp, vLLM, SGLang and other local endpoints. Cloud providers stay out of that registry.
- Compacts tool schemas and descriptions, and injects the "Local Coding Efficiency" directive into the system prompt, so every session works leaner.
- Tracks token savings from cleaned tool output and adapts reasoning effort for the detected local models.

Do not restate or re-implement any of this. Use the interfaces below when the task calls for them.

## steer and steer-now

- `steer`: send a correction at the next model step without stopping tools. Use when the user wants to redirect the work but the current tool sequence should finish first.
- `steer-now`: interrupt the current local LLM generation and send the correction. During tool calls it falls back to steering at the next step. Use when the user wants the current generation stopped now.
- After an interrupt, the plugin sends a continuation prompt and reduces or disables thinking for the next step. Report what it confirmed; do not resend the correction yourself.

## turbo_stats

- Reports session local-LLM efficiency stats, the detected local models, and estimated token savings (bytes avoided divided by 4, excluding reasoning and cache).
- Use when the user asks how the local setup is performing, what it saved, or which local models are detected.
- Only change `effort` (inherit, low, medium, high, xhigh, adaptive) or reset the counters on an explicit user request.

## shell_task

- Lists, reads, waits on, or kills a background task by task id. Pass a byte cursor for deltas. Wait mode: now, output, or exit; timeout in ms.
- Use when a background task was started and its result is needed, or when the user asks to check or stop it.

## Limits

- Steering and reasoning control target the detected local models; the schema compaction and efficiency directive apply to every session.
- The GUI variant in `plugin/gui/` is experimental and needs the `server-write` capability.
- Savings figures are estimates: 4 bytes per token, excluding reasoning and cache. Do not present them as exact.