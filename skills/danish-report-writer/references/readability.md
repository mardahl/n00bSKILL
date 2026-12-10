Load when: you brief a section writer, review readability (`L01`–`L08`), or do the basic language pass because `danisher` is not used.

# Readability: read once, front to back

Test: a reader who knows the field but not the writer can read the report once, front to back, and never has to jump ahead or guess. Language rules (`rapportsprog`) and the drafting process are at the end.

## L rules with examples

Type, level and mode effects of every rule are in `rules.md` only.

**L01** (profiles marked workplace in `profiles.md`): main answer in a summary at the start.
- Dårligt: Rapporten starter med baggrund og metode; anbefalingen står på side 9.
- Godt: Side 1: `Resumé: Vi anbefaler leverandør B, fordi den er 12 % billigere og leverer hurtigere. Beslutning ønskes senest 1. marts.`

**L02** define an abbreviation at first use.
- Dårligt: `Vi sender data til KMD i marts.`
- Godt: `Vi sender data til KMD (Kommunedata) i marts.`

**L03** explain a term before it is used.
- Dårligt: `Resultatet viser en høj churn. Churn er forklaret i bilag 2.`
- Godt: `Churn, altså andelen af kunder, der forlader os, var høj.`

**L04** every table and figure is referenced in the text, before it or next to it.
- Dårligt: `Tabel 2: Salg pr. måned` står alene; teksten nævner den aldrig.
- Godt: `Salget steg hver måned (se tabel 2).` og derefter `Tabel 2: Salg pr. måned`.

**L05** (workplace profiles): headings state the point.
- Dårligt: `## Økonomi`
- Godt: `## Projektet overholder budgettet med 40.000 kr. til overs`

**L06** each section answers one question; the end leads on to the next.
- Dårligt: Afsnittet blander mål, budget og risici og slutter midt i en liste.
- Godt: Afsnittet svarer kun på `Hvad koster det?` og slutter: `Næste afsnit viser, hvad det koster ikke at gøre noget.`

**L07** no forward references to content the reader needs now. The script lists every cross-reference for review.
- Dårligt: `Som forklaret i afsnit 6 er modellen vigtig; se afsnit 6 for resultatet.`
- Godt: `Modellen forudsiger salget med 5 % usikkerhed; antagelserne står i metodeafsnittet ovenfor.`

**L08** every appendix is referenced from the main text.
- Dårligt: `## Bilag 3` findes, men teksten nævner kun bilag 1 og 2.
- Godt: `Spørgeskemaet står i bilag 3.` i brødteksten, eller fjern bilag 3.

## Drafting process (`skriveproces`)

Keep drafting and polishing apart:
1. Write raw content: facts, data, observations, arguments, source points.
2. Reorder before you polish sentences.
3. Cut irrelevant material and add missing support while the prose is rough.
4. Rewrite into coherent Danish only after content and order are stable.
5. Correct spelling, commas, punctuation, formatting and references last.

Do not make a first draft sound finished.

## Basic rapportsprog pass (when `danisher` is not used)

Run on `rapport.md`; never change a fact marker, number, quote or `[@key]`. In `coach` or `audit` mode the pass is comments-only: give the comments in the chat and in a `## Sprogkommentarer` section in `tjek.md`; do not edit `rapport.md`; the writer applies them.
- Write for the `målgruppe` in `brief.md`, not for everyone.
- Use `fagsprog` only when the reader can use it. Do not simplify the subject; simplify the language.
- Prefer active wording where responsibility matters.
- Replace inflated academic phrasing with direct Danish; cut filler and stiff translated-English constructions.
- Spelling, commas, punctuation last.
- Phone test: could you say this sentence to a `fagfælle` you do not know? If not, rewrite it.

After the pass: rerun `check_report.py`; note in `status.md` that `danisher` was not used.
