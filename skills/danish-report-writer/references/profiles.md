Load when: the brief names a `profile:`, or you must choose section order, length, citation norm or `required_sections` for a Danish report type.

# Report-type profiles

How to use: pick the profile id from `brief.md`. Local rules from the school, institution, supervisor or employer always win over this file. Where a field says `tjek lokale formalia`, no public source fixes it: ask the user for the local rule, do not guess. Source ids (`P1`, `P2` …) point to the `## Profile sources` section in `source-notes.md`. Numbers below are copied from those sources only.

Rule levels and mode effects: `rules.md` only (this file does not restate them). Per profile, only the scope of `L01` (main answer first) and `L05` (headings state the point) is given: both apply to workplace profiles only.

`required_sections` format: semicolon-separated items, checked case-insensitively by the script. Inside one item, `|` separates alternative heading names; any one present satisfies the item (e.g. `Resumé|Abstract|Sammenfatning;Litteraturliste|Kildefortegnelse`). Where the defaults below use alternatives, edit them in `brief.md` if the local heading is named differently.

## Overview

| Profile id | One line |
|---|---|
| `projektrapport` | General project report (higher education, e.g. engineering): problem, solution, result, short process note |
| `synopsis` | Short written overview of a topic or project, often as basis for an oral exam |
| `mundtlig-synopsis` | 2–3 page talking outline for an oral exam presentation |
| `srp` | `Studieretningsprojekt`, stx, 3.g, written product plus oral exam |
| `sop` | `Studieområdeprojekt`, hhx/htx, individual report plus oral exam |
| `sro` | `Studieretningsopgave`, stx, 2.g, training for SRP |
| `praktikrapport` | Internship report: describes tasks, reflects on competence |
| `bachelorprojekt` | Final bachelor project (university or professionshøjskole) |
| `pbl-projekt` | Problem-based project report (AAU-style group project) |
| `notat` | Workplace memo for a named reader |
| `beslutningsoplaeg` | Decision paper / `indstilling` for a manager, board or committee |
| `evalueringsrapport` | Report that assesses an initiative and gives recommendations |
| `statusrapport` | Recurring project status for stakeholders |
| `analyserapport` | Report that presents analysis, conclusions and recommendations |

## School profiles (keep local formalia order)

### `projektrapport`
- Purpose: document a project: task or problem, how it was solved, results, short note on the process.
- Typical reader: supervisor and external examiner (`censor`).
- Section order: `tjek lokale formalia`. Sampled example (P12): report, then process description, then appendices; front matter with `resumé/abstract`.
- First: `tjek lokale formalia`.
- Length: `tjek lokale formalia`. One example: max 30 `normalsider` of 2400 characters incl. spaces; front page, summary, contents, references and appendices excluded (P12, engineering, 2018 guide).
- Citation: `tjek lokale formalia`; default per `sources-and-citations.md`.
- `required_sections`: tjek lokale formalia
- Workplace profile: no (`L01` and `L05` do not apply).
- Sources: P12, P6.

### `synopsis`
- Purpose: short written overview of a work, either as process paper or as written basis for an oral exam (P7).
- Typical reader: examiner and `censor`; the student too, as speaking aid.
- Section order: tjek lokale formalia. Sampled element list (P6): `Indledning`, `Problemformulering`, `Metode`, `Analyse`, `Konklusion`, `Perspektivering`; not all apply.
- First: `tjek lokale formalia`.
- Length: `tjek lokale formalia` (varies by subject and level).
- Citation: `tjek lokale formalia`.
- `required_sections`: tjek lokale formalia
- Workplace profile: no (`L01` and `L05` do not apply).
- Sources: P5, P7, P6.

### `mundtlig-synopsis`
- Purpose: structure for a ~10 minute exam presentation (P5, P19). Not graded itself (P5).
- Typical reader: the student at the exam; examiner and `censor`.
- Section order: problem statement, key points and facts, theory/method/material discussion, summarising conclusion, perspective with questions for further study (P5).
- First: the problem statement (`problemformulering`).
- Length: 2–3 pages is common; ask the teacher for the exact number (P5). One subject guide (samfundsfag) recommends max 2–3 pages excl. reference list (P19).
- Citation: include a reference list (P5, P19); style `tjek lokale formalia`.
- `required_sections`: tjek lokale formalia
- Workplace profile: no (`L01` and `L05` do not apply).
- Sources: P5, P19.

