# Danish Report Writer Source Notes

Primary source: Per Salling, Omatskrive.dk, `Skriv bedre rapporter!`, a 12-part report-writing series.

These notes are paraphrased implementation guidance for the `danish-report-writer` skill. They are not copied source articles.

## 1. Hvad er en god rapport?

URL: https://www.omatskrive.dk/rapportteknik/hvad-er-en-god-rapport/

Core use in skill: Begin with `afsender`, `målgruppe`, `formål`, and report type. A report is `faglig`, `saglig`, concrete, purposeful, and reader-usable.

Agent rules:

- Require sender, target audience, purpose, and intended use before drafting.
- Classify report type as descriptive, explanatory, or investigative/problem-solving.
- Organize for reader needs rather than writer interest.
- Make the report easy to read, understand, and use.

Anti-patterns:

- Treating the report as a school essay, article, or generic assignment.
- Accumulating information without selection or commentary.
- Forgetting the reader as a real person.

## 2. Rapportens struktur

URL: https://www.omatskrive.dk/rapportteknik/rapportens-struktur/

Core use in skill: Separate final report order from drafting order. Write `hovedafsnit` before `serviceafsnit`.

Agent rules:

- Use `serviceafsnit` and `hovedafsnit` as structural categories.
- Build `indledning`, `analyseafsnit`, and `konklusion` around the main question.
- Use the canonical report sections as a final checklist, not as the drafting sequence.

## 3. Rapportens formål

URL: https://www.omatskrive.dk/rapportteknik/rapportens-formal/

Core use in skill: Narrow the topic and define `problemformulering` early.

Agent rules:

- Clarify assignment source and local purpose.
- Narrow from broad `emne` to focused scope.
- Require `målgruppe`, optional `persona`, and an answerable `problemformulering`.
- Reject yes/no, vague, or unbounded questions.

## 4. Hypotesen - det, du vil undersøge

URL: https://www.omatskrive.dk/rapportteknik/hypotesen-det-du-vil-undersoge/

Core use in skill: Convert a topic into an interesting, testable `hypotese` or `arbejdshypotese`.

Agent rules:

- Distinguish `hypotese`, `antagelse`, and `teori`.
- Validate why the investigation matters to the `målgruppe`.
- Define what evidence could support, weaken, or reject the hypothesis.

## 5. En god model til en synopsis

URL: https://www.omatskrive.dk/rapportteknik/en-god-model-til-en-synopsis/

Core use in skill: Use the 9-part synopsis as the planning gate before drafting.

The nine prompts:

1. `Mit emne er ...`
2. `Det er et "problem", at ...`
3. `Det er et "problem" for ...`
4. `Jeg vil undersøge, om "problemet" skyldes ...`
5. `Jeg vil derfor finde svaret på dette spørgsmål ...`
6. `Rapporten skal kunne bruges af ... til at ...`
7. `Jeg vil kun beskæftige mig med ... fordi ...`
8. `Jeg vil bygge rapporten på ...`
9. `Jeg vil gøre sådan-og-sådan ...`

Agent rules:

- Require complete sentences, not keywords.
- Treat the synopsis as future-looking planning, not final report prose.
- Do not copy future-tense method text into the final method section.

## 6. Kilder og data

URL: https://www.omatskrive.dk/rapportteknik/kilder-og-data/

Core use in skill: Make source quality and `kildekritik` part of planning and drafting.

Agent rules:

- Classify material as `selve stoffet`, `nødvendig baggrundsviden`, or irrelevant.
- Reject Google and chatbots as sources.
- Explain why each source matters alone and in relation to other evidence.
- Cut interesting material outside the `afgrænsning`.

## 7. Rapportens hovedafsnit

URL: https://www.omatskrive.dk/rapportteknik/rapportens-hovedafsnit/

Core use in skill: Build `indledning`, `analyseafsnit`, and `konklusion` as a question-answer system.

Agent rules:

- Draft `indledning` from broad field to precise question, scope, method, audience, and purpose.
- Structure analysis as `redegørelse`, `undersøgelse`, `diskussion`.
- Make `konklusion` directly answer `problemformulering`.
- Add `metodekritik` and `perspektivering` only when useful.

## 8. Skriveprocessen

URL: https://www.omatskrive.dk/rapportteknik/skriveprocessen/

Core use in skill: Enforce phased writing.

Agent rules:

- Draft raw `indhold` first.
- Reorder before polishing language.
- Rewrite into coherent Danish only after content and order are stable.
- Correct spelling, punctuation, and commas near the end.

## 9. Godt rapportsprog

URL: https://www.omatskrive.dk/rapportteknik/godt-rapportsprog/

Core use in skill: Add a Danish report-language revision pass.

Agent rules:

- Use `fagsprog` only when the `målgruppe` can use it.
- Do not simplify the subject; simplify the language.
- Prefer active language when responsibility matters.
- Lower unnecessary abstraction and inflated academic phrasing.

## 10. Kildehenvisninger

