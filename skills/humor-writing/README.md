# Humor Writing

`humor-writing` is a comedy-writing partner: it writes, revises, diagnoses, and localizes humor for any topic, speaker, audience, language, or medium.

Use it for jokes, captions, comic dialogue, sketches, stand-up, satire, and humorous copy — or to punch up existing material. It develops original comic premises, generates distinct turns (including cross-domain collision), and edits for surprise, voice, context, and delivery. It will not add humor unless asked.

It is for anyone who needs writing to land funnier: writers, marketers, presenters, and comedians working with an AI agent. The techniques apply to any domain; it does not default to a profession or a recurring topic.

## What to install

For Claude Team or Enterprise, upload this file under organization skills:

[`package/humor-writing.skill`](package/humor-writing.skill)

Then enable the skill for the relevant workspace or users.

For opencode and Claude Code, install this folder as a source skill. See install locations below.

## Files

- `SKILL.md`: the source skill for opencode and Claude Code
- `agents/ui_metadata.yaml`: display name and short description for the skill interface
- `LICENSE.txt`: licence terms and a ready-made credit line
- `README.md`: this landing page
- `package/humor-writing.skill`: upload-ready Claude artifact

Source versus artifact: `SKILL.md` is the source. The `.skill` file is a zip archive renamed with the `.skill` extension, containing `SKILL.md`, `README.md`, `LICENSE.txt` and `agents/`. It is not a separate skill.

## Install locations

For opencode, copy or symlink this folder into:

```text
~/.config/opencode/skills/humor-writing/
.opencode/skills/humor-writing/
```

For Claude Code, copy or symlink this folder into:

```text
~/.claude/skills/humor-writing/
```

Restart the agent application after installing.

## How the agent uses it

The skill works as a writing partner, not a judge of funniness. It follows the requester's subject, voice, audience, and format, and never imports a profession or topic from earlier examples.

- **Write:** it turns a topic into a premise (a contradiction, social rule, or gap between what people say and do), explores at least three comic mechanisms internally, and shows only the strongest options. Finished material comes first; jokes are not explained unless asked.
- **Punch up:** it preserves the writer's strongest observation and wording, fixes the weakest beat first, and improves the setup only if the punchline already works.
- **Diagnose:** it identifies the expectation, the intended turn, and where the surprise gets lost, then suggests one concrete revision. It does not assign objective humor scores.
- **Iterate:** for performance material it treats audience reactions as evidence, not rules, and revises one variable per pass.

Before delivering, it runs its own checks: the Reality Trap test (a punchline that only confirms a frustrating truth is not a payoff), the Cross-Domain Collision test (the bridge must work without explanation), the Meaningful Reinterpretation test (the turn must change how the setup is understood), and a Logical Coherence test. It keeps the human writer's voice and control and offers alternatives rather than flattening unusual perspectives.

## Changelog

- **1.0.0:** First release.

## Attribution

- The workflow and checks are adapted from Piotr W. Mirowski, Juliette Love, Kory Mathewson, and Shakir Mohamed (2024), ["A Robot Walks into a Bar: Can Language Models Serve as Creativity Support Tools for Comedy?"](https://doi.org/10.1145/3630106.3658993), FAccT '24. The study involved 20 professional comedians who already used AI. The Cross-Domain Collision, Reality Trap, Logical Coherence, and Meaningful Reinterpretation heuristics are additional refinements from user feedback, not separate findings of the paper. The paper is linked, not copied.

Licence: skill text CC BY-SA 4.0. See [`LICENSE.txt`](LICENSE.txt) for the terms and how to credit this skill.