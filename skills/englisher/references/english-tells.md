# English tells: E1–E38 with worked examples

Load when auditing or editing English text, or when a scanner check needs a worked example.

AI prose has *specific* tells. Generic dryness without those tells is just dry writing. Do not treat polish as proof.

Every **After** below is derivable from its own **Before**: no new content and no change to attribution, reporting verb, modality, tense, aspect, stance words, actor, negation or quantifier scope. When an example removes a claim, a **Task:** line shows the user's request that authorizes it. Without such a request, EDIT keeps the claim.

**Fix** lines are defaults for WRITE from a brief. In EDIT and source-bound WRITE, the hard rule in SKILL.md decides: preserve every source proposition and protected string, and apply a fix only when it changes no meaning. Where a fix asks for a concrete fact or a named source, use it only when the input supplies it; otherwise keep the source wording and bracket the gap.

## Content tells

### E1. Inflated importance

**Words to watch:** stands/serves as, a testament/reminder to, vital/significant/crucial/pivotal/key role/moment, underscores/highlights its importance/significance, reflects broader, setting the stage for, marks/represents a shift, key turning point, evolving landscape, indelible mark

**Task:** *Remove the unsupported significance claim.*

**Before:**
> The Statistical Institute of Catalonia was officially established in 1989, marking a pivotal moment in the evolution of regional statistics in Spain.

**After:**
> The Statistical Institute of Catalonia was officially established in 1989.

### E2. Name-dropping to prove importance

**Words to watch:** independent coverage, local/regional/national media outlets, written by a leading expert, active social media presence

**Task:** *Remove the "active social media presence" framing.*

**Before:**
> Her views have been cited in The New York Times, BBC, Financial Times, and The Hindu. She maintains an active social media presence with over 500,000 followers.

**After:**
> Her views have been cited in The New York Times, BBC, Financial Times, and The Hindu, and she has over 500,000 social media followers.

The outlets and the follower count are facts; keep them. Only the "active social media presence" framing goes.

### E3. Shallow analysis with -ing phrases

**Words to watch:** highlighting/underscoring/emphasizing..., ensuring..., reflecting/symbolizing..., contributing to..., showcasing...

**Task:** *Remove the evaluative phrase; keep what the colors symbolize.*

**Before:**
> The temple's color palette of blue, green, and gold resonates with the region's natural beauty, symbolizing Texas bluebonnets, the Gulf of Mexico, and the diverse Texan landscapes.

**After:**
> The temple's colors, blue, green, and gold, symbolize Texas bluebonnets, the Gulf of Mexico, and the diverse Texan landscapes.

### E4. Sales language and brochure puffery

**Words to watch:** boasts a, vibrant, rich (figurative), profound, enhancing its, showcasing, exemplifies, commitment to, nestled, in the heart of, bustling hub, stands as a testament to, groundbreaking (figurative), renowned, breathtaking, must-visit, stunning

**Fix:** Replace puffery with specifics the input supplies. In WRITE, if none are supplied, cut the adjective or write a bracketed gap such as [what is notable?].

**Test:** If the paragraph could be pasted into a travel blog unchanged, rewrite it.

**Task:** *Remove the travel-brochure language.*

**Before:**
> Nestled within the breathtaking region of Gonder in Ethiopia, Alamata Raya Kobo stands as a bustling hub with a rich cultural heritage and stunning natural beauty.

**After:**
> Alamata Raya Kobo is in the Gonder region of Ethiopia.

### E5. Vague sources

**Words to watch:** Industry reports, Observers have cited, Experts argue, Some critics argue, several sources/publications (when few cited)

**Before:**
> Due to its unique characteristics, the Haolai River is of interest to researchers and conservationists. Experts believe it plays a crucial role in the regional ecosystem.

**After:**
> The Haolai River interests researchers and conservationists because of its unique characteristics. Experts believe it plays a crucial role in the regional ecosystem. [source?]

In EDIT, keep the claim and its vague attribution, and mark the gap. Name a source only when the input supplies one. Never invent a source.

### E6. Formulaic challenges and outlook sections

**Words to watch:** Despite its... faces several challenges..., Despite these challenges, Challenges and Legacy, Future Outlook

**Task:** *Cut the formulaic outlook sentence.*

**Before:**
> Despite its industrial prosperity, Korattur faces challenges typical of urban areas, including traffic congestion and water scarcity. Despite these challenges, with its strategic location and ongoing initiatives, Korattur continues to thrive as an integral part of Chennai's growth.

