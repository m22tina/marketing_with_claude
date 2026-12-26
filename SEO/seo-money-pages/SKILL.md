---
name: seo-money-pages
description: Joins Google Search Console with GA4 by landing page so SEO work is ranked by conversions and revenue, not impressions. Finds pages that convert but barely rank, traffic that doesn't convert, blog posts that lead to signups or sales, and money pages with no search demand, then estimates what a ranking gain is worth as a range. Ships four tables with an action per page and a list of unmatched URLs. Use when the user says "which pages make money", "SEO revenue", "organic conversions", "which blog posts lead to signups", "prioritise SEO by revenue", "is SEO worth it", "join Search Console and GA4", "conversion rate by landing page". Needs GA4 or another analytics source. Not for a technical site check (use seo-audit) or for a general traffic report (use seo-report).
---

# Money pages

A page that brings 200 visitors who buy beats a page that brings 20,000 who leave. This skill ranks SEO work by what visitors do after they arrive.

Read `seo-context.md` first (money pages, what counts as a conversion, brand terms).

## Why this matters

Search Console ranks pages by clicks and impressions, so most opportunity lists favour informational pages with large audiences and low buying intent. The value of a ranking gain is roughly extra clicks × conversion rate × value per conversion. A page with 3% conversion needs a tenth of the extra clicks that a 0.3% page needs to bring the same result. Joining the two sources by URL shows where each extra click is worth the most, and where traffic arrives but the page fails to move people on.

## Get the data

For the last 90 complete days (28 if the site changes fast and has plenty of traffic; 6 to 12 months if it is small):

- Search Console by page: clicks, impressions, position (and non-brand clicks if possible).
- GA4 organic landing pages: sessions, key events, revenue if the site sells online.

- **APIs or MCPs**: Search Console dimension `page`; GA4 `runReport` with dimension `landingPagePlusQueryString`, filter `sessionDefaultChannelGroup` = "Organic Search", metrics `sessions`, `keyEvents`, `totalRevenue`.
- **Export**: GA4, Reports, Engagement, Landing page, filtered to Organic Search, Share, Download file (CSV); Search Console website, Performance, Pages tab, same dates, Export.
- **No GA4**: say conversions can't be measured. Fall back to the money pages listed in `seo-context.md` and rank by clicks on those.

Request bodies, UI steps, expected columns and file checks: `references/data-recipes.md`. URL clean-up rules: `references/url-join-rules.md`.

## Method

### 1. Agree what counts as a conversion

List the GA4 key events and their counts. Keep the ones that mean business: purchase, sign_up, generate_lead, a demo or quote form, click-to-call on a local site. Drop micro events (scroll, file_download, video_progress, page_view marked as key) unless the user says they matter. Ask the user for a value per conversion; if they don't give one, leave value out and rank by key events.

### 2. Match URLs

GA4 landing pages are paths with query strings; Search Console uses full canonical URLs. Normalise both (strip the domain, query strings, fragments and trailing slashes, lowercase) before joining; the full rules are in `references/url-join-rules.md`. List unmatched pages with their sessions or clicks rather than dropping them silently.

### 3. Per page, compute

Organic sessions, key events, conversion rate (key events ÷ sessions), revenue per session, Search Console clicks, impressions and average position. Also compute the site's organic average conversion rate (all organic key events ÷ all organic sessions).

### 4. Check sample size before judging a rate

A rate from 30 sessions is noise. Judge a page's conversion rate only when it has at least 100 organic sessions and at least 5 key events in the period. Below that, pool pages of the same template (all `/services/*`, all `/blog/*`) and judge the template, or mark the page "too few sessions".

### 5. Build four lists

