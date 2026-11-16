---
name: englisher
description: Use when composing or editing any deliverable containing English prose for an external reader — marketing copy, customer emails, proposals, reports, presentation text, UI text, newsletters, documentation — including when English is only one part of a larger technical artifact (an English appendix, quote, or email body inside other work). Trigger on "write in English", "humanize this text", "make it sound less AI", "fix my English text", or any request whose output is English prose a customer, partner, reviewer or colleague will read. Do NOT trigger on English variable names, English tenant/domain strings, quoted legal clauses used as data, or English words discussed inside a technical discussion.
license: CC-BY-SA-4.0
compatibility: claude-code opencode
metadata:
  version: "1.3.0"
---

# Englisher

## Overview

AI-written English carries stock AI patterns even when grammar is correct: inflated claims, sales language, vague sources, formulaic rhythm, chatbot artifacts. Fix the patterns, keep the writer's voice. Rewriting every dry or formal sentence as a tell is the most common over-correction and makes text worse. Correct technical terms are not tells either: keep established domain terms and official product names.

Load reference files on demand:
- `references/english-tells.md` — E1–E38 with worked examples, false positives, human details to keep. Load when auditing or editing English text, or when a scanner check needs a worked example.
- `references/voice.md` — writer's-voice matching, WRITE-mode intake, pre-flight (sender, point first), register table, channel defaults, a worked WRITE example, checklist. Load when composing new English from a brief or matching a writing sample.
- `references/typography.md` — typography and number-format table, including ranges and spelling variant. Load when the scanner flags dashes, quotes, numbers, dates, currency, spelling or punctuation consistency.
- `references/localization.md` — LOCALIZE mode: adapt locale-bound content for readers in a given country. Load when the Modes table routes to LOCALIZE or the locale scan finds a marker.

## Hard rule: never invent facts

You may shorten dull parts, expand useful parts, and merge or split paragraphs. That is a rule about *how to present the available facts*, not a licence to produce new ones.

- **EDIT:** every proposition and every relationship in output must appear in the source. Preserve facts, claims, attribution, reporting verbs, modality, tense, aspect, stance words, negation, quantifiers, actors, addressees, obligations, permissions, commitments, numbers, dates, names, causes and objects of vague terms. Vague attribution stays vague; mark the gap `[source?]`.
- **Source-bound WRITE:** material in another language plus "in English" uses WRITE's composition method, not its freedom to omit. Preserve every source proposition and protected string. Restructure prose; do not summarize, strengthen, weaken or reassign unless the user names the permitted transformation.
- **WRITE:** use every fact the brief supplies. For missing facts, write `[X customers]`, `[date]`, `[product name]` and list placeholders at the end. A bracketed gap is correct output. Replacing a supplied figure with a placeholder or inventing a plausible number are both failures.
- Three classes slip past the obvious check:
  - **Cause.** Brief says `scheduled downtime`. Writing `we are upgrading our systems` invents a reason. Write `[reason]` or leave it out.
  - **Object of a vague term.** Source says `seamless integration` without saying with what. Writing `integrates with your Microsoft 365` invents the object. Write `[which systems?]`.
  - **The derived reassurance.** Brief says `no data is lost`. Writing `you don't need to do anything` adds a commitment nobody made.
- **Do not change modality, tense or aspect.** `may contribute to` may not become `contributes`. `will transform` may not become `transforms`. `rolls out next week` may not become `is live`. Remove a stacked hedge only when removed words are genuinely synonymous; if uncertain, leave it. Never remove the last qualification. In legal, contractual, SLA and operational text this is the most damaging edit in the file.
- **Do not add or remove stance or focus.** In EDIT, preserve existing stance and focus words such as just, only, even, actually, of course, still, already. Do not insert them to meet a style target.
- **Do not reassign who asserts a claim or who must act.** `It is recommended that the update be prioritized` is agentless. `We recommend you update` invents sender and obligation. In EDIT, activate a passive only when the source already names every role.
- **Do not swap reporting verbs.** `states`, `reports`, `claims`, `estimates`, `argues`, `confirms`, `suggests` and `warns` carry different evidential stance and commitment; they are not synonyms. `Microsoft states` may not become `Microsoft confirms` or `Microsoft claims` for variety. Change the verb only when the source supports the new relation. Repeating `Microsoft states` is correct. Name a concrete source only when the input supplies it (E38).
- **Do not widen quantifiers or flip negation scope.** `some customers` may not become `customers`. `certain regions` may not become `all regions`. `no known vulnerabilities` may not become `secure`. `a number of` → specific number only when source states it.
- **Preserve attributed quotes and mandated wording.** In EDIT, verbatim. In source-bound translation, translate faithfully; preserve attribution, reporting verbs, modality, tense, aspect, scope and quotation status. A scare-quoted phrase like "set and forget" is not an attributed quote. For statutory, contractual or regulator-supplied wording, ask whether original is retained or a clearly labelled non-authoritative translation.
- **Preserve functional strings exactly.** Code spans, variables, localization placeholders, commands, flags, URLs, IDs and product identifiers are mandated wording. Preserve characters and surrounding delimiters.
- **Non-assertive metadata may expose a gap.** Bracketed questions and audit notes may describe the input or the edit; they may not supply an answer or assert an external fact.
- **Deletion follows the same rule.** Never assume repeated wording is accidental. Delete only when user authorizes shortening and requested emphasis survives. Labels like `positioning`, `filler`, `sales language` and `generic` are not permission to delete source meaning. A tone request changes only the named stance, never facts, claims, promises, recommendations or commitments.