URL: https://www.omatskrive.dk/rapportteknik/kildehenvisninger/

Core use in skill: Add citation and bibliography audit.

Agent rules:

- Require claim-level references plus full `kildefortegnelse`.
- Prefer `fodnoter` over `slutnoter` unless local rules say otherwise.
- Use precise digital source links.
- Do not list unused sources as used sources.

## 11. Serviceafsnittene

URL: https://www.omatskrive.dk/rapportteknik/serviceafsnittene/

Core use in skill: Treat service sections as the report's `brugsanvisning`.

Agent rules:

- Add or audit `forside`, optional `titelblad/kolofon`, `indholdsfortegnelse`, `resumé`, `forord`, `kildefortegnelse`, and `bilag` as needed.
- Keep table-of-contents depth proportional to report length.
- Remove unused or show-off appendices.
- Reference appendices from the main text.

## 12. Mere om rapportskrivning

URL: https://www.omatskrive.dk/rapportteknik/mere-om-rapportskrivning/

Core use in skill: Local requirements override generic guidance.

Agent rules:

- Ask whether the report is educational, workplace, public-sector, or another institutional context.
- Ask for `retningslinjer`, rubric, template, page count, citation style, and layout rules.
- Do not finalize structure or formatting without explicit rules or stated assumptions.

## Combined Skill Requirements

A Danish report-writing agent should:

- Start with reader, purpose, assignment context, and local requirements.
- Convert topic into a focused `problemformulering` and relevant hypothesis where needed.
- Use a 9-part `synopsis` before full drafting when planning is missing.
- Classify sources and data before writing paragraphs.
- Draft main sections before support sections.
- Audit citations and source list before final delivery.
- Use clear, direct Danish suited to the target audience.
- Treat service sections as the reader's practical guide to the report.

## Profile sources

Used by `profiles.md`. All accessed 2026-12-10. All paraphrased, never copied. Licence "unknown — paraphrased and linked" means no licence statement was found; only short facts (numbers, section names) are taken. "Verified" = page or PDF text read in full or in the relevant part. "Snippet" = seen only in a search-result excerpt; re-check before relying on it.

