# Worked example: seo-traffic-drop

A made-up project-management SaaS at example.com. All names, numbers, competitor domains and results below are invented for this example. The Google update is the real November 2026 core update (10 to 24 November 2026, Google Search Status Dashboard).

`seo-context.md`: brand terms "example", "example app"; money pages /pricing/, /signup/, /features/*, /templates/*; seasonality: a small dip in November and December; Notes: "2026-10-30: released the new templates gallery (moved templates to a new CMS collection)".

The user: "Organic traffic is down about a third this month. Was it the Google update?"

Today is 2026-12-08. Current: 2026-11-08 to 2026-12-05. Previous: 2026-10-11 to 2026-11-07. Last year: 2025-11-09 to 2025-12-06.

## Step 1: is it real?

| Segment | Current | Previous | Change | Last year | Change vs last year |
|---|---|---|---|---|---|
| Non-brand clicks | 14,200 | 19,800 | −28% | 17,100 | −17% |
| Brand clicks | 6,100 | 6,000 | +2% | 5,200 | +17% |
| Non-brand impressions | 1.21M | 1.52M | −20% | 1.38M | −12% |

Last year the same weeks fell 6% against the weeks before. This year non-brand fell 28%. Seasonal dip, but much bigger: real. The periods are after mid-September 2025, so the impressions reporting change doesn't affect them. Brand held: not a demand or reputation problem.

## Step 2: clicks or demand?

Impressions fell 20% and clicks 28%, with CTR roughly steady on the pages that still show. Visibility fell, not just the click rate.

## Step 3: where?

| Section | Previous | Current | Lost | Share of the drop |
|---|---|---|---|---|
| /templates/ (180 pages) | 6,100 | 1,500 | 4,600 | 82% |
| /blog/ | 9,400 | 8,800 | 600 | 11% |
| /features/ | 2,600 | 2,400 | 200 | 4% |
| Everything else | 1,700 | 1,500 | 200 | 4% |

Outside /templates/ the site fell 7%, close to last year's 6% seasonal dip. Device and country splits fell in proportion: no device or market problem.

## Step 4: when, and the checks

Daily non-brand clicks ran at about 700 a day through 2026-11-02, then fell over four days to about 500 and stayed there. First break: **2026-11-03**.

| Date | Event | Source |
|---|---|---|
| 2026-10-30 | New templates gallery released | seo-context.md Notes |
| 2026-11-02 to 2026-11-09 | 180 /templates/ URLs moved from "Submitted and indexed" to "Excluded by 'noindex' tag" | Indexing report |
| 2026-11-03 | Clicks break | Search Console |
| 2026-11-10 to 2026-11-24 | November 2026 core update | Google Search Status Dashboard |

Live check of /templates/gantt-chart-excel/: status 200, `<meta name="robots" content="noindex">` in the HTML, self canonical. The same tag is on every page in the new templates collection; the old pages didn't have it.

## The finished output

## Traffic drop: example.com

**Non-brand clicks fell 28% (19,800 → 14,200, last 28 days vs the 28 before); brand clicks held. Likely cause: the templates gallery released on 2026-10-30 ships a noindex tag, and Google has been dropping those pages since 2026-11-02.**

| Check | What I found | Verdict |
|---|---|---|
| Real drop or seasonal | Last year these weeks fell 6%; this year 28%. Outside /templates/ the site fell 7% | Real; a small part is seasonal |
| Reporting change or data lag | Periods are after September 2025; last 3 days left out | Ruled out |
| Clicks vs demand | Impressions −20%, clicks −28%; brand flat | Visibility loss, not demand |
| Manual actions and security | "No issues detected" in both reports | Ruled out |
| Google updates | November 2026 core update, 2026-11-10 to 2026-11-24. The break came 7 days before the rollout started, and pages outside /templates/ held | Ruled out as the main cause; recheck /blog/ after the fixes |
| Site changes | Templates gallery released 2026-10-30, 4 days before the break | Cause |
| Indexing and technical | 180 /templates/ URLs moved to "Excluded by 'noindex' tag" from 2026-11-02; live pages carry `noindex` | Cause (confirmed) |
| Tracking | GA4 organic sessions −26%; other channels flat | Ruled out |
| Results-page features (AI report) | AI-feature share of /templates/ impressions flat (4% → 5%) | Ruled out |
| Competitors | For "gantt chart template excel" the page is gone from the top 50; competitor-a.example now ranks first | Consistent with deindexing, not a competitor gain |
| New and lost queries | 1,240 searches lost; 70% contain "template" | Consistent with the cause |

### Pages behind the drop

| Page | Clicks before | Clicks now | Change | Share of the drop | Likely reason |
|---|---|---|---|---|---|
| /templates/gantt-chart-excel/ | 1,480 | 310 | −79% | 21% | Noindexed since the release |
| /templates/project-timeline/ | 1,020 | 190 | −81% | 15% | Noindexed since the release |
| /templates/project-status-report/ | 860 | 140 | −84% | 13% | Noindexed since the release |
| /templates/raci-matrix/ | 640 | 120 | −81% | 9% | Noindexed since the release |
| Other /templates/ pages (176) | 2,100 | 740 | −65% | 24% | Noindexed; some not yet recrawled, so expect further losses until fixed |
| /blog/ (all) | 9,400 | 8,800 | −6% | 11% | Seasonal dip, in line with last year |

### Fixes, in order

1. Remove the `noindex` from the templates collection's page settings and confirm it's gone in the live HTML on 3 template pages.
2. Resubmit the sitemap that lists /templates/ URLs, and request indexing with URL Inspection for the 10 template pages with the most clicks before the drop.
3. Watch Indexing, Pages: the "Excluded by 'noindex' tag" count for /templates/ should fall over the next 1 to 3 weeks.
4. Add a release check: before publishing a new CMS collection, fetch one page and check the robots meta tag and canonical.
5. Four weeks after the template pages are back in the index, compare /blog/ against last year to see whether the core update had a separate effect.

### What would settle it

Already settled by the indexing report and the live HTML. Recovery of the template pages' clicks after reindexing will confirm it.

**Data:** Search Console, web, 2026-11-08 to 2026-12-05 vs 2026-10-11 to 2026-11-07 and vs 2025-11-09 to 2025-12-06; brand split (2 terms); GA4 organic sessions, same periods; indexing report and URL Inspection; results checked on 2026-12-08.