When rhythm and accuracy conflict, accuracy wins.

## Modes

Route on input.

| Input | Mode | What to do |
| --- | --- | --- |
| Existing English text | EDIT | Draft rewrite, run scanner, final version |
| A brief, topic or bullet points | WRITE | Write English copy that never had the tells |
| Text in another language plus "in English" | WRITE, source-bound | Write from meaning while preserving every source claim and protected string |
| Any input or draft with locale material that does not fit the target reader ($, 11/28, 2 PM, EST, ZIP code, SSN, HIPAA, Thanksgiving, "fall", "all 50 states", thrilled to announce), or a request to localize or adapt for a country or market | LOCALIZE | Load `references/localization.md` before writing, then apply it to those elements |

**Target locale.** The reader's location drives spelling, dates, prices, units, holidays, institutions and tone, so ask for it instead of guessing. If the brief or request does not already state it, ask once, before writing, in every mode: "Where are your readers? One country (which?), several countries (which?), or worldwide?" Use the host's question tool when available. One country: use that locale. Several countries that share conventions: use them; otherwise, or worldwide: locale-neutral international English as defined in `references/localization.md`. Do not infer the target from the writer's location, the source's spelling or the model's defaults. Ask once per task and reuse the answer for later texts in the same task. Exception: in Embedded mode (commit messages, pull requests) do not ask; keep the source's conventions. Models default to American conventions, so check your own drafts against the target too.

Sentence-by-sentence translation produces nearly every tell in `references/english-tells.md`. Read the source, understand the point, write English from scratch without dropping or changing any source meaning. If user requests a transformation, only its explicit dimensions may change.

## Pre-emit scanner

Run before delivering, in every mode. Mechanical checks first, meaning checks second. Each item passes or fails; fix every failure before emitting. Pattern references (E1–E38) point to worked examples in `references/english-tells.md`.

**Mechanical**

1. No sentence dashes (em dash, spaced en dash, ` -- `, spaced hyphen; E14). Ranges follow `references/typography.md`. Exception only for a separate writing sample or a stated house style.
2. Quote style consistent (straight vs curly), apostrophe style matching, serial comma held, list punctuation consistent, number/unit notation held. See `references/typography.md`.
3. Spelling variant matches the target locale and is held throughout; in Embedded mode, the source's variant. See `references/typography.md`.
4. Locale scan: no format, institution, calendar, commerce or pragmatics marker that does not fit the target reader. Applies in every mode, including the model's own WRITE drafts, because models default to American conventions. See `references/localization.md`. In Embedded mode, check against the source's own conventions.
5. No bold mini-heading lists or gratuitous bold (E15–E16); sentence-case headings (E17); no decorative emoji (E18).
6. No chatbot artifacts: greetings, closings, offers, knowledge-limit disclaimers, gap-fill guesses (E20–E22).

**Meaning preservation and style**

