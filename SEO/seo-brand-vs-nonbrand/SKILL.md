---
name: seo-brand-vs-nonbrand
description: Splits Google search performance into brand searches (people who already know you) and non-brand searches (people finding you through SEO), so real SEO progress isn't hidden or flattered by brand demand. Builds one brand pattern, checks it against Google's own branded filter where available, and ships a monthly table with brand clicks, non-brand clicks, non-brand share and year-over-year change, plus the hidden-query share and top non-brand queries. Use when the user says "brand vs non-brand", "branded traffic", "non-branded growth", "is SEO actually working", "organic growth without brand", "how much traffic is from our name", "set up brand terms". Run before judging any SEO result. Not for explaining a sudden drop (use seo-traffic-drop) or for which pages earn money (use seo-money-pages).
---

# Brand vs non-brand

Brand searches grow with ads, PR and word of mouth. Non-brand searches grow with SEO. Mixing them hides both stories.

Read `seo-context.md` for brand terms. If missing, propose a list from the site name, product names and common misspellings, and ask the user to confirm before computing anything.

## Why this matters

Brand searches usually rank your site at position 1 and get a high click-through rate, so a small rise in brand demand adds many clicks. A TV campaign, a launch or a news story can lift total clicks while non-brand clicks fall, and the report says "SEO is up". The reverse also happens: brand demand dips after a paid campaign ends and SEO looks broken when non-brand is growing.

Splitting the two gives each team the number it can move. Non-brand clicks are the honest measure of SEO reach; brand clicks are a measure of awareness. Every other report in this pack should quote both.

## Get the data

Clicks and impressions by month for 16 months (or as many as exist), split into brand and non-brand, plus the site's total clicks per month without any query filter.

- **Search Console API or MCP**: dimensions `query` and `date` with your pattern applied, or the `brandedClassification` filter for Google's own split.
- **Export**: Search Console website, Performance, last 16 months, with the built-in Branded / Non-branded query filter if the property has it, or a custom regex. Export the Dates tab; sum days by month.
- **No data**: needs Search Console. Offer to write the brand pattern now so it is ready.

Request bodies, export steps, column names and validation: `references/data-recipes.md`.

## Two ways to classify brand, and when to use each

| | Your own pattern (regex or term list) | Google's branded queries filter |
|---|---|---|
| How it works | Matches the words you list | An AI-assisted classifier run by Google; includes misspellings, other languages and unique product names without the brand |
| History | Every month Search Console keeps (16 months) | From 21 February 2026 only |
| Editable | Yes | No |
| Availability | Any property | Top-level properties with enough queries and impressions; not path or subdomain properties |
| Stability | Same rule every month | Google changed it on 5 December 2026 ("precision improvements"), so branded totals can drop from that date with no real change |
| Hidden queries | Can't classify anonymised queries | Google's documentation doesn't say how it treats them |

Decision rule: **use your own pattern for trends and year-over-year numbers**, because it is stable and reaches back 16 months. Where Google's filter exists, use it as a cross-check on the latest full month. If the two non-brand shares differ by more than 5 points, list the top queries Google calls branded that your pattern misses, and offer to add them to the pattern.

## Method

1. **Write one brand pattern**, case-insensitive, covering the brand with and without spaces, product names, unique feature names and misspellings. Example: `(acme|acme\s?app|acmee|acme\s?hq)`. Show it to the user. `references/brand-pattern-guide.md` has a step-by-step build, RE2 rules and test lists.
2. **Watch for traps**:
   - A brand that is also a common word: match only with a product word next to it, or exclude the generic sense.
   - Short brands matching inside other words: use word boundaries (`\bace\b`, not `ace`).
   - Competitor brands: keep them non-brand, but list them in their own line; they show comparison demand.
   - Brands you sell but don't own (a shop stocking other makers' products): those are non-brand for you.
3. **Test the pattern** on the full query list: show the 20 biggest matches and the 20 biggest non-matches that contain any brand-like word. Fix and repeat until both lists look right.
4. **Note anonymised queries.** Search Console hides rare queries, so the sum of query rows is below the site total. Hidden clicks = site clicks minus the sum of query clicks. They are mostly long-tail, so mostly non-brand, but that is an assumption. Report non-brand share two ways: with hidden clicks left out, and with hidden clicks counted as non-brand. If the two differ by more than 10 points, say the true share lies between them.
5. **Compute by month** (complete calendar months only): brand clicks, non-brand clicks, non-brand share, and year-over-year change for each. Add impressions if the user cares about reach.
6. **Optional brand split**: brand navigational (login, sign in, app, support, contact, phone number) vs brand commercial (pricing, reviews, vs, alternatives, discount). Navigational brand clicks are mostly existing customers; commercial brand clicks are prospects deciding.
7. **Read the story**:
   - Non-brand up, brand flat: SEO is working.
   - Brand up, non-brand flat: awareness is growing but SEO isn't.
   - Both up: growth, but check how much non-brand is new pages vs the same pages.
   - Both down: demand or visibility fell (run `seo-traffic-drop`).
   - Non-brand down, brand up: SEO is losing ground behind a brand that hides it. Flag this one clearly.