**After:**
> Despite its industrial prosperity, Korattur has the traffic congestion and water scarcity typical of urban areas.

## Language tells

### E7. Overused AI words

**High-frequency list:** Actually, additionally, align with, crucial, delve, emphasizing, enduring, enhance, fostering, garner, highlight (verb), interplay, intricate/intricacies, key (adjective), landscape (abstract noun), pivotal, quietly, showcase, tapestry (abstract noun), testament, underscore (verb), valuable, vibrant

One instance in isolation is not a tell. Clusters are.

**Before:**
> Additionally, a distinctive feature of Somali cuisine is the incorporation of camel meat. An enduring testament to Italian colonial influence is the widespread adoption of pasta in the local culinary landscape.

**After:**
> A distinctive feature of Somali cuisine is camel meat. Pasta is widely used in Somali cuisine, a lasting result of Italian colonial influence.

### E8. Avoiding is and are (verb inflation)

**Words to watch:** serves as/stands as/marks/represents [a], boasts/features/offers [a]

**Fix:** Test each against a simple "is" (or "has"); if nothing is lost, use the simple form. Reserve elevated verbs for moments that earn it.

**Before:**
> Gallery 825 serves as LAAA's exhibition space for contemporary art. The gallery features four separate spaces and boasts over 3,000 square feet.

**After:**
> Gallery 825 is LAAA's exhibition space for contemporary art. It has four separate spaces and over 3,000 square feet.

### E9. Negative parallelism: not X but Y, and clipped negative endings

**Phrases to watch:** it's not just X, it's Y; not merely X but Y; not just [tired], but [haunted]; no X, no Y. A balanced antithesis across sentences — `Where the old system was rigid, the new one is flexible` — is the same shortcut to sound profound at a larger scale.

**Fix:** Flag repeat use; state plainly what the thing is. Allow rarely, only at genuinely pivotal moments.

**Task:** *Remove the negative parallelism.*

**Before:**
> It's not just about the beat riding under the vocals; it's part of the aggression and atmosphere. It's not merely a song, it's a statement.

**After:**
> It is about the beat riding under the vocals and also part of the aggression and atmosphere. It is a song and also a statement.

**Before (tailing negation):**
> The options come from the selected item, no guessing.

**After:**
> The options come from the selected item, so there is no guessing.

Do not insert a subject, actor or modality absent from the source. If the negation cannot be made grammatical without one, keep the wording and flag it.

### E10. Forced groups of three (mechanical rule-of-three)

**Phrases to watch:** Near-every list forced into triads ("cold, quiet, and unforgiving"; "economically, socially, and culturally"; "innovation, inspiration, and industry insights").

**Fix:** In WRITE, vary list length. In EDIT, keep every supplied item; vary the structure only. Dropping items needs a task that authorizes shortening.

**Task:** *Make the event description less formulaic; cut the promotional second sentence.*

**Before:**
> The event features keynote sessions, panel discussions, and networking opportunities. Attendees can expect innovation, inspiration, and industry insights.

**After:**
> The event has keynote sessions and panel discussions, plus networking opportunities.

### E11. Synonym cycling (elegant variation) and repeated sentence openings

Use one clear name for the same subject across sentences and paragraphs. AI introduces synonym roulette (e.g. town → settlement → community → urban center) to avoid repeating a noun.

**Fix:** Repeat the honest word that matches the narrator's voice; choose consistency over variety. For repeated openings, merge sentences, change the subject when that helps, or begin with the action.

**Before (synonym cycling):**
> The protagonist faces many challenges. The main character must overcome obstacles. The central figure eventually triumphs. The hero returns home.

**After:**
> The protagonist faces many challenges and must overcome obstacles, but eventually triumphs and returns home.

**Before (repeated openings):**
> She noted the door. She noted the lock on it. She filed both away.

**After:**
> She noted the door and its lock, then filed both away.

Do not ban the repeated word. Fix the repeated sentence pattern. The remaining sentence may still start with "She."

### E12. False from X to Y ranges

**Task:** *Remove the false range.*

**Before:**
> Our journey through the universe has taken us from the singularity of the Big Bang to the grand cosmic web, from the birth and death of stars to the enigmatic dance of dark matter.

**After:**
> We have covered the singularity of the Big Bang, the cosmic web, the birth and death of stars, and dark matter.

### E13. Passives that hide a known actor

**Before:**
> No configuration file needed. The results are preserved automatically by the sync service.

**After:**
> A configuration file is not needed. The sync service preserves the results automatically.

