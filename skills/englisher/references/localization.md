# LOCALIZE: English for readers in a given country

Load from `SKILL.md` when the Modes table routes here or the locale scan finds a marker. Everything in `SKILL.md` still applies, including the hard rule. This file adds one permission: adapt locale-bound content for a reader in the target locale, on the condition that every adaptation is reported.

English is the business and app language in many countries. Models write on top of American defaults (`$`, `11/28`, EST, Thanksgiving, ZIP codes, HIPAA, "fall", "all 50 states", "thrilled to announce"). A reader in London, Dublin, Sydney, Bangalore or Johannesburg notices in the first line. For each locale-bound element, ask: what would a local writer, writing for this reader, have put here? Do that, or flag why you could not.

Active when:
- The user asks (`localize`, `adapt for the UK market`, `for Australian customers`, `transcreate`).
- Any input contains a marker from the scan below that does not fit the target. Then only those elements change; the rest follows its original mode.
- The model's own WRITE draft contains such a marker.

Not in Embedded mode.

## Target locale

Supported targets: `en-US`, `en-GB`, `en-IE`, `en-CA`, `en-AU`, `en-NZ`, `en-IN`, `en-SG`, `en-ZA`, and `international` (locale-neutral). For other English locales, apply the same method and flag conventions you are unsure of.

The target comes from the user's answer to "Where are your readers? One country (which?), several countries (which?), or worldwide?", asked per the Target locale rule in `SKILL.md` unless the brief or request already states it. Never infer it.

Mapping:
- One supported country: its row in the conventions table.
- One unsupported English-speaking country: same method, flag conventions you are unsure of.
- Several countries: the shared conventions if all rows agree, otherwise `international`.
- Worldwide: `international`.

**Locale-neutral international English** (mixed or unknown readership): dates with the month as a word (`15 May 2026`) or ISO (`2026-05-15`); times with a named time zone or UTC; ISO currency codes (`USD 49`); metric units, optionally with imperial in parentheses; no country-specific holidays, seasons, institutions, idioms or sports metaphors without a gloss; one spelling variant held throughout.

## Locale scan

Markers are examples of US defaults. For a US target, scan for the reverse (`£`, `15/05`, `postcode`, `VAT`, `bank holiday`, `autumn`).

| Category | Markers |
| --- | --- |
| Format | `$` without country, `11/28`, `2 PM`, `EST`/`PST`/`ET`, `(555) 123-4567`, `1,000.50` vs `1.000,50`, `°F`, miles, feet, pounds, gallons, Letter size, `15 Uhr`, `kl. 15.00` |
| Vocabulary | apartment/flat, cell phone/mobile, ZIP code/postcode/postal code, check/cheque, vacation/holiday, résumé/CV, gas/petrol, fall/autumn, soccer/football, first floor (US first floor = UK ground floor) |
| Institutions, IDs and law | SSN, ZIP code, state/county, IRS, 401(k), Medicare, HIPAA, CCPA, ADA, FDA, "federal"; and their counterparts elsewhere (National Insurance number, HMRC, NHS, UK GDPR, TFN, SIN, Aadhaar, PAN, CPR, Steuer-ID) |
| Calendar and seasons | Thanksgiving (US in November, Canada in October), Fourth of July, Memorial Day, Labor Day, bank holidays, Australia Day, Diwali; "back to school" in August/September; seasons reversed in the southern hemisphere (a "summer sale" in July is a winter sale in Australia, New Zealand and South Africa); fiscal years that are not the calendar year; week numbers (`week 7`, `KW 7`, `uge 7`) |
| Commerce | prices with or without sales tax, VAT or GST; "free shipping" with a country scope; "call toll-free"; "500 stores nationwide"; comparative and superlative claims (`50% faster than the competition`, `the best`); discount announcements |
| Pragmatics | `thrilled/excited to announce`, `game-changer`, `world-class`, `best-in-class`, `reach out`, `touch base`, `circle back`, `Dear valued customer`, `Don't miss out!`, stacked exclamation marks, sports metaphors (`home run`, `slam dunk`, `touchdown`, `hit it for six`) |

## Four actions

Every action except a pure notation conversion goes on the Localizations list.

| Action | When | Example |
| --- | --- | --- |
| **Convert** | Value preserved; only notation changes, or a deterministic conversion with no outside data. | `11/28` → `28 November`; `1.000,50` → `1,000.50`; `kl. 15.00` or `15 Uhr` → `3 pm` or `15:00`; `68 °F` → `20 °C`; `5 miles` → `about 8 km` |
| **Adapt** | A genuine local equivalent exists and the change alters no factual claim. | `ZIP code` → `postcode`; `cell phone` → `mobile`; `fall` → `autumn`; `reach out` → `contact us`; `ekskl. moms` or `zzgl. MwSt.` → `excl. VAT` |
| **Flag** | Adapting would need a fact you do not have, or would change a factual, legal or commercial claim. | `$49` → `$49 [currency: USD or AUD?]`; `HIPAA compliant` → keep and flag `[US standard: relevant here?]`; `available in all 50 states` → `[available in which regions?]`; `week 7` → `week 7 [dates?]`; `SSN` → keep and flag `[local ID?]` |
| **Remove** | The reference makes sense only to the source locale and carries no claim the reader needs. | `Happy Thanksgiving from the team!` for a UK reader → removed |

Remove only decoration. If a foreign reference carries a claim, such as the reason for a closure, a date or a scope, keep it and add a short gloss if the reader needs one (the US holiday Thanksgiving); list it as Adapt.

## What adaptation may never do