8. **Check where non-brand growth comes from**: split the non-brand change into pages that already had clicks a year ago and pages that are new since. Growth only from new pages with the old pages falling is a warning, not a win. Also check that the top non-brand "wins" contain no brand-like words your pattern missed before you quote them.

## Decision rules for ambiguous cases

- **Brand + generic term** ("acme gantt chart"): brand. The person named you.
- **Generic term that is also your product name** ("notes app" when the product is "Notes"): non-brand unless the query also contains the company name.
- **Founder or CEO name**: brand, if the user agrees; it behaves like brand demand.
- **Domain typed as a query** ("acme.com"): brand navigational.
- **Old brand names after a rebrand**: brand. Add them to the pattern with a note and the rebrand date.
- **A change in the pattern**: recompute every month with the new pattern. Never mix months computed with different patterns.

## Edge cases

- **Small sites**: when non-brand clicks are under about 100 a month, report counts and 3-month totals, not percentages; a 40% swing can be 12 clicks.
- **New sites** (under 13 months): no year-over-year. Compare each month with the 3-month average before it, and say year-over-year starts in <month>.
- **Seasonal businesses**: lean on year-over-year; month over month mostly shows the season.
- **Several countries or languages**: the brand may be written differently per market (transliterations, local product names). Build one pattern that covers all, and report the split per main market if they differ.
- **Ecommerce**: stocked third-party brands are non-brand for the shop. Store name + product ("acme store trainers") is brand.
- **SaaS**: integrations named after you on other sites ("acme zapier") and unique feature names are brand.
- **Local businesses**: business name + town is brand; "plumber near me" and "plumber leeds" are non-brand. Many local clicks come from the Business Profile, which Search Console doesn't fully show; say so.
- **Brand-heavy sites** (over 80% of clicks are brand): non-brand trends are noisy. Use 3-month rolling totals and show the non-brand line on its own chart.
- **Data lag**: use complete months; the current month and the last 3 days are never in the table.
- **Mid-September 2025**: Google stopped supporting the results-per-page parameter many rank trackers used (`num=100`). Many sites saw fewer desktop impressions and a better average position from then on, with no real change. Compare impressions and position across that date with care; clicks were largely unaffected.

## Common mistakes

- A pattern too broad: `ace` matches "space" and "replace". Use word boundaries.
- A pattern too narrow: missing "acme app", "acmeapp", "acme.io" and misspellings, so brand leaks into non-brand and flatters SEO.
- Counting competitor or stocked brands as your brand.
- Comparing Google's branded filter across 5 December 2026, or before 21 February 2026 where it has no data.
- Changing the pattern between reports without recomputing history.
- Ignoring hidden queries, so the non-brand share looks lower than it is.
- Quoting average position for all queries; brand at position 1 hides non-brand positions. Quote non-brand position on its own.
- Comparing a 28-day period with a calendar month, or a part month with a full one.
- Using lookaheads in the regex; Search Console uses RE2, which doesn't support them.
- Quoting a brand query (or an AI answer to a question that names the brand) as an SEO win.

## Output

```markdown
# Brand vs non-brand: example.com
Period: <first month> to <last complete month>

**In short:** Non-brand clicks were <n> in <month>, <+/-x%> on <same month last year>. Non-brand share: <x%> (<y%> if hidden queries are counted as non-brand).

| Month | Brand clicks | Non-brand clicks | Non-brand share | Brand YoY | Non-brand YoY |
|---|---|---|---|---|---|

**What it means:** <one of the five stories in plain words, with the numbers that support it>

**Brand pattern:** `<pattern>` (case-insensitive). Competitor names tracked separately: <list>.
**Cross-check:** Google's branded filter, <month>: non-brand share <x%> vs <y%> with our pattern. <Queries it counts as brand that we don't, if the gap is over 5 points.>
**Hidden queries:** <x%> of clicks are anonymised by Google and not in query data.

**Top 10 non-brand queries (<month>)**
| Query | Clicks | Impressions | Position | Clicks YoY |
|---|---|---|---|---|

**Competitor-name searches:** <clicks and impressions, top 3 queries>

Data: <source>, <months>, search type Web, <country filter>. Skipped: <checks not run and why>.
```

A full example with calculations is in `references/worked-example.md`.

## Done when

- [ ] The brand pattern was shown to the user and tested on the 20 biggest matches and non-matches.
- [ ] Every month in the table uses the same pattern and is a complete month.
- [ ] Hidden-query share is reported, with non-brand share shown both ways.
- [ ] Google's branded filter was used as a cross-check where available, with its start date and the 5 December 2026 change in mind.
- [ ] The story is one of the five readings, backed by numbers.
- [ ] Competitor-name searches are reported apart from both brand and non-brand.
- [ ] Small numbers are shown as counts, not percentages.

## Rules

- Use the same brand pattern in every report so months compare. Save it in `seo-context.md`.
- Report brand and non-brand separately in every other SEO report you write for this site.
- Never invent clicks for months without data; say where the data starts.
- Only non-brand searches count as SEO wins. Brand searches show awareness.