A passive is not a tell by itself. In EDIT, make it active only when the source names every role. Never invent "you", "we" or "the system" as the actor.

## Style tells

### E14. Em and en dashes

In the final text, do not use em dashes (—), spaced en dashes ( – ), double hyphens ( -- ) or spaced hyphens ( - ) as sentence dashes. Use a period, comma, colon or parentheses, or rewrite the sentence. Exception: the user's writing sample or a stated house style that uses dashes; then match its rate and spacing. Spacing when dashes are allowed: follow the sample; without a sample, the house style; without either, the target locale's column in localization.md. The EDIT source is the text under review, not a writing sample. Number and date ranges are not sentence dashes: see typography.md.

**Correct dash use (never flag):**
- Ranges, closed up: `pages 10–20`, `1914–18`. Not after `from` or `between`: `from 10 to 20`.
- Connections between equal items: `Boston–Hartford route`, `mother–daughter relationship`.
- Modifiers with an open compound: `post–World War II era`. A prefix on an already hyphenated compound keeps hyphens: `non-English-speaking`.

**Before:**
> The new policy — announced without warning — affects thousands of workers. The changes -- long overdue according to critics -- will take effect immediately.

**After:**
> The new policy, announced without warning, affects thousands of workers. The changes, long overdue according to critics, will take effect immediately.

### E15. Too much bold text

**Before:**
> It blends **OKRs (Objectives and Key Results)**, **KPIs (Key Performance Indicators)**, and visual strategy tools such as the **Business Model Canvas (BMC)** and **Balanced Scorecard (BSC)**.

**After:**
> It blends OKRs (Objectives and Key Results), KPIs (Key Performance Indicators), and visual strategy tools such as the Business Model Canvas (BMC) and Balanced Scorecard (BSC).

Remove the bold, not the expansions.

### E16. Lists with bold mini-headings

**Before:**
> - **User Experience:** The user experience has been significantly improved with a new interface.
> - **Performance:** Performance has been enhanced through optimized algorithms.
> - **Security:** Security has been strengthened with end-to-end encryption.

**After:**
> The user experience has been significantly improved with a new interface, performance has been enhanced through optimized algorithms, and security has been strengthened with end-to-end encryption.

### E17. Title case in headings

**Before:**
> ## Strategic Negotiations And Global Partnerships

**After:**
> ## Strategic negotiations and global partnerships

### E18. Decorative emoji

**Before:**
> 🚀 **Launch Phase:** The product launches in Q3
> 💡 **Key Insight:** Users prefer simplicity

**After:**
> Launch phase: the product launches in Q3.
>
> Key insight: users prefer simplicity.

Remove the emoji and bold; keep the labels and what each label governs.

### E19. Curly quotation marks (not a tell — see typography)

Curly quotes come from Word, macOS, Google Docs and most CMSes auto-curling human-typed text; LLM output is usually straight quotes. Presence alone is not evidence either way. Quote-style *consistency* is a typography issue: see `typography.md` and the false-positives list below.

## Chatbot artifacts

### E20. Chatbot text left in the answer

**Words to watch:** I hope this helps, Of course!, Certainly!, You're absolutely right!, Would you like..., let me know, here is a...

**Task:** *Remove the chatbot framing.*

**Before:**
> Here is an overview of the French Revolution. The revolution began in 1789 amid financial crisis and food shortages. I hope this helps! Let me know if you'd like me to expand on any section.

**After:**
> The French Revolution began in 1789 amid financial crisis and food shortages.

### E21. Knowledge-limit disclaimers and gap-fill guesses

**Words to watch:** as of [date], Up to my last training update, While specific details are limited/scarce..., based on available information, not publicly available, maintains a low profile, likely [grew up/studied/began]

**Before (cutoff disclaimer):**
> While specific details about the company's founding are not extensively documented in readily available sources, it appears to have been established sometime in the 1990s.

**After:**
> The company's founding is not well documented in readily available sources. It appears to date from the 1990s.

**Task:** *Remove the speculation about her background.*

**Before (speculative gap-fill):**
> Information about her early life is not publicly available, suggesting she maintains a low profile. She likely grew up in a middle-class household, which shaped her later interest in education reform.

**After:**
> Information about her early life is not publicly available.

Never present a guess as a fact.

### E22. Overly agreeable openings

**Task:** *Remove the flattery.*

**Before:**
> Great question! You're absolutely right that this is a complex topic. That's an excellent point about the economic factors.

**After:**
> This is a complex topic. You raised a point about the economic factors.

## Filler and hedging tells