| Id | Source | Publisher | Licence | Check | Used for |
|---|---|---|---|---|---|
| P1 | `Vejledning til Studieretningsprojektet, stx`, July 2024. https://uvm.dk/media/wcajzmlf/240807-studieretningsprojektet-stx.pdf | Børne- og Undervisningsministeriet (STUK) | unknown — paraphrased and linked | Verified (sect. 4.2.3, p. 12, p. 19–20, p. 23) | `srp` length 15–20 normalsider of 2400 characters, summary rules, front matter; `sro` "ca. seks til otte sider" |
| P2 | `Vejledning til Studieområdet, hhx`, Aug 2025. https://uvm.dk/media/tydly4m1/250819-vejledning-til-studieomraadet-hhx-2025.pdf | Børne- og Undervisningsministeriet | unknown — paraphrased and linked | Verified (text extracted; report element list and 15–20 normalsider). Only hhx read | `sop` |
| P3 | `Praktik (DA) 2026/2027`, IT-sikkerhed. https://katalog.kea.dk/course/4118301/2026-2027 | Erhvervsakademi København (KEA) | unknown — paraphrased and linked | Verified | `praktikrapport` form requirements, max 8 normalsider (one programme only) |
| P4 | `En vejledning i udarbejdelse af praktikrapport`. https://studerende.au.dk/fileadmin/studerende.au.dk/Arts/Undervisning/Praktikopgavevejledning_i_PDF.pdf | Aarhus Universitet, Det Teologiske Fakultet | unknown — paraphrased and linked | Verified (one page) | `praktikrapport` 1/3 describing, 2/3 evaluating |
| P5 | `Synopsis`. https://skrivopgave.kk.dk/begynd-her/opgavetyper/den-danskfaglige-opgave/synopsis | Københavns Biblioteker, skrivopgave.dk | CC BY-NC-SA 2.5 DK (NonCommercial): paraphrased, no text copied | Verified | `mundtlig-synopsis`, `synopsis` |
| P6 | `Opgavens struktur`, rev. 2026-04-16. https://studypedia.au.dk/formalia/opgavens-struktur | Aarhus Universitet, AU Studypedia (CED, AU Library) | unknown — paraphrased and linked | Verified | standard element list for `synopsis`, `bachelorprojekt`, `projektrapport`; says local study regulation prevails |
| P7 | `Synopsis`. https://studypedia.au.dk/formalia/synopsis | Aarhus Universitet, AU Studypedia | unknown — paraphrased and linked | Verified | `synopsis` purpose (process paper or written basis for oral exam) |
| P8 | `Bachelorprojekt - Psykologi`. https://studerende.au.dk/studier/fagportaler/psykologi/bachelorprojekt-og-speciale/bachelorprojekt | Aarhus Universitet, Aarhus BSS | unknown — paraphrased and linked | Snippet only (page body did not load) | `bachelorprojekt` max 25 normalsider per student (two students 37.5), excl. appendices, summary, reference list |
| P9 | `Bachelorprojekt` (BAOL202215), 2026/2027. https://moduler.aau.dk/course/2026-2027/BAOL202215 | Aalborg Universitet | unknown — paraphrased and linked | Verified | `bachelorprojekt`, `pbl-projekt`: page counts by group size, English summary 1–2 pages |
| P10 | `Regler for bachelorprojektet`. https://student.dtu.dk/studieregler/afsluttende-projekter/bachelorprojekt | Danmarks Tekniske Universitet | unknown — paraphrased and linked | Verified | `bachelorprojekt`: summary required (English), length and structure agreed with supervisor |
| P11 | `Bachelorprojekt (2026/2027)`, BA-BKOMO3001U. https://kursuskatalog.cbs.dk/2026-2027/BA-BKOMO3001U.aspx | Copenhagen Business School | unknown — paraphrased and linked | Verified (group scale re-read by reviewer) | `bachelorprojekt` CBS: 40 normalsider for 1 student, 60/70/80 for 2/3/4–5; 1–3 page summary counts; plus 1–4 page management report |
| P12 | `Vejledning til udfærdigelse af projektrapporter`, v1.5, 20 Nov 2018, T. Gregersen. https://studerende.au.dk/fileadmin/user_upload/Vejledning_til_udfaerdigelse_af_projektrapporter_v1.5.pdf | Aarhus Universitet, Ingeniørhøjskolen | unknown — paraphrased and linked | Verified (section 2 only: max 30 normalsider, front matter) | `projektrapport`, `pbl-projekt` (process description) |
| P13 | `Håndbog for den gode sagsfremstilling`, rev. 2026-07-03. https://medarbejdere.au.dk/administration/kommunikation/omdesignet/design/haandbog-for-den-gode-sagsfremstilling | Aarhus Universitet, Universitetsledelsens Stab | unknown — paraphrased and linked | Verified | `beslutningsoplaeg` template, 1–2 pages max 3; also `notat` length caution |
| P14 | `Sådan skriver du et godt notat`. https://bolvigkom.dk/saadan-skriver-du-et-godt-notat/ | BolvigKom (private consultancy, M. Bolvig) | unknown — paraphrased and linked | Verified | `notat` purpose and head–body–tail model. Not an official source |
| P15 | `Den gode evaluering`. https://eva.dk/Media/638507523117971726/Den%20gode%20evaluering.pdf (landing page: https://eva.dk/udgivelser/2016/maj/den-gode-evaluering) | Danmarks Evalueringsinstitut (EVA) | unknown — paraphrased and linked | Verified (reporting advice on summary content; PDF text extraction rough) | `evalueringsrapport`, `analyserapport` |
| P16 | `Sammen på sporet - slutrapport`. https://sbst.dk/Media/638132527492743387/Sammen%20p%C3%A5%20sporet_slutrapport_isbn%20og%20note.pdf | Social- og Boligstyrelsen | unknown — paraphrased and linked | Snippet only (chapter 1 is a management summary) | `evalueringsrapport` example of practice |
| P17 | `Udbud i affaldssektoren - Analyserapport`. https://forsyningstilsynet.dk/Media/638840266189276238/Udbud%20i%20affaldssektoren_Analyserapport_inkl%20h%C3%B8ringsnotat.pdf | Forsyningstilsynet (analysis by Rambøll) | unknown — paraphrased and linked | Snippet only ("1. Sammenfatning") | `analyserapport` example of practice |
| P18 | B. Kousholt, `Kernen i projektledelse`, figures (status report template). https://akademisk.dk/sites/akademisk.dk/public/Downloads/kernen_i._projekt_ledelse._figurer._bjarne_kousholt_4.pdf | Akademisk Forlag | unknown — paraphrased and linked | Snippet only (executive summary first; events since last report; open items) | `statusrapport`. Textbook, not a public standard |
| P19 | `Besvarelse af problemformulering og problemstillinger til mundtlig eksamen i Samfundsfag`. https://studienet.dk/mundtlig-eksamen-i-samfundsfag/forberedelsestiden/synopsis/besvarelse | Studienet.dk | unknown — paraphrased and linked | Snippet only | `mundtlig-synopsis` max 2–3 pages excl. reference list, 10 minute presentation (one subject) |

Gaps and cautions:

- No official public source was found for `notat`, `statusrapport` or `analyserapport` length or required sections. Those fields read `tjek lokale formalia`.
- `srp`, `sop`, `sro`: only the ministry guides were read, not the `bekendtgørelse` texts on retsinformation.dk or the EMU pages. The guides quote the curriculum. `sop` covers hhx only.
- P14 puts the recommendation at the end of a `notat`; the skill rule `L01` puts the answer at the start. The profile follows `L01`.
- Snippet-only sources (P8, P16, P17, P18, P19) must be re-read before their numbers are shown to a user as fact.
