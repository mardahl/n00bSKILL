Load when: you classify material, fill `kilder.md`, write or audit citations, or render the kildefortegnelse (draft or export).

# Sources and citations

## What counts as a source

- Google, image search, chatbots and other AI tools are discovery tools, not sources (rule `E04`, blocking). Never list them in `kilder.md`. Find the real document they pointed to and cite that. If an AI tool was used, record it as a tool in the AI-help log in `status.md` and mention it per local policy; do not put it in the kildefortegnelse as evidence.
- Known limit: `E04` matches tool names in the entry text. If a legitimate source's title mentions a chatbot (for example a report about ChatGPT), the finding appears; review it, and if the source is genuine, record it under `## Kendte huller` in `status.md` as accepted.
- Every external claim, quote, graph, figure, dataset, interview, web page, PDF, broadcast or observation needs a traceable source.
- Use exact digital locations (page URL or DOI), not vague homepage links.
- Do not list unused sources (rule `E03`: every entry in `kilder.md` is cited, every citation has an entry).
- Cut interesting material outside the `afgrænsning`.
- Explain what each source contributes alone and together with the others (rule `E06`).

Classify material as `selve stoffet`, `nødvendig baggrundsviden` or irrelevant. Only the first two belong in the report.

The bibliography is evidence infrastructure: plan it while selecting sources, audit it before delivery.

## Syntax in the Markdown master

- In text: `[@key]` or `[@key, s. 12]`; several: `[@a; @b]`.
- Register: `kilder.md`, one line per source: `- [@key] <full reference>`. Key pattern `[A-Za-z0-9_-]+`, e.g. `dst2025`.
- The master never holds rendered citations. On export render the style from `brief.md` `citation_style` and build the kildefortegnelse.
- Audit mode with a report that has native citations (no `[@key]`): `E03` is only a heuristic; compare by hand and give advisory findings.

## Style choice

Use local `formalia` first. If none are given, default to APA 7 for higher education and workplace, and record it in `brief.md` under `## Antagelser` as `citation_style: apa7 (antagelse)`. No blanket preference for footnotes; use notes only where the style (Chicago notes) or the local rules require them.

## Danish forms

- Page: `s. 12`, range `s. 12–15`. Editor: `(red.)`. See also: `jf.`. No year: `u.å.`. Retrieved: `Hentet 3. marts 2026 fra <url>`.
- Several authors: Danish `og`, not `&`, in running text; APA reference list may keep `&`; follow local rules.

### APA 7 (author–date)

- In text: `(Hansen, 2024, s. 12)`; two authors `(Hansen & Nielsen, 2024)`; three or more `(Hansen m.fl., 2024)`.
- Book: `Hansen, A. (2024). Titel i kursiv (2. udg.). Forlag.`
- Web report: `Danmarks Statistik. (2025). Titel. https://…`
- No date: `Hansen, A. (u.å.). Titel. Hentet 3. marts 2026 fra https://…`

### Harvard (author–date, Danish practice)

- In text: `(Hansen 2024, s. 12)`.
- Book: `Hansen, A. (2024) Titel i kursiv. 2. udg. By: Forlag.`
- Web: `Danmarks Statistik (2025) Titel. Tilgængelig på: <url> (Hentet: 3. marts 2026).`
- Details vary by institution: check the local guide.

### Chicago (notes)

- Footnote: `1. Anders Hansen, Titel (By: Forlag, 2024), 12.`
- Short note after first use: `2. Hansen, Titel, 14.` Same source again directly after: `3. Smst.` (`samme sted`)
- Bibliography: `Hansen, Anders. Titel. By: Forlag, 2024.`

## Other source types (adapt the chosen style)

- Data set: author or owner, year, title, `[Datasæt]`, publisher, URL or table id, retrieval date. Example APA: `Danmarks Statistik. (2025). FOLK1A: Befolkningen [Datasæt]. https://…`
- Internal company document: `Virksomhed. (2025). Titel [Internt dokument]. Version/dato. Placering.` State that it is not public. Do not cite a document the reader cannot reach unless the formalia allow it; attach it as an appendix if allowed (and reference the appendix).
- Interview: `Efternavn, F. (2026, 4. marts). Interview med <rolle>. [Personlig kommunikation]`. Many styles keep personal communication out of the reference list and cite it in text only; follow the local rule. Consent and anonymisation: `method-and-data.md`.
- AI tool: cite only as a tool, per local policy: name, version, date, purpose, e.g. `Brugt til feedback på disposition (Claude, 5. marts 2026).` Never as source for a fact.