### `srp`
- Purpose: independent in-depth project on a self-chosen area, usually two subjects; ends in an oral exam (P1).
- Typical reader: supervisor-examiner and `censor`; written for an interested reader at gymnasium level (P1).
- Section order: local; the product covers front page, contents, notes, reference list and summary (P1). `Resumé` is placed normally before the contents (P1).
- First: `resumé` (in Danish; a short summary of problem, main results and conclusions, typically 10–20 lines) (P1).
- Length: 15–20 `normalsider` of 2400 characters incl. spaces; the summary counts, front page, contents, notes, reference list, figures and tables do not; appendices are not assessed (P1). Some subjects (e.g. maths, physics) may use a page count instead (P1).
- Citation: precise enough for the reader to find the source; the system may differ by school and subject; be consistent (P1).
- Missing summary is a defect in the overall assessment (P1). Answer the assignment text (`opgaveformulering`) given by the school (P1).
- `required_sections`: Resumé|Abstract; Indholdsfortegnelse; Litteraturliste|Kildefortegnelse
- Workplace profile: no (`L01` and `L05` do not apply).
- Sources: P1.

### `sop`
- Purpose: individual report from the `studieområde`, basis for an oral exam. Sampled for hhx only (P2); for htx `tjek lokale formalia`.
- Typical reader: supervisor-examiner and `censor`.
- Section order (hhx, P2): front page, assignment text, summary, contents, introduction, method considerations, answer to the assignment, conclusion, notes, reference list, optional appendices.
- First: assignment text and `resumé`; the summary sits before contents and introduction (P2).
- Length (hhx): 15–20 `normalsider` of 2400 characters; front page, contents, notes, reference list, figures and appendices excluded (P2).
- Citation: `tjek lokale formalia`; P2 only requires references and a reference list.
- `required_sections`: Resumé|Abstract; Indholdsfortegnelse; Indledning; Metodeovervejelser; Konklusion; Litteraturliste|Kildefortegnelse
- Workplace profile: no (`L01` and `L05` do not apply).
- Sources: P2.

### `sro`
- Purpose: multi-subject assignment in late 2.g, practice for SRP; basic philosophy of science and method are included (P1).
- Typical reader: teachers of the subjects; evaluation looks ahead to SRP (P1).
- Section order: `tjek lokale formalia`; the school sets frames (P1).
- First: `tjek lokale formalia`.
- Length: about six to eight pages, per the curriculum quoted in P1. The curriculum sets no detailed frame; the school decides how pages are counted, so check the school guide.
- Citation: `tjek lokale formalia`.
- `required_sections`: tjek lokale formalia
- Workplace profile: no (`L01` and `L05` do not apply).
- Sources: P1.

### `praktikrapport`
- Purpose: describe the internship and reflect on it. One university guide (P4): describing part about 1/3, evaluating part about 2/3; the placement's own evaluation is attached.
- Typical reader: internship supervisor and examiner.
- Section order: describing part (short profile of the organisation, work processes, tasks, choice of theory/method), then evaluating part (link between work and acquired competence, strengths and gaps in the programme, competence development) (P4).
- First: `tjek lokale formalia`. A business-academy example starts with front page, contents, then problem statement or work tasks (P3).
- Length: `tjek lokale formalia`. One example: max 8 `normalsider` of 2400 characters incl. spaces and footnotes; each figure counts 800 characters; front page, contents, reference list, log and appendices excluded (P3, IT security, KEA).
- Citation: `tjek lokale formalia`; P3 requires a reference list covering all cited sources.
- `required_sections`: tjek lokale formalia. Example list (P3, KEA only): problem statement or work tasks; main sections incl. reflections; conclusion; reference list.
- Workplace profile: no (`L01` and `L05` do not apply).
- Sources: P3, P4.

### `bachelorprojekt`
- Purpose: final programme project showing the student can formulate, analyse and process a problem in a bounded field (P10, P9).
- Typical reader: supervisor and external `censor`.
- Section order: standard elements (P6): `Abstract`, `Indledning`, `Problemformulering`, `Metode`, `Redegørelse og teori`, `Analyse`, `Diskussion`, `Konklusion`, `Perspektivering`; order and names vary by subject (IMRAD in natural science).
- First: `tjek lokale formalia`; sampled programmes require a summary (P8, P9, P10).
- Length varies. Examples: max 25 `normalsider` of 2400 characters per student, excl. appendices, summary and reference list; two students 37.5 (P8, psychology AU); 25–30 `normalsider` for one student (P9, AAU); CBS example: 40 `normalsider` for 1 student, up to 80 for 4–5, summary of 1–3 pages counts toward the limit, plus a separate 1–4 page management report (P11); DTU: agreed with main supervisor (P10). Use `tjek lokale formalia`.
- Citation: `tjek lokale formalia`.
- `required_sections`: Resumé|Abstract|Sammenfatning|Ledelsesresumé. All sampled programmes require a summary; DTU and AAU require it in English (P9, P10).
- Workplace profile: no (`L01` and `L05` do not apply).
- Sources: P6, P8, P9, P10, P11.