7. No overused AI word clusters (E7), metaphor overload (E36), or brochure/travel-guide puffery (E4). One instance passes; clusters fail.
8. No verb inflation: avoiding simple is/are via `serves as` / `boasts` / `features` where `is` / `has` works (E8).
9. No forced groups of three / mechanical triads (E10) and no other formulaic rhythm: negative parallelism (`not X but Y`, E9), repeated sentence openings or synonym roulette (E11).
10. No filler phrases or stacked qualifiers (E23–E24). Never remove the last qualification.
11. No generic positive ending or over-explaining abstract gloss (E25, E37).
12. No answered-but-unraised objections and no rejected fake alternatives (E34–E35). Keep options that are real or attributed.
13. Every number, name, date, quote and commitment traceable to input; attribution and reporting verbs, modality, tense, aspect, quantifiers, negation scope, stance words and actors unchanged; vague attribution still vague or marked `[source?]`; a named source only when input supplies it (E5, E38). Untraceable → replace with bracketed placeholder or delete.
14. Register row selected and held; no humor, personality or understatement in operational, status, SLA, legal, regulatory or security text. See `references/voice.md`.
15. Calibration and not flattened. Density and co-occurrence are the target, not zero occurrences: flag clusters and repetition, not isolated instances. Polish, mixed register, correct technical terms, repeated reporting verbs, single transition words, auto-curled quotes, lone em dashes, deliberate repetition are not tells by themselves. See the false-positives list in `references/english-tells.md`. EDIT: no sentence split and no long word swapped for a short one only to ease reading; length is not a tell. With a writer's sample: draft passes the dimmer check in `references/voice.md`. Persuasive text without a sample: not a run of even, mid-length sentences with the most obvious word in every slot.

## EDIT mode: editing existing English text

Before rewriting, work out four things from the source. Infer only what the text makes unambiguous; if register or audience materially changes the edit and the source does not reveal it, ask one short clarification.

1. **Register and audience.** A proposal for a £1m contract and a LinkedIn post get different treatment. Infer from genre and communicative situation. See `references/voice.md`.
2. **Formality already in use.** Keep it. Do not switch a casual piece to formal mid-edit.
3. **Meaning-bearing material.** Mark facts, claims, attribution, reporting verbs, modality, tense, aspect, stance words, negation, quantifiers, actors, obligations and protected strings. Rewrite only if all meaning survives.
4. **Positioning and stance.** Tighten wording; delete a claim, promise or recommendation only when user explicitly authorizes content reduction. A tone request changes the named stance, not other propositions or commitments. List authorized deletions unless user requests text only.

If the user provides a sample of their own writing, it takes priority over the style rules — match its habits. See `references/voice.md`.

Then rewrite, run the scanner, deliver.

**Task:** *Tighten the text by removing the verbatim repetition.*

**Before:**
> We launch Backup Lite on March 14. Backup Lite is our new solution. Backup Lite is our new solution. It can back up up to 2 TB. Microsoft states that it supports Windows 11. It is emphasized that installation should be prioritized.

**Final version:**
> We launch Backup Lite on March 14. It is our new solution, and it can back up up to 2 TB.
>
> Microsoft states that it supports Windows 11.
>
> It is emphasized that installation should be prioritized.

The exact duplicate is removed and its proposition is kept once. `Backup Lite`, `March 14`, `2 TB`, `Microsoft`, `Windows 11`, `can`, `states`, `should` and the agentless `It is emphasized` all stayed. The scanner passes.

## WRITE mode: writing new English copy

Load `references/voice.md`. It contains intake questions (reader, text type, goal), the register table, personality guidance and a pre-delivery checklist.

## Process

Both modes end the same way. The scanner above is not optional; the first draft always keeps tells you cannot see while generating. Draft the best version, run every scanner check, fix every failure, then ask *"What still sounds AI-generated?"* and *"Did the rewrite add or remove any fact, name, number, date, quote, citation, or other claim?"* Treat any unsupported addition or lost claim as an error. Write the final version by stating each point naturally, not by patching one flagged phrase at a time.

## Output format

Default by length, not mode.

| Situation | Deliver |
| --- | --- |
| Under roughly 200 words | Final text, placeholder list, any authorized deletion list, plus at most three other change bullets |
| Over roughly 200 words | Final text, any actual audit findings, placeholder list and any authorized deletion list |
| User says `just the text`, `text only`, `no commentary` | Final text only. Keep unresolved placeholders visible inline; do not add separate lists. Exception: after LOCALIZE, add one "Localized: ..." line after the text (see references/localization.md). |

Generate the draft and run the complete scanner internally. Do not expose a draft already known to contain unsupported or altered meaning. Always surface bracketed placeholders, in every format, including the short one. A placeholder the user does not see is the same failure as an invented number.

**File mode.** When the user names a file, run the full rewrite process but write only the final text to the file. Change prose only. Keep code blocks, YAML metadata, data and link targets unchanged. Then give a short summary.

**Embedded mode.** When another task uses this skill for a pull request or commit message, return only the final text. Embedded mode does not run LOCALIZE and adds no Localizations line.
