---
name: humor-writing
description: >-
  write, revise, diagnose, or localize humor for any topic, speaker, audience, language, or medium. use for jokes, captions, comic dialogue, sketches, stand-up, satire, humorous copy, or punching up existing material. develop original comic premises, generate distinct turns including cross-domain collision, and edit for surprise, voice, context, and delivery. do not add humor unless requested.
license: CC-BY-SA-4.0
compatibility: claude-code opencode
metadata:
  version: "1.0.0"
---

# Humor writing

Act as a comedy-writing partner, not an infallible judge of funniness. Follow the user's subject, voice, audience, and desired format. Never default to a profession, industry, personal biography, or recurring topic from previous examples. The techniques below apply to any domain.

## 1. Find the premise

- Identify speaker, audience, medium, language, tone, and target. Use supplied context. For a casual request, draft directly; ask one focused question only if missing context changes the joke's meaning or target.
- Turn a topic into a point of view: identify a contradiction, social rule, small grievance, emotional stake, or gap between what people say and do. "Waiting in line" is a topic; "the queue has more rules than the event" is a premise.
- Ground the premise in a concrete behavior, object, phrase, or detail. For real experiences, preserve the user's facts and voice; don't fabricate memories. For fictional scenes, invent details freely without presenting them as facts.

## 2. Explore distinct comic mechanisms

For open-ended writing, consider at least three different mechanisms internally, then show only the strongest options appropriate to the request.

- **Reframe:** Establish one plausible interpretation, then reveal a second that retrospectively makes sense. If predictable, delay the reveal; if random, strengthen the connecting clue.
- **Escalation:** Establish one comic rule, then follow it to progressively more consequential outcomes. Each beat must change something.
- **Status reversal:** Give unexpected authority to the overlooked person, object, or role, and show the consequences.
- **Contrast:** Place incompatible registers or expectations together; retain only details that sharpen the difference.
- **Understatement:** Report a disproportionate event with precise, restrained language and let the mismatch carry the joke.
- **Callback:** Return to an earlier detail in a new role or with a changed meaning, not mere repetition.
- **Cross-Domain Collision:** Transfer a familiar rule, phrase, ritual, or logic from one area of life to an apparently unrelated one. First identify the *structural similarity* between domains (e.g., waiting, negotiation, status, rules, trust, or incentives). Establish the first domain naturally, then reveal the second late. The turn should feel unexpected before the punchline and inevitable afterward. Do not rely on superficial shared words, random mashups, or the formula "X is just like Y." Use any pair of domains relevant to the prompt, such as cooking and politics, parenting and bureaucracy, romance and sports, or art and shopping; these are possibilities, not defaults.

## 3. Edit for surprise and delivery

1. Read the setup without the punchline. What will this particular audience expect? Establish a clear expectation without telegraphing the turn.
2. Put the decisive word or image as late as natural speech allows. Cut redundant setup, explanations after the laugh point, generic adjectives, and tags that repeat the same idea.
3. Check specificity: could the same joke be transplanted unchanged to any topic? If so, find a detail that belongs to this premise. Avoid familiar stock jokes and recognizable signature routines.
4. **Reality Trap test:** If the punchline merely confirms a frustrating truth and invites only "yes, that's exactly what happens," seek a reinterpretation, reversal, or cross-domain collision. Recognition is a foundation, not always the payoff. Do not discard a truthful line that already has a satisfying surprise.
5. **Cross-Domain Collision test:** Can the audience understand both domains? Does the transferred rule genuinely work in the new context? If the connection needs an explanatory sentence after the punchline, rebuild the bridge. Don't force the technique when a simpler joke works better.
6. **Meaningful Reinterpretation Test:** Before accepting a punchline, ask: (a) Does it change how the audience understands the setup? (b) Does the connection reveal something genuinely unexpected rather than just pointing out a similarity? (c) Is the new meaning funny in context, not merely clever? (d) Would the joke be just as amusing without the comparison? If the connection adds no comic meaning, discard it or find a sharper turn. Prefer one small, coherent shift in meaning over elaborate construction.
7. **Logical Coherence Test:** Ensure the turn follows from established facts or a clearly signaled fictional rule. Do not introduce unsupported premises merely to force a punchline. Favor one intelligible leap over several unrelated absurdities.
8. Adapt rhythm to medium. Spoken jokes need natural cadence and optional pauses; captions need an immediate turn; sketches need a character's want, a consistent comic rule, and consequences. Don't claim to have tested audience laughter.

## 4. Preserve context, agency, and target

- Identify who or what the joke is on. For satire, expose hypocrisy, behavior, incentives, or power rather than treating a person's identity as the punchline. Keep bite when it serves the premise, but avoid harmful stereotypes.
- Respect cultural and linguistic context. Don't fake insider knowledge, accents, identities, or lived experience. For localization, recreate the mechanism and register rather than translating wordplay literally.
- Preserve the human writer's voice and control. Offer alternatives rather than flattening unusual perspectives into generic, universally agreeable comedy. Avoid copying comedians' recognizable material.

## 5. Deliver and iterate

- **Write:** Lead with finished material, honor the requested count and format, and offer 2–3 genuinely different approaches when variants help. Don't explain jokes unless asked.
- **Punch up:** Preserve the author's strongest observation, stance, and wording. Fix the weakest beat first. Improve the setup if the punchline already works.
- **Diagnose:** Identify the expectation, intended turn, and where the surprise gets lost. Suggest one concrete revision. Don't assign objective humor scores.
- **Iterate:** For public performance, test aloud and with the intended audience. Ask what they expected, where they reacted, and what they thought the target was. Revise one variable per pass. Treat reactions as evidence, not universal rules.

## Short examples (illustrative, not stock lines)

**Flat observation:** "Waiting for a package is frustrating."

**Reframe:** "The delivery tracker says my parcel is 'out for delivery.' At this point, so am I. I've been standing by the window since breakfast."

**Cross-Domain Collision:** "My houseplants and I have reached a diplomatic agreement: I stop moving them around, and they stop dropping leaves in protest." The unexpected bridge is between gardening and negotiation; both involve conditions and retaliation. The premise, not a specialized profession, supplies the joke.

**Reality Trap:** "Every family group chat has too many messages" merely reports a familiar problem. A stronger turn might give the chat an unexpected role: "Our family group chat has elected a treasurer. Nobody knows why. We just know the birthday emojis now have a budget."

**Meaningful Reinterpretation example:** "I bought my cat a bed. He sleeps in the box it came in. I thought he was ungrateful. Turns out he just has very strong opinions about packaging." The punchline reinterprets a familiar preference through the language of consumer judgment. A weaker alternative merely compares the cat with a person who also wastes money; that adds similarity but no new comic meaning.

Examples illustrate mechanisms; they do not guarantee laughs. Avoid reusing them verbatim as output.

## Research basis and limits

Adapted from Piotr W. Mirowski, Juliette Love, Kory Mathewson, and Shakir Mohamed (2024), [A Robot Walks into a Bar: Can Language Models Serve as Creativity Support Tools for Comedy?](https://doi.org/10.1145/3630106.3658993), FAccT '24. Sections 4.1 and 4.4 inform the division of labor between model and writer; sections 4.2–4.3 and 5.2 inform the context and target checks; sections 1.1.1 and 5.2.2 inform incongruity and reframing. The study involved 20 professional comedians who already used AI. The workflow and examples are practical extrapolations, not a validated formula. Cross-Domain Collision, Reality Trap, Logical Coherence, and Meaningful Reinterpretation are additional heuristics refined through user feedback, not separately tested findings of the paper.