### E23. Filler phrases

**Before → After:**
- "In order to achieve this goal" → "To achieve this"
- "Due to the fact that it was raining" → "Because it was raining"
- "At this point in time" → "Now"
- "In the event that you need help" → "If you need help"
- "The system has the ability to process" → "The system can process"
- "It is important to note that the data shows" → "The data shows"

### E24. Stacked qualifiers

**Phrases to watch:** to be fair, it's also possible, could potentially, might arguably, in some cases it may

Keep a qualifier only when the source supports it and the meaning needs it. Remove caveats that only repair an earlier overstatement. Never remove the last qualification.

**Before:**
> It could potentially possibly be argued that the policy might have some effect on outcomes.

**After:**
> It could be argued that the policy might have some effect on outcomes.

"potentially possibly" stacked on "could" adds nothing; "be argued", "might" and "some" each carry meaning and stay.

### E25. Generic positive endings

**Task:** *Cut the generic ending.*

**Before:**
> The future looks bright for the company. Exciting times lie ahead as they continue their journey toward excellence. This represents a major step in the right direction.

**After:**
> (Cut the paragraph. End on the last concrete fact instead of a send-off. If the source states real plans, use those.)

### E26. Over-hyphenated pairs

**Words to watch:** third-party, cross-functional, client-facing, data-driven, decision-making, well-known, high-quality, real-time, long-term, end-to-end

Keep the hyphen before a noun (`a high-quality report`). Drop it after the noun (`the report is high quality`).

### E27. Pretending to reveal a deeper truth

**Phrases to watch:** The real question is, at its core, in reality, what really matters, fundamentally, the deeper issue

**Task:** *Remove the deeper-truth framing.*

**Before:**
> The real question is whether teams can adapt. At its core, what really matters is organizational readiness.

**After:**
> The question is whether teams can adapt, and what matters is organizational readiness.

### E28. Announcing the next point

**Phrases to watch:** Let's dive in, let's explore, here's what you need to know, now let's look at, without further ado, quick note

A casual phrase such as "one thing that bit me" can have the same problem. Remove the announcement, not just its formal tone.

**Task:** *Remove the announcements.*

**Before:**
> Let's dive into how caching works in Next.js. Here's what you need to know. Next.js caches data at multiple layers, including request memoization, the data cache, and the router cache.

**After:**
> Next.js caches data at multiple layers, including request memoization, the data cache, and the router cache.

### E29. A heading repeated in the first sentence

**Task:** *Remove the heading echo.*

**Before:**
> ## Performance
>
> Speed matters.
>
> When users hit a slow page, they leave.

**After:**
> ## Performance
>
> When users hit a slow page, they leave.

### E30. Writing about the previous version

Documentation and comments should describe the current behavior. Mention the previous version only in change logs, release notes, migration guides and other documents about change.

**Task:** *Remove the history of the change; keep the performance reason.*

**Before:**
> This function was added to replace the previous approach of iterating through all items, which caused O(n²) performance.

**After:**
> This function does not iterate through all items, the approach that caused O(n²) performance.

### E31. Forced punchlines and dramatic fragments

One short sentence can add emphasis. A row of short fragments feels forced.

**Before:**
> Then AlphaEvolve arrived. It had no preference for symmetry. No aesthetic prior. No nostalgia for human taste. The old rules were gone.

**After:**
> Then AlphaEvolve arrived, with no preference for symmetry, no aesthetic prior and no nostalgia for human taste. The old rules were gone.

### E32. Formulaic sayings

**Words to watch:** X is the Y of Z, X becomes a trap, X is not a tool but a mirror, the language of, the currency of, the architecture of

**Task:** *Replace the formulaic sayings with plain statements. The writer explains: symmetric layouts make users trust them; over-efficient processes fail when teams ignore how people actually work.*

**Before:**
> Symmetry is the language of trust. Efficiency becomes a trap when teams forget the human layer.

**After:**
> Symmetric layouts make users trust them. Over-efficient processes fail when teams ignore how people actually work.

Use the plain claim the saying makes. If that claim is unclear, keep the wording and flag it.

### E33. Fake-candid openings

**Phrases to watch:** Honestly?, Look, Here's the thing, The thing is, Let's be honest, Real talk — as standalone hooks or staged pauses before an ordinary point.

**Before:**
> Is it worth the price? Honestly? It depends on how often you'll use it.

**After:**
> Whether it's worth the price depends on how often you'll use it.

### E34. Answering objections no one raised

