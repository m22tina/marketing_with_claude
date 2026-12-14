# Worked example: seo-setup

A made-up plumbing and heating company. All names, numbers and dates are invented.

## The request

> "Set up SEO for example.com. We're a plumbing firm in Leeds."

Today is 2026-12-08. No `seo-context.md` exists.

## Step 1: what the site already says

Read the homepage, navigation, footer, `/robots.txt` and `/sitemap.xml`:

| Found | Where | Goes into |
|---|---|---|
| "Example Plumbing & Heating, Leeds and Bradford. Gas Safe registered. 24/7 emergency call-outs." | Homepage hero and footer | Sells, Market |
| Menu: Boiler installation, Boiler repair, Emergency plumber, Bathrooms, Areas we cover, Prices, Contact | Navigation | Money pages |
| `/areas/leeds/`, `/areas/bradford/`, `/areas/horsforth/` and 9 more | Sitemap | Money pages (location template) |
| `/prices/` page with a boiler price table | Navigation | Money pages |
| `/blog/` with 64 posts | Sitemap | Content type |
| 118 URLs in total, all English, prices in GBP, no hreflang | Sitemap, pages | Size, Market |
| Contact form and a click-to-call number on every page | Pages | Key events |

Business type: local service. Size: small (118 URLs).

## Step 2: questions (three, not five)

Sells, market and money pages are clear from the site. Three questions remain:

> I've filled in most of this from your site. Three quick questions:
> 1. Which words are your brand? I have "Example Plumbing" and "example plumbing and heating". Any other names or misspellings people use?
> 2. Who are your two or three closest competitors in Leeds search results? If you're not sure, I'll find them from Google.
> 3. Are the boiler installation and repair pages the ones that bring most jobs, or is it emergency call-outs?
>
> Optional: any website changes, moves or busy seasons I should know about, with rough dates?

The user answers:

> 1. People also search "example plumbers leeds" and "exampleplumbing". Our van says "EPH".
> 2. Not sure.
> 3. Boilers are the money. Emergency is volume. We redesigned the site in March 2026 and moved blog posts from /news/ to /blog/. Winter is our busy season.

Decision on "EPH": a three-letter abbreviation also matches unrelated searches. Use it only with a qualifier: "eph plumb" and "eph leeds".

## Step 3: data path

> Do you have Google Search Console or Google Analytics set up?

> We have both. I can export but I don't want to give API access.

Path A, exports. Checks run on the exports the user sends:

| Check | Result |
|---|---|
| Search Console property | `sc-domain:example.com` (Domain property, covers www and non-www) |
| Earliest data | 2025-08-05 (16 months, the full retention) |
| Branded filter in Search Console | Offered for this property |
| GA4 key events | `generate_lead` (contact form), `click_to_call` |
| GA4 organic landing pages | Present: 31 landing pages with sessions in the last 28 days |
| Non-brand clicks, last 28 days | About 2,300 (from the Queries export after removing brand terms) |

Competitors: search "boiler repair leeds", "emergency plumber leeds" and "boiler installation leeds". Two domains appear in the top 5 for all three: rivalplumbers.example and leedsheatingco.example. A national boiler retailer, bigboilers.example, appears for "boiler installation leeds".

## Step 4: the file

```markdown
# SEO context: example.com
Updated: 2026-12-08
Sells: Plumbing, boiler installation and repair, and bathrooms for homes in Leeds and Bradford
Audience: Homeowners and landlords in West Yorkshire
Type: local service
Money pages: /boiler-installation/, /boiler-repair/, /emergency-plumber/, /prices/, /contact/, /areas/*
Key events: generate_lead, click_to_call
Brand terms: example plumbing, example plumbing and heating, example plumbers, exampleplumbing, eph plumb, eph leeds
Brand regex: (?i)example ?plumb|eph (plumb|leeds)
Market: United Kingdom, English; Leeds and Bradford
Competitors: rivalplumbers.example, leedsheatingco.example, bigboilers.example (national)
Data: A Search Console (export), GA4 (export)
Data coverage: Search Console from 2025-08-05; GA4 yes; exports capped at 1,000 rows (not a problem at this size)
Seasonality: peak October to February (boilers)
Notes:
- 2026-03: site redesign; blog moved from /news/ to /blog/ (check redirects)
```

## Step 5: the message to the user

**SEO context saved** for example.com (Updated 2026-12-08).

| Check | Status |
|---|---|
| Search Console | Export; data from 2025-08-05 |
| GA4 | Export; key events: generate_lead, click_to_call |
| Brand terms | 6 terms; checked against the top 50 queries |
| Money pages | 5 pages and 1 pattern (/areas/*) |
| Gaps | Exports stop at 1,000 rows per table, which covers this site today. Year-over-year checks before August 2025 aren't possible. |

**Start with:** `seo-striking-distance`, because the site has steady non-brand clicks (about 2,300 in 28 days) and its boiler pages rank in the top 20 going into peak season. Then `seo-traffic-drop` only if the March redesign shows a step down in the Dates export.

## Why each choice was made

- Only three questions: the site answered the other two.
- "EPH" kept only with a qualifier, so unrelated "eph" searches stay non-brand.
- The redesign went into Notes with a month, because `seo-traffic-drop` and `seo-content-decay` will need it.
- `/areas/*` is a pattern, not 12 URLs, so new location pages are covered automatically.
- Seasonality recorded, so later skills compare winter with last winter, not with summer.