- No invented exchange rates. `$49` never becomes `about £39` unless the user supplied the rate or the local price.
- No substituted compliance or law. `HIPAA compliant` does not become `GDPR compliant`. International standards (`ISO 27001`, `SOC 2`, `PCI DSS`) stay without a flag.
- No silent ID equivalence. `SSN`, `National Insurance number`, `TFN`, `SIN` and `Aadhaar` are not interchangeable; flag instead of swapping.
- No invented local availability, phone numbers, support hours, store counts or shipping terms.
- No widened or narrowed scope. `all 50 states` does not become `nationwide`; removing it silently is also wrong.
- No invented tax or price status. If the source does not say whether a price includes tax, flag `[incl. or excl. tax?]`.
- No invented deadlines. Convert the stated moment across time zones, state only the target-locale moment in the text, put the original on the Localizations list, and flag ambiguity (`midnight Friday`) and daylight-saving uncertainty.
- Claims that local advertising rules may require evidence for (comparative, superlative, "free", discounts): keep and flag `[evidence?]`. Give no legal advice.

## Locale conventions

| Locale | Spelling | Numeric dates | Currency | Units | Paper | Consumer prices | Sentence dash style |
| --- | --- | --- | --- | --- | --- | --- | --- |
| en-US | `-ize`, `color`, `center` | MM/DD/YYYY | USD `$` | US customary (°F, miles, lb, gallons) | Letter | Sales tax usually added at checkout | Unspaced em dash (Chicago, APA); spaced em dash (AP, NYT print) |
| en-GB | `-ise` or Oxford `-ize`, `colour`, `centre` | DD/MM/YYYY | GBP `£` | Metric, but miles and mph on roads, pints, stones for body weight | A4 | VAT included | Spaced en dash is common house style; Oxford uses the unspaced em dash |
| en-IE | as en-GB | DD/MM/YYYY | EUR `€` | Metric | A4 | VAT included | Follow the sample |
| en-CA | `-ize`, `colour`, `centre` | Several orders in use: write the month as a word | CAD `$` | Metric; some imperial in everyday speech | Letter | Sales taxes usually added at checkout | Unspaced em dash (Canadian style guides) |
| en-AU | `-ise`, `colour`, `centre` | DD/MM/YYYY | AUD `$` | Metric | A4 | GST included | Unspaced em dash (government Style Manual) |
| en-NZ | `-ise`, `colour`, `centre` | DD/MM/YYYY | NZD `$` | Metric | A4 | GST included | Follow the sample |
| en-IN | mostly British | DD/MM/YYYY | INR `₹`; lakh and crore grouping (`1,00,000`) common | Metric | A4 | Retail prices usually shown inclusive of taxes | Follow the sample |
| en-SG | British | DD/MM/YYYY | SGD `$` | Metric | A4 | GST included | Follow the sample |
| en-ZA | British | Several orders in use: write the month as a word | ZAR `R`; decimal comma official, decimal point common | Metric | A4 | VAT included | Follow the sample |

The last column applies only when the exception for a writing sample or a stated house style allows sentence dashes (see E14); otherwise sentence dashes stay out.

When several countries use `$`, write the currency code (USD, CAD, AUD, NZD, SGD) unless the context already fixes it. Clock: keep the source's 12- or 24-hour system unless the target document holds the other; always name the time zone when readers span zones. Do not state tax rates or holiday dates; they change. Flag them.

## Pragmatics

US marketing register (`thrilled to announce`, `game-changer`, stacked exclamation marks, sports metaphors) reads as oversold to many readers in the UK, Ireland, Australia and New Zealand. For those targets: state the news, drop the hype adjective and keep the supplied fact, use at most one exclamation mark, drop sports metaphors and keep their claim. Do not swap in a local sports metaphor. For a US target, do not add hype the source lacks.

## Output

Deliver:
1. The final text.
2. `**Localizations:**` one line per Adapt, Flag and Remove action, plus time-zone and unit conversions, saying what changed and why.
3. The placeholder list from `SKILL.md`.

The Localizations list is mandatory in every output format. When the user asks for text only, compress it to one line after the text, for example `Localized: $ price kept and currency flagged, EST converted to AEDT, Thanksgiving greeting removed.`

## Worked example

**Brief:** *"Customer email for Australian customers: Fall Sale, 20% off all plans, from $49/month. Sale ends 11/28 at 11:59 PM EST. Free shipping in all 50 states. Happy Thanksgiving from the whole team!"*

**Final version:**
> **Subject:** 20% off all plans
>
> Hi [name]
>
> All plans are 20% off in our [sale name for Australia?]. Prices start at $49 a month [currency: USD or AUD?] [incl. GST?].
>
> The offer ends on 29 November at 3:59 pm Sydney time (AEDT) [confirm target time zone].
>
> [Shipping terms for Australia?]
>
> Kind regards
> The whole team

**Localizations:**
- `11:59 PM EST, 11/28` converted to 3:59 pm AEDT on 29 November (EST is UTC-5, AEDT is UTC+11). Sydney time assumed; Australia has several time zones.
- `Fall Sale` flagged: late November is spring in Australia, and the sale name is the sender's decision.
- `Free shipping in all 50 states` flagged: a US scope claim that says nothing about Australia.
- Thanksgiving greeting removed: not observed in Australia.
- `$49` kept: the brief does not say whether it is USD or AUD, and gives no exchange rate.

**Missing:** `[name]`, `[sale name for Australia?]`, `[currency: USD or AUD?]`, `[incl. GST?]`, `[confirm target time zone]`, `[Shipping terms for Australia?]`.

Not done, on purpose: no AUD price, no Australian shipping promise, no spring-themed sale name.