**Phrases to watch:** This isn't (mainly/really) about, I'm not saying/arguing/trying to, To be clear, Don't get me wrong, You could argue this differently but, Some might say... but

Watch for an unattributed statement about what the writer does not mean, especially when the topic appears nowhere else. A direct claim such as "the API is not thread-safe" is not this pattern.

**Task:** *Remove the defensive asides.*

**Before:**
> This isn't mainly about prompt length, and I'm not arguing that documentation doesn't matter. You could categorize the problem another way, but the issue is whether the agent can use the instruction when it acts.

**After:**
> The issue is not mainly prompt length; it is whether the agent can use the instruction when it acts.

Remove only the unsupported defense. If it contains a real claim, state that claim directly. Keep an objection when the text names its source or answers it in full.

### E35. Rejecting fake alternatives

**Phrases to watch:** A tempting option/approach would be, One might be tempted to, An obvious approach would be, You might think... but, It would be easy to just

**Task:** *Remove the rejected alternative.*

**Before:**
> Session tokens are rotated every 24 hours. A tempting approach would be to rotate them by restarting the auth service on a cron job, but that would drop every active session. Rotation happens in place, and clients refresh transparently.

**After:**
> Session tokens are rotated every 24 hours, in place, and clients refresh transparently.

One rejected option may be valid. Several short, unrelated rejections are a stronger sign. Ask what new information each sentence adds. If it only records an earlier edit, rewrite the paragraph around its main point.

### E36. Metaphor overload

Abstract feelings or poetic conceits glued mechanically to inanimate nouns.

**Phrases to watch:** city breathing with [innovation/energy], tapestry of resilience, dance of [forces], symphony of [flavors/sounds], heartbeat of [the organization], beacon of [hope]

**Fix:** Cut most metaphors. Keep only metaphors that reveal something concrete about scene or character.

**Task:** *Cut the metaphors.*

**Before:**
> After the factory closures, the city built new transit lines and attracted several software firms. It was breathing with innovation, wrapped in a vibrant tapestry of resilience and ambition.

**After:**
> After the factory closures, the city built new transit lines and attracted several software firms.

### E37. Over-explaining meaning (abstract gloss)

A concrete moment followed by an abstract gloss on what it "says about" identity, memory, community, or the human condition, or closing summaries leaning on "overall" or "ultimately."

**Words to watch:** speaks to, says something about, a reminder of our shared, reflection on the human condition, what it says about identity/memory, overall, ultimately, at the end of the day, in the final analysis

**Fix:** End on the action, image, or dialogue. Delete the commentary and verify the passage still works without the abstract lesson.

**Task:** *Delete the abstract gloss.*

**Before:**
> He locked the shop door and walked home in the rain. Ultimately, this quiet ritual speaks to the enduring resilience of the human condition and the universal search for belonging in an uncertain world.

**After:**
> He locked the shop door and walked home in the rain.

### E38. Vague attribution and swapped reporting verbs

AI writes `according to sources` and `experts point out` where a source could be named, then varies the reporting verb to avoid repetition. Credit concretely when the input supplies the source: `The Register reports`, `Microsoft states`, `according to a report from the National Audit Office`. See also E5.

**Words to watch:** according to sources, experts point out, it is reported that, sources say; a reporting verb that changes from sentence to sentence for the same source

Reporting verbs are not stylistic synonyms. `states`, `reports`, `claims`, `estimates`, `argues`, `confirms`, `suggests` and `warns` each carry a different evidential stance and a different level of commitment. `Microsoft states` is neutral; `Microsoft claims` signals doubt; `Microsoft confirms` implies an earlier report; `Microsoft estimates` marks a figure as approximate. Change the verb only when the source supports the new relation. Repeating `Microsoft states...` in several sentences is safer than reassigning the stance, and it is not a tell.

**Fix:** Keep the claimant and the verb the source uses. Name a source only when the input supplies it; otherwise keep the vague attribution and mark `[source?]`.

**Before:**
> Experts point out that the vulnerability is critical. Microsoft states that a patch is available. Microsoft states that the patch should be installed within 14 days.

**After, with only the text above:**
> Experts point out that the vulnerability is critical. [Which experts?] Microsoft states that a patch is available and that it should be installed within 14 days.

The vague claimant, `point out`, `states`, `should` and `14 days` all stayed. The two `states` sentences were merged, not rewritten as `Microsoft confirms` or `Microsoft recommends`, which would change the evidential relation.

