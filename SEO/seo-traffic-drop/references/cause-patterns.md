# Cause patterns for seo-traffic-drop

Each cause leaves a typical shape in the data. Use this table to form a first guess from the shape, then confirm or rule it out with the evidence listed. A guess from the shape alone is never the conclusion.

## Quick lookup by shape

| What you see | Check first |
|---|---|
| Cliff on one day, all pages | Manual action, robots.txt, site-wide noindex, server errors, tracking (if GA4 only) |
| Cliff on one day, one folder or template | A release, CMS change, template noindex or canonical, redirects for that section |
| Slide over 1 to 2 weeks, many pages, during a core update | Google update |
| Step down on the migration date | Redirects, lost pages, changed URLs, internal links |
| Gradual decline over months, page by page | Not a drop: run `seo-content-decay` |
| Same dip at the same time last year | Seasonality |
| Impressions down, position better, clicks flat | Reporting change (as in mid-September 2025) |
| Impressions flat, clicks down | Results-page features (AI Overviews, ads) or titles |
| One device only | Mobile rendering, interstitials, mobile template |
| One country only | hreflang, country redirects, local holidays, local competitors |
| Brand only | Brand demand, news, rename, campaign ended |
| GA4 down, Search Console flat | Tracking |
| Google down, Bing flat on the same days | Something Google-only: an update or a manual action |

## Each cause in detail

### Manual action or security issue
- **Shape:** sudden, often site-wide or a section; sometimes spam pages appear in the query or page lists.
- **Confirm:** Search Console, Security & manual actions shows an entry. For hacks: unknown pages in the Pages report, spammy queries in other languages, or a `site:` search showing pages you didn't publish.
- **Rule out:** both reports say no issues detected.
- **First fix:** follow the report's instructions, clean up, then request a review.

### Seasonality
- **Shape:** the same dip in the same weeks last year; impressions fall with clicks; positions steady.
- **Confirm:** last year's same weeks fell by a similar share; top queries' impressions fell (demand), not positions.
- **Rule out:** last year's same weeks held, or positions fell.
- **First fix:** none. Note the season in `seo-context.md`.

### Tracking
- **Shape:** GA4 organic sessions fall on one day; Search Console clicks don't.
- **Confirm:** Search Console flat; other GA4 channels fell on the same day too, or a site release, consent banner or tag manager change happened then.
- **Rule out:** Search Console fell by a similar share.
- **First fix:** restore the tag or consent setup; annotate the gap.

### Google update
- **Shape:** a slide that starts inside a confirmed update's rollout dates, across many pages of the same kind, with positions falling.
- **Confirm (needs more than timing):** losses cluster in one kind of page or query (thin pages, a topic, product reviews); the top results for lost queries changed in kind (forums, big brands, different formats); no site change explains it; pages not touched by any site change fell too.
- **Rule out:** the break came before the rollout started; the loss sits in pages a site change touched; untouched pages held.
- **First fix:** compare lost pages with what now ranks; improve the pages for the people searching. Recovery often waits for a later update. Wait at least a full week after the rollout completes before judging.

### Indexing or technical change
- **Shape:** a cliff or fast step in one section; indexed pages fall; lost queries vanish entirely rather than slipping.
- **Confirm:** Indexing, Pages shows a jump in a reason (noindex, redirect, canonical, blocked by robots.txt, not found, server error) at the break; URL Inspection on a lost page shows it not indexed; the live page has a `noindex`, a wrong canonical, a redirect, a 4xx or 5xx status, or empty content without JavaScript.
- **Rule out:** lost pages are indexed and render fully, with correct canonicals and 200 status.
- **First fix:** undo the change; resubmit the sitemap; request indexing for the top pages.

### Migration
- **Shape:** a step on the switch date; old URLs' clicks fall and new URLs' clicks don't fully replace them.
- **Confirm:** the top 50 old URLs by clicks: each 301s in one hop to the matching new page, which returns 200 and is indexable. Gaps, chains, 302s, redirects to the homepage and soft 404s are the usual losses.
- **Rule out:** every top old URL maps correctly and the new URLs' clicks match the old ones.
- **First fix:** fix the redirect map for the top URLs first; restore internal links to the new URLs.

### Lost rankings on a few big pages
- **Shape:** most of the loss is in 5 to 10 pages; their positions fell; the rest of the site held.
- **Confirm:** page split shows the concentration; today's results for their top queries show who moved above; the pages are still indexed.
- **Rule out:** losses are spread across hundreds of pages in proportion.
- **First fix:** for each page, what the new top results do better (see `seo-content-decay` and `seo-striking-distance`); check for `seo-cannibalization`.

### Less demand
- **Shape:** impressions fall as much as clicks; positions steady; the fall is spread across many queries.
- **Confirm:** top queries' impressions fell while your positions for them held; brand and non-brand both down for a market-wide reason; the topic is fading.
- **Rule out:** positions fell, or impressions held.
- **First fix:** none on the pages. Look for demand that is growing (`seo-rising-and-lost-queries`).

### Results-page features
- **Shape:** impressions and positions steady, clicks down, often on question and comparison queries.
- **Confirm:** the Generative AI performance report shows the lost pages' AI-feature impressions rising while their clicks fall; today's results show AI Overviews, ads or other features above the page.
- **Rule out:** CTR at the same position held.
- **First fix:** see `seo-ctr-leak`.

### Competitors
- **Shape:** positions fall on specific queries; a new or improved competitor page appears above.
- **Confirm:** today's results for the top lost queries show the same competitor gaining across several queries.
- **Rule out:** your pages dropped out (indexing) rather than slipped.
- **First fix:** compare their page with yours for the lost queries: what it answers that yours doesn't, how fresh it is, its format. Improve your page with `seo-striking-distance` or `seo-content-decay`.

## Wording the conclusion

| Evidence | Wording |
|---|---|
| Report entry, live page check or indexing data confirms it | "The cause is..." |
| Shape and two or more confirming checks, others ruled out | "Likely cause:..." |
| Timing only | "Matches the timing of... Not confirmed: <what would confirm it>" |
| Nothing fits | "Unclear. These checks were ruled out: ... This would settle it: ..." |