- **Converters that barely rank**: conversion rate above the site's organic average, and its main non-brand query at position worse than 5. Use the main query's position, not the page's average over all its queries, which mixes in long-tail searches at position 40. Best SEO targets: each extra click is worth more. Hand to `seo-striking-distance` or `seo-titles-and-descriptions`.
- **Traffic that doesn't convert**: top 20% of pages by clicks, conversion rate under a quarter of the average. First click through the path yourself as a visitor (the button, the form, the checkout) and fix anything broken. Then fix the path: a relevant call to action, a link to the product or service page that matches the search, or accept it as awareness content and say so. Low conversions alone never make a page a candidate to cut: it may bring links, brand searches or visits from other channels.
- **Blog posts that assist**: content pages with key events. Protect them (don't merge or cut them in a content clean-up); link from them to money pages.
- **Money pages with no search demand**: pricing, product or service pages with under 50 impressions a month. Check first that the page is indexed (`seo-indexing-health`). Then find the words buyers search for it (search the topic, read the results and the suggestions, check the page's own few queries), retarget its title and H1 with `seo-titles-and-descriptions`, and link to it from the pages in "Blog posts that assist" with those words. If nobody searches for it at all, say so: it is a sales page, not an SEO target.

### 6. Value of a gain

For each page in the first list: extra clicks × conversion rate × value per conversion. Estimate extra clicks from the site's own click-through rate at the target position (the median non-brand CTR of queries at that position, from Search Console). Show a range: the low end uses the site's average conversion rate, the high end the page's own rate. Never show one precise number.

## Decision rules for ambiguous cases

- **Homepage and brand pages** (homepage, login, About): most of their organic traffic is brand searches and their conversion rate is inflated by people who already chose you. Report them, but leave them out of "converters that barely rank".
- **A page converts well but has no position** (not in Search Console): it gets organic sessions from long-tail or anonymised queries, or GA4 credits it wrongly. Check the URL match first.
- **Revenue vs key events disagree**: rank by revenue for shops, by qualified leads for lead generation, by signups for SaaS. Say which.
- **A page in two lists** (high clicks, low conversion, and an assist): keep it in "blog posts that assist"; fix its calls to action, don't cut it.
- **Conversion happens on another domain** (an app subdomain, a booking tool): check GA4 cross-domain tracking. Without it, the landing page gets no credit and the list is wrong.

## Edge cases

- **Small sites**: use 6 to 12 months, pool by template, and show counts ("4 quote requests") instead of rates.
- **New sites**: too little data for rates. Use `seo-context.md` money pages and do the checks that need no data now: each is indexed, linked from the main menu or a related page, and its form or checkout works when you try it as a visitor. Rerun the rates after 3 months.
- **Seasonal businesses**: compare like seasons; a 90-day window in the off-season understates every page.
- **Several countries or currencies**: GA4 reports revenue in the property's currency. Rates differ by market; split by country if one market dominates.
- **Ecommerce**: use revenue per session. Out-of-stock product pages convert at zero for a reason unrelated to SEO; check stock before calling them "traffic that doesn't convert".
- **SaaS**: signup is the usual key event; revenue lands later in a billing system. Ask for a value per signup or a trial-to-paid rate, or rank by signups.
- **Local businesses**: calls and form fills are the conversions. Calls from the Business Profile listing don't pass through the site and aren't in GA4; say so.
- **Consent banners**: GA4 only counts visitors who accept analytics cookies (unless modelling fills gaps), so GA4 sessions can be well below Search Console clicks, and the gap varies by country. Compare ratios, not totals.
- **Key events changed during the period**: use only the days after the change, or say the rate mixes two definitions.
- **No key events set up**: the skill can't rank by conversions. Offer to list which events to mark as key in GA4, then come back in 28 days.

## Common mistakes

- Joining on raw URLs, so `/pricing` and `/pricing/?utm_source=x` are treated as different pages and half the data drops.
- Calling a 10% conversion rate from 20 sessions a winner.
- Counting micro events (scrolls, downloads) as conversions.
- Comparing GA4 sessions to Search Console clicks as if they should match.
- Ranking the homepage first because brand searchers convert.
- Using all-channel conversion rates instead of organic only.
- Treating blog posts with low last-click conversions as worthless; the Landing page report credits key events only to the page that started the session.
- Inventing a value per conversion.
- Dropping unmatched URLs without saying how many sessions they carried.

## Output

```markdown
# Money pages: example.com
Period: <date> to <date>. Conversions: <key events counted>. Organic Search only.

**In short:** Search brought <n> sessions, <n> conversions and <revenue> in the period. <Page 1>, <page 2> and <page 3> carry <x%> of the conversions.

Site organic conversion rate: <x%> (<key events> ÷ <sessions>).

## Converters that barely rank
| Page | Clicks | Position | Sessions | Key events | Conv. rate | Revenue | Value of a gain (range) | Action |
|---|---|---|---|---|---|---|---|---|

## Traffic that doesn't convert
| Page | Clicks | Position | Sessions | Key events | Conv. rate | Revenue | Action |
|---|---|---|---|---|---|---|---|

## Blog posts that assist
| Page | Clicks | Position | Sessions | Key events | Conv. rate | Revenue | Action |
|---|---|---|---|---|---|---|---|

## Money pages with no search demand
| Page | Impressions a month | Clicks | Sessions | Key events | Action |
|---|---|---|---|---|---|

## Too few sessions to judge
<pages or templates under 100 sessions or 5 key events, pooled where possible>

Unmatched URLs: <n> pages, <n> sessions (<x%> of organic sessions). Main reasons: <query strings, redirects, not in Search Console>.

Data: Search Console (Web) and GA4 (property <name>), <dates>, key events <list>, channel Organic Search, value per conversion <given by user / not given>. Skipped: <checks not run and why>.
```

A full example with calculations is in `references/worked-example.md`.

## Done when

- [ ] The key events counted are listed and agreed (or stated as assumed).
- [ ] URLs are normalised on both sides and unmatched URLs are counted, not dropped.
- [ ] Rates are judged only with at least 100 sessions and 5 key events, or pooled.
- [ ] The homepage and brand pages are handled apart.
- [ ] Each page in the four lists has one action and a hand-off skill where relevant.
- [ ] Values of a gain are ranges, with the value per conversion from the user or left out.
- [ ] The data line names the dates, key events, channel filter and property.

## Rules

- GA4 sessions and Search Console clicks never match exactly. Compare trends and ratios, not raw totals.
- Never invent a value per conversion. Ask, or leave value out.
- Pages already converting well and ranking in the top 3 are left alone.