**After, with a supplementary source supplied:**
> Supplementary source: *Microsoft's security advisory rates the vulnerability as critical with a CVSS score of 9.8.*
>
> Experts point out that the vulnerability is critical. [Which experts?] Microsoft's security advisory rates the vulnerability as critical with a CVSS score of 9.8. Microsoft states that a patch is available and that it should be installed within 14 days.

The original claim and its vague claimant remain. The displayed source supplies the separate advisory sentence, `rates`, `critical` and `9.8`. Without that input, the added sentence would be fabrication.

## False positives: what not to flag

A person may use some of these patterns. Do not treat any item below as proof by itself. The target is density and co-occurrence, not zero occurrences. Humans use all of these patterns occasionally. Flag clusters and repetition, not isolated instances. Always preserve the author's voice: rewrite toward the writer's register, never toward a neutral average.

- **Perfect grammar and consistent style.** Many writers are professionals or have been edited. Polish does not equal AI.
- **Long sentences and long words.** AI output runs shorter and simpler than human writing, not longer. A long, correctly built sentence is not a run-on and not a tell. In EDIT, do not split a sentence or swap a long word for a short one only to make the text easier or punchier. Split only when the split fixes a named tell (such as E9 or E11) or a grammatical fault, and every causal, contrastive and conditional link survives. Simplify for readability only when the register is instructions or notices, or the user asks for it.
- **Mixed casual and formal styles.** This can reflect the writer's field, age, or personal habits.
- **"Bland" or "robotic" prose.** AI prose has *specific* tells. Generic dryness without those tells is just dry writing.
- **Formal or academic words.** E7 lists specific words that AI writing overuses. Do not simplify every formal word.
- **Letter-style opening or closing.** Salutations and sign-offs predate ChatGPT by centuries.
- **Common transition words in isolation.** *Additionally*, *moreover*, *consequently* are AI-coded only when piled up. One *however* is not a tell.
- **Curly quotes alone.** macOS, Word, Google Docs, and most CMSes auto-curl by default.
- **Em dashes alone.** Many editors and journalists use them. As detection evidence, a lone em dash proves nothing. In output, E14 still applies.
- **One short sentence for emphasis.** Flag dramatic fragments only when several appear in a row.
- **Deliberate repeated openings.** "She came. She saw. She conquered." builds rhythm on purpose. Change it only when the repetition adds nothing.
- **"Honestly" or "look" mid-sentence.** Ordinary in casual writing. The tell is the standalone theatrical opener, not the word itself.
- **Useful limits and disclaimers.** Keep scope statements, legal and safety notices, real corrections, named objections, replies, and FAQ answers.
- **Real alternatives.** Keep options that a reader may consider in a design document, tutorial, or argument. Remove only an unlikely option the text dismisses and never uses again.
- **Unsourced claims.** Most of the web is unsourced. Lack of citations doesn't prove anything.
- **Correct, complex formatting.** Visual editors and templates produce clean output without any AI.
- **Correct technical terminology.** Domain terms in IT, security, cloud, legal, medical and finance writing are precise and predictable by nature, so they can look flat to a detector and to the lists above. They are not AI tells. Do not replace an established term with a plainer paraphrase: `Conditional Access policy enforces MFA` is accurate, not robotic. Product and feature names keep their official spelling and casing. Repeating the same technical term is correct; swapping it for a synonym is E11. The tells are about register and rhythm, not terminology. Fix the flatness, keep the precision.
- **Repeated reporting verbs.** `Microsoft states...` several times in a vendor summary is correct practice, not a tell. See E38.
- **Secondhand text.** Do not rewrite watched phrases inside quotations, titles, proper names, or examples where the phrase is being discussed rather than used.

When unsure, look for several patterns together. One em dash proves nothing. Several stock patterns in the same passage are stronger evidence.

## Human details to keep

These details often carry the writer's voice. Keep them unless they hurt the meaning:

- **Specific, unusual details.** A real address, an odd quote, a phrase such as "the lawyer who used to work upstairs from my dentist."
- **Mixed feelings and unresolved tension.** "I think this is mostly good, but it bothers me, and I can't fully explain why."
- **Dated, era-bound references.** Slang, memes, or in-jokes that map to a specific year and subculture. Models lag by a year or more.
- **Deliberate first-person choices.** Keep a cut or word choice when the writer can explain why it belongs.
- **Variety in sentence length.** Real writing alternates short and long. AI writing tends toward an even, mid-length cadence.
- **Genuine asides, parentheticals, or self-corrections.** "(I keep wanting to say 'almost' here, but it really was certain.)" Models rarely interrupt themselves like this.
