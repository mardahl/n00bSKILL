# Voice, register and composition

Load when composing new English from a brief, matching a writer's voice, or deciding how much personality a text should carry.

## Match the writer's voice

If the user provides a sample of their own writing, analyze it before rewriting:

1. Read the sample first. Note sentence length, word choice, paragraph openings, punctuation, repeated phrases, and transitions.
2. Match those habits. Do not replace casual words with formal ones or remove deliberate quirks.
3. If there is no sample, use the guidance below.

A writing sample takes priority over the style rules in `references/english-tells.md`. If the sample uses sentence dashes, keep them at about the same rate and spacing. Spacing when dashes are allowed: follow the sample; without a sample, the house style; without either, the target locale's column in localization.md. If the sample opens sentences with "And" or fragments for rhythm, keep that too. The tells list describes what AI produces by default; a real writer's deliberate habits are not tells.

### Dimmer check

Models imitating a writer keep the writer's level of difficulty in relative terms but lower it in absolute terms: shorter sentences, fewer long words, more generic phrasing. Reusing the sample's openers and matching its total word count does not count as matching its voice. After drafting, compare the draft with the sample on two numbers:

- average words per sentence
- share of words with seven or more letters

If either is clearly lower in the draft (roughly under three-quarters of the sample's value), the draft has been flattened. Rebuild sentences the way the sample builds them, for example subordinate clauses, a qualification inside the sentence, a causal `because` chain. Fill them only with facts and stances the brief supplies. Never pad length with invented claims, reasons or observations; a shorter draft with bracketed gaps beats a long one with invented content. Invented content includes expert generalisations (`the biggest pitfall is usually…`, `most councils…`), advice or diagnoses the brief does not give, and scene details (`on the train home`). Writing them in the writer's voice does not make them supplied. When the brief has too few facts, build the long sentences from the facts you have plus bracketed gaps. The sample's sentence length overrides the register defaults below.

## Personality: when it fits

Removing AI patterns is only half the job. The result should still sound like a person.

When personality fits, keep the writer's opinions, uncertainty, mixed feelings, humor, asides, and uneven rhythm. Do not add opinions or first-person language where they do not belong. Never invent facts to make the text feel personal.

## Register and formality

Infer from genre and communicative situation, not merely from the deliverable's price or deadline. Pick the row that fits; the humor column is a rule, not a hint.

| Register | Sentences | Fragments | Contractions | Humor, personality, understatement |
| --- | --- | --- | --- | --- |
| Marketing / social | short, varied | yes | yes | yes, when the writer's voice supports it |
| Customer email / proposal | medium | sparingly | yes in email; proposals follow house style | sparingly |
| Trade press / analysis | varied, long allowed | no | sparingly | dry, only when supported |
| Internal note | short, telegraphic | yes | yes | yes |
| Operations, status, release notes | short, full sentences | no | yes | **no** |
| Legal, regulatory, security | full sentences | no | no, unless house style allows | **no** |

Keep the register already in use when editing. Do not switch a casual piece to formal mid-edit, and do not loosen a formal piece unless asked.

## WRITE mode intake

Before composing from a brief, ask only what the brief does not already answer. Use a numbered list or the host's question tool, then wait for one reply:

1. **Who is the reader?** One person, a company or team, or the public?
2. **What kind of text?** Marketing or social; customer email or proposal; trade press or analysis; internal note; operations, status or release notes; legal, regulatory or security?
3. **What should the text achieve?** Inform, persuade, get the reader to act, reassure, or document?
4. **Where are your readers?** One country (which?), several countries (which?), or worldwide? Ask whenever the brief does not state it; never infer it. The answer selects the target locale. See the Target locale rule in SKILL.md and `references/localization.md`.

Answer 2 selects a register row. Answer 3 sets the ending: a get-the-reader-to-act text ends on the ask, a reassure text ends on what happens next, a document text does not end on a send-off. Answer 3 also sets the reading effort:

- **Inform, document, or get the reader to act** in instructions, notices, status updates or UI text: low reading effort is the goal. Short, predictable sentences are correct here. Do not add variation or rarer words to sound less like AI.
- **Persuade**, and any text meant to hold attention (proposals, cover letters, opinion pieces, LinkedIn posts): the flat, even-length draft with the most obvious word in every slot is the weakness. Choose the more precise word, not the fancier one (fancier is E7 and E11), and let sentence length follow the argument. Readers skim AI-smoothed text more and engage less with it.

Intake answers steer form. They are never written into the copy. Do not ask for facts; use placeholders.

## Pre-flight

- **Sender.** `we` only when the brief speaks as or names the writing organization; `I` only for a named individual; otherwise impersonal or `[sender]`. Never invent a sender or addressee to make a passive active.
- **Point first.** The point comes in the first or second sentence.
- **Concrete beats adjectives.** Use supplied numbers and names instead of adjectives; otherwise `[number]`.

## Channel

Brief-based WRITE defaults. They do not apply in source-bound modes.

- **LinkedIn:** point in the first sentence, short paragraphs, up to three hashtags or none.
- **Customer email:** the subject line carries the point, no greeting theater, one ask at the end.
- **UI text:** imperative on buttons: `Save`, not `Save your changes now`.

## Checklist before delivering new copy

- Reader, text type and goal settled (asked or inferred).
- Target locale settled (asked, given or international); locale scan passed.
- Sender rule applied.
- Register chosen and held throughout.
- Every fact from the brief used; every missing fact a visible bracketed placeholder.
- No invented facts, names, numbers, dates, quotes or citations.
- Writer's sample (if given) drives sentence length, punctuation and word choice, and the draft passes the dimmer check.
- Reading effort matches the goal: plain for instructions and notices, not flattened for persuasion.
- Register row's humor column respected.

## Worked WRITE example

**Brief:** *"LinkedIn post announcing that we are launching a backup solution for small businesses. Max 150 words."*

**Intake:** the brief names LinkedIn, so question 2 is answered. "For small businesses" describes the market, not necessarily the addressee, so questions 1, 3 and 4 stay open. Answers here: a company or team; get the reader to act; worldwide.

**Pre-flight:** register marketing/social; sender `we` (the brief speaks as `we`); target international English. The brief gives no product name, scope or requested action, so those stay bracketed.

**Final version:**
> We are launching [product name]: backup for small businesses. [What does it cover?]
>
> [What should the reader do?]

**Missing before publishing:** `[product name]`, `[What does it cover?]`, `[What should the reader do?]`.

The post is well under the 150-word limit, and thin on purpose. The brief supports the launch, the product category and the audience; everything else stays visible as a gap. At this length, deliver only the final version and the placeholder list.
