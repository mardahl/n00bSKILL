# Englisher

`englisher` writes and edits English copy that does not read like AI wrote it.

Use it for marketing text, customer emails, LinkedIn posts, newsletters, UI text, reports, proposals and documentation, in either direction: paste English text and it cleans it up, or give it a brief and it writes the English from scratch. Give it source material in another language and it writes English from the meaning instead of translating sentence by sentence.

It is for anyone producing English text with an AI agent: marketers, consultants, IT folks writing customer-facing documentation, and students. It is English only. It also adapts copy for readers in a given English-speaking country: spelling, dates, currency, units and tone.

## What it catches

AI-written English is usually grammatically correct but carries stock patterns: inflated claims (`stands as a testament to`), sales language (`nestled`, `vibrant`, `boasts`), vague sources (`experts argue`), formulaic rhythm (groups of three, even mid-length sentences), chatbot artifacts (`I hope this helps!`), em dashes everywhere, and stacked qualifiers that make every claim sound uncertain.

`englisher` fixes the patterns, not the writer's voice. It checks its own draft against a scanner before delivering, and it will not invent facts to make the copy better: when a needed fact is missing, it leaves a bracketed gap and tells you what to supply.

## What to install

For Claude Team or Enterprise, upload this file under organization skills:

[`package/englisher.skill`](package/englisher.skill)

Then enable the skill for the relevant workspace or users.

For opencode and Claude Code, install this folder as a source skill. See install locations below.

## Files

- `SKILL.md`: the source skill for opencode and Claude Code
- `references/english-tells.md`: E1–E38 with worked examples, false positives, human details to keep — loaded when auditing or editing English text
- `references/voice.md`: writer's-voice matching, WRITE-mode intake, pre-flight, register table, channel defaults and a worked WRITE example — loaded when composing new English from a brief
- `references/typography.md`: typography and number-format table, with ranges and spelling variant — loaded when the pre-emit scanner flags dashes, quotes, numbers, dates, currency, spelling or punctuation consistency
- `references/localization.md`: LOCALIZE mode and locale conventions for English-speaking countries — loaded when copy needs adapting for readers in a given country
- `LICENSE.txt`: licence terms, a ready-made credit line and any third-party notices
- `README.md`: this landing page
- `package/englisher.skill`: upload-ready Claude artifact

Source versus artifact: `SKILL.md` plus `references/` is the source. The `.skill` file is a zip archive renamed with the `.skill` extension, containing `SKILL.md`, `references/`, `README.md` and `LICENSE.txt`. It is not a separate skill.

## Install locations

For opencode, copy or symlink this folder into:

```text
~/.config/opencode/skills/englisher/
.opencode/skills/englisher/
```

For Claude Code, copy or symlink this folder into:

```text
~/.claude/skills/englisher/
```

Restart the agent application after installing.

## How the agent uses it

The skill routes on what you give it:

| You give it | It does |
| --- | --- |
| English text | Rewrites it, runs a pre-emit scanner over its own draft, delivers a final version |
| A brief or bullet points | Establishes reader, text type and goal, then writes English copy that never had the tells |
| Text in another language and "in English" | Writes English from the meaning, not sentence by sentence, preserving every source claim |
| Copy with locale material that does not fit the readers, or a request to localize | Adapts dates, currency, units, spelling, holidays and tone for the target country, and lists every adaptation |

Before delivering, every run passes a pre-emit scanner: no sentence dashes (unless your own sample uses them; ranges like `10–20` are fine), no chatbot artifacts, no AI-word clusters, simple verbs instead of `serves as`/`boasts`, no forced groups of three, no filler phrases, and every number, name, date and commitment traceable to your input. Modality, tense, aspect, reporting verbs and quantifiers survive unchanged — `may contribute` does not become `contributes`.

If you want the output to sound like you, paste a sample of your own writing and say so. The skill matches sentence length, register, punctuation and word-choice habits instead of applying generic rules.

## Changelog

- **1.3.0:** New rule and tell (E38) for sources and reporting verbs: `states`, `reports`, `claims`, `confirms` and similar verbs are no longer swapped for variety, vague attribution stays vague unless you supply the source, and repeating `Microsoft states` is treated as correct. Correct technical terms, official product names and repeated domain terms are now listed as false positives, so they are not paraphrased away. Aspect, stance words and reporting verbs are now preserved consistently in every meaning check.
- **1.2.0:** Worked examples no longer add or drop facts: every rewrite now follows from its original, and examples that remove a claim show the request that allows it. New LOCALIZE mode adapts English copy for readers in a given country (US, UK, Ireland, Canada, Australia, New Zealand, India, Singapore, South Africa, or international): dates, currency, units, spelling, tax, holidays, seasons, institutions and tone, with every adaptation listed and no invented prices or local equivalents. Dash rules now follow standard English usage: en dashes are correct in ranges, connections and open-compound modifiers, and only sentence dashes are avoided. Adds rules that protect stance words and expose gaps without filling them, a worked EDIT example, and fuller WRITE guidance: multiple-choice intake, a register table that rules out humor in operational and legal text, sender and channel rules, and a worked WRITE example.
- **1.1.1:** Licence changed from MIT to CC BY-SA 4.0 for the skill text. Adds `LICENSE.txt` with the terms and a credit line; it is also inside the package. Versions released before this one stay MIT. CC BY-SA also matches the licence of the Wikipedia examples the skill quotes.
- **1.1.0:** Stops the skill from flattening your text. It no longer splits correct long sentences or swaps long words for short ones just to make a text easier to read. When you supply a writing sample, it checks the draft's sentence length and share of long words against the sample, and builds longer sentences from your facts plus bracketed gaps instead of invented claims. Reading effort now follows the text's goal: plain for instructions and notices, not smoothed out for persuasive text.
- **1.0.0:** First numbered release. Earlier changes were not versioned.

## Attribution

- Detection rules and worked examples derive from the [Humanizer skill by blader](https://github.com/blader/humanizer) (MIT)
- The dash rules (1.2.0) paraphrase the Wikipedia article [Dash](https://en.wikipedia.org/wiki/Dash), licensed under CC BY-SA 4.0
- Humanizer's patterns come from [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), maintained by WikiProject AI Cleanup and licensed under CC BY-SA 4.0. Several "Before" examples in `references/english-tells.md` are quoted or adapted from that page
- The anti-flattening rules (1.1.0) draw on Ilyas, Tashk, Beier and Bækgaard, ["Reading the Readers Mind through Eye Tracking: Can AI Generated Texts Match Human Authors?"](https://dl.acm.org/doi/10.1145/3715669.3726846), ETRA 2025. In that study, Copilot imitations of Danish authors were simpler than the originals and were read more like skimming. The study had 12 readers, one model and literary texts, so the skill uses it as a reason for caution, not as a detection rule

Licence: skill text CC BY-SA 4.0. See [`LICENSE.txt`](LICENSE.txt) for the terms and how to credit this skill.