### `pbl-projekt`
- Purpose: group project report built on a self-chosen, supervisor-approved problem; the report is basis for the exam (P9 shows the AAU pattern for the bachelor project).
- Typical reader: supervisor and `censor`.
- Section order: `tjek lokale formalia`; the semester description sets it. A process description often comes with the report (P12).
- First: `tjek lokale formalia`.
- Length: depends on group size. Example, AAU bachelor project: 1 student 25–30 `normalsider`; 2–3 students 45–55; 4–5 students 50–60 (P9). Other AAU modules differ.
- Citation: `tjek lokale formalia`.
- `required_sections`: tjek lokale formalia
- Workplace profile: no (`L01` and `L05` do not apply).
- Sources: P9, P12.

## Workplace and public-sector profiles (answer first)

### `notat`
- Purpose: neutral, factual account that clarifies a problem or need; often with options (P14).
- Typical reader: a named reader such as a mayor, management team or project group (P14).
- Section order (answer first): summary of purpose, key points and recommendation at the top; then facts; then options with pros and cons; then a short ending. Source model P14 is head–body–tail (introduction with purpose and key points, body, short end with recommendation). The skill rule `L01` moves the recommendation into the opening summary.
- First: purpose and main answer, in two to four sentences.
- Length: `tjek lokale formalia`. The AU guide puts a decision paper at 1–2 pages, max 3 (P13); use that only if the reader expects it.
- Citation: only where sources are used; default per `sources-and-citations.md`.
- `required_sections`: tjek lokale formalia
- Workplace profile: `L01` and `L05` apply (levels: `rules.md`).
- Sources: P14, P13.

### `beslutningsoplaeg`
- Purpose: let the reader decide, discuss or take note. The recommended action states which of these it is (P13).
- Typical reader: university management, board, committee or leadership group (P13).
- Section order (AU template, answer first): topic title, `Resumé` (purpose and context), `Indstilling` (conclusion; max three short points as rule of thumb), `Sagsfremstilling` (details, no new key points), economic consequences, communication, case officer, involvement, deadline, appendices (P13). Board version: title, summary text, recommendation, appendices.
- First: `Resumé` then `Indstilling`.
- Length: ideal 1–2 pages, max 3; move the rest to appendices (P13).
- Citation: appendices numbered and named (`Bilag 1: …`); other sources `tjek lokale formalia`.
- `required_sections`: Resumé|Sammenfatning; Indstilling
- Workplace profile: `L01` and `L05` apply (levels: `rules.md`).
- Sources: P13.

### `evalueringsrapport`
- Purpose: show what an initiative achieved and give grounded recommendations.
- Typical reader: commissioner, decision makers, practitioners.
- Section order (answer first): `Resumé` or `Konklusion` early, so readers find results without searching; then purpose, method, results, recommendations (P15, P16).
- First: short summary with assignment (`opdrag`), purpose, method choice and results; keep it as short as possible (P15). Public examples place a management summary in chapter 1 (P16).
- Length: `tjek lokale formalia`.
- Citation: `tjek lokale formalia`.
- `required_sections`: Resumé|Abstract|Sammenfatning|Ledelsesresumé
- Workplace profile: `L01` and `L05` apply (levels: `rules.md`).
- Sources: P15, P16.

### `statusrapport`
- Purpose: snapshot of project status for stakeholders.
- Typical reader: sponsor, steering group, customer.
- Section order (answer first): one textbook template (P18): executive summary with main conclusion; key events since last report; follow-up on open items; then status and action plan where needed. The full list is in P18; `tjek lokale formalia` for the rest.
- First: executive summary (`Resumé`).
- Length: `tjek lokale formalia`.
- Citation: normally none; internal documents named in text.
- `required_sections`: Resumé|Abstract|Sammenfatning|Ledelsesresumé|Executive summary|Overordnet status
- Workplace profile: `L01` and `L05` apply (levels: `rules.md`).
- Sources: P18.

### `analyserapport`
- Purpose: present analysis, findings and recommendations from an investigation.
- Typical reader: commissioner or authority; may be several readers.
- Section order (answer first): summary of conclusions and recommendations as chapter 1; then data and method; analysis; recommendations (P17, P15). Sources show practice, not a fixed standard.
- First: `Sammenfatning` with conclusions and recommendations.
- Length: `tjek lokale formalia`.
- Citation: `tjek lokale formalia`; default APA 7 for workplace if nothing is given, stated as assumption.
- `required_sections`: Resumé|Abstract|Sammenfatning|Ledelsesresumé
- Workplace profile: `L01` and `L05` apply (levels: `rules.md`).
- Sources: P17, P15, P16.
