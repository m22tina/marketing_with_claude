# Building and testing a brand pattern

One pattern, saved in `seo-context.md`, used in every report. Search Console, Data Studio (formerly Looker Studio) and GA4 all use RE2 regex.

## Step 1: list the brand words

Collect from the site, the user and the query data:

| Source | What to take |
|---|---|
| Homepage, footer, About page | Company name, legal name, former names |
| Product and pricing pages | Product names, plan names that are unique ("Example Pro" yes, "Pro" no) |
| Feature pages | Feature names that only you use |
| Domain | `example.com`, `example.io`, `example app` |
| Search Console queries containing the first 4 letters of the brand | Misspellings, spaced and joined forms ("exampleapp", "example app", "exmaple") |
| The user | Founder name (if they want it counted), old brand names, nicknames |

## Step 2: write the pattern

Template:

```
(?i)\b(example|exampel|exmaple|example\s?app|example\s?hq|example\.(com|io))\b
```

Rules:

- Start with `(?i)` so case doesn't matter.
- Wrap the alternation in `\b( ... )\b` so `ace` doesn't match "space".
- Use `\s?` for optional spaces: `example\s?app` matches "exampleapp" and "example app".
- Escape dots: `example\.com`.
- RE2 has no lookaheads (`(?=`, `(?!`) or backreferences (`\1`). To exclude a generic sense, run a second "doesn't match" filter instead.
- Keep it under a few hundred characters; long lists of misspellings rarely add clicks. Add the ones that appear in your data.

## Step 3: brands that are common words

If the brand is a dictionary word ("Orbit", "Notion", "Harvest"), matching the word alone counts generic searches as brand.

Options, from best to simplest:

1. Match the brand only next to a product word: `\borbit\s?(app|software|login|pricing|crm)\b`.
2. Match the brand alone, then exclude known generic phrases with a second filter: `\b(orbit of|earth orbit|orbit gum)\b`.
3. Match the brand only with the domain: `\borbit\.(com|io)\b`.

Say which option you chose in the data line.

## Step 4: test

Pull all queries for the latest complete month, then show two lists:

- **Top 20 matches by clicks.** Every one should be a search for this company. Any generic search here means the pattern is too broad.
- **Top 20 non-matches that share 4 or more letters with a brand word.** Any search for this company here means the pattern is too narrow.

Fix and rerun until both lists are clean. Show both lists to the user once.

## Step 5: competitor and stocked brands

Build a second pattern for competitor names (from `seo-context.md`). Queries matching it are non-brand, but report them on their own line: they are comparison demand, a sign that a comparison page or section could earn clicks.

For shops, brands they stock are non-brand. Only the shop's own name counts as brand.

## Step 6: record it

Add to `seo-context.md`:

```
Brand pattern: (?i)\b(example|exampel|exmaple|example\s?app)\b  (set 2026-12-08; test lists checked)
Competitor pattern: (?i)\b(competitor-a|competitor-b)\b
```

When the pattern changes, write the date and recompute every month shown in the next report.

## Sample test lists

With the Step 2 template pattern:

| Query | Matches? | Right? |
|---|---|---|
| example login | Yes | Yes |
| example app pricing | Yes | Yes |
| exampel | Yes | Yes (misspelling) |
| exampleapp | Yes | Yes |
| example.com | Yes | Yes |
| example vs competitor-a | Yes | Yes (brand comparison) |
| examples of project plans | No | Yes (`\b` stops "examples") |
| project management software | No | Yes |
| competitor-a pricing | No | Yes (goes to the competitor line) |
| gantt chart example | Yes | **No**: generic use of the word |
| for example | Yes | **No**: generic use of the word |

The last two rows are the common-word trap. A real company with this name would switch to option 1 in Step 3 (brand next to a product word, plus the domain and the misspellings), then rerun the test.
