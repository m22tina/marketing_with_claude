---
name: seo-change-impact
description: Checks whether an SEO change worked (a new title, a content refresh, a merge, internal links, a template change, a migration) by comparing 28 days before and after against how the rest of the site or a control group moved, and keeps a dated change log so every future change can be judged. Gives a verdict (WORKED, NO CLEAR EFFECT, HURT) with the net change in clicks, says which lever moved (position, CTR or reach), and what to do next. Use when the user says "did my change work", "measure SEO change", "before and after", "SEO test results", "was the refresh worth it", "did the title change help", "log this change", "track this change". Not for an unplanned drop or a Google update's effect on the whole site (use seo-traffic-drop).
---

# Change impact

Most SEO changes are never measured, so nobody learns what works. This skill measures one change honestly and keeps a log.

Read `seo-context.md` first.

## Why this matters

Every page on a site moves with forces the change didn't cause: seasons, Google updates, a news story, a competitor's launch, brand campaigns. A page that gained 30% after a refresh tells you nothing if the whole site gained 25% in the same weeks. Comparing the changed pages with a baseline that faced the same forces removes most of that noise. What is left is the part the change can claim.

A change log makes it possible at all. Without the date, the URLs and the target queries, nobody can measure a change three months later, and teams repeat what failed and drop what worked.

## The change log

Keep `seo-changes.md` next to `seo-context.md`. One line per change:

```
YYYY-MM-DD | URL or pattern | What changed | Why | Target queries | Control group | Result (filled in later)
```

When the user makes or plans a change, add a line. When asked "did it work", read the log. Also suggest a Search Console annotation on that date (Performance report: right-click the chart; up to 200 per property, 120 characters each, kept for 500 days) so the change shows on everyone's charts.

## Get the data

Daily clicks, impressions and position for the changed page(s) and for the baseline (the whole site minus the changed pages, or a control group of similar unchanged pages), from 28 days before the change to 28 days after. Wait until at least 34 days after the change (about 3 days for recrawl, 28 days measured, 3 days for Search Console's lag), and longer if Google recrawled the page late.

- **Search Console API or MCP / export**: Performance filtered by page (exact URL), daily rows for both windows; then the same without the page filter, or for the control pages.
- **GA4** (optional): organic sessions and key events for the same pages and windows.
- **No data**: can't measure. Help the user log the change now so it can be measured later.

Request bodies and export steps: `references/data-recipes.md`.

## Method

1. **Windows**: before = the 28 days ending the day before the change; after = 28 days starting 3 days after, or from the first crawl after the change if that came later (check URL Inspection's last crawl date; recrawl time varies by page). Both are 4 full weeks, so weekdays match. For pages under about 300 clicks in 28 days, use 56-day windows.
2. **Check the change is live and seen**: the page shows the change now, and URL Inspection's last crawl date is after the change. For a title change, search the main query: is the new title what Google shows? If Google rewrote it, the title test didn't run.
3. **Page change**: clicks, impressions, CTR, average position, before vs after, for the page and its target queries.
4. **Baseline**: the same change for the rest of the site (minus the changed pages) or for a control group of 5 to 20 similar pages left alone. Seasonality and Google updates hit both. How to pick a control group: `references/verdict-rubric.md`.
5. **Net effect** = (1 + page change) ÷ (1 + baseline change) − 1. For small changes this is close to page change minus baseline change. Example: page +30%, site +10% → net (1.30 ÷ 1.10) − 1 = +18%, roughly +20%.
6. **Noise check**:
   - Under about 300 clicks in the before window, the result is noisy; say "too small to call" unless the change is very large: net beyond ±50% and a net gain or loss of at least 50 clicks in the after window. Going from 20 to 30 clicks is +50% and still noise.
   - Look at the weekly page ÷ baseline ratio for the 8 weeks before the change. If the net effect is smaller than the biggest week-to-week swing in that ratio, call it NO CLEAR EFFECT.
   - Check for a Google update inside either window (core updates roll out over about 2 weeks) and say if one hit.
7. **Mechanism**: say which moved.
   - Position up → ranking effect.
   - Same position, CTR up → title or snippet effect.
   - Impressions up at a similar position → the page now ranks for more queries.
   - Average position worse but clicks up → usually new queries at lower positions joined the mix; check target queries alone.
8. **Verdict**:
   - **WORKED**: net ≥ +10% and passes the noise check (and, under 300 before-window clicks, at least 50 net extra clicks).
   - **HURT**: net ≤ −10% and passes the noise check (and, under 300 before-window clicks, at least 50 net clicks lost).
   - **NO CLEAR EFFECT**: anything else, including "too small to call".
   These thresholds are defaults; the rubric explains when to change them.

## Decision rules for ambiguous cases

- **Something broke, don't wait for the window.** If the changed page now returns an error, redirects, is noindexed, lost its canonical, or its target queries vanished in the first days, it's a breakage, not a result. Fix it now; the 28-day rule is for measuring, never for leaving a break in place. For migrations and template changes, check indexing, redirects and the top pages' clicks 7 to 10 days after launch.
- **Shipped on fewer pages than planned.** For a group change, count how many pages actually carry the change today. Measure only those, and say how many were left out.

- **Clicks up, conversions down** (with GA4): report both. A title that wins curious clicks from the wrong audience isn't a win for the business.
- **Target queries up, page total flat**: the change worked for what it aimed at; other queries fell. Say both and check for seo-cannibalization.
- **Two changes on the same page in one window**: you can't separate them. Report the combined effect and log both lines with the same result.
- **Changes on many pages at once** (a template change): measure the group as one, against a control of pages on a template that didn't change.
- **A Google update inside a window**: extend the after window by 28 days, or compare against a control on the same template, which the update hit too.
- **Mixed signals** (clicks up, position down): trust clicks and impressions over average position, which shifts with the query mix.

## Edge cases

- **Small sites or pages**: pool several similar changed pages into one group, use 56-day windows, and expect "too small to call" more often. Say so rather than stretching the numbers.
- **New pages**: no before window. Judge against a target (impressions and position after 8 weeks), not as a before/after.
- **Seasonal businesses**: a control group on the same site handles the season. If only the site total is available, use last year's same weeks as a second check: page this year vs page last year, against site this year vs site last year.
- **Site-wide changes** (migration, redesign, new domain): there is no unchanged control on the site. Compare with the same weeks last year and with the change in Bing traffic if available; call the verdict "likely" rather than measured.
- **Several countries**: measure in the market the change targeted; a change in English copy shouldn't be judged on German traffic.
- **Ecommerce**: price, stock and promotions move clicks. Note them for the windows.
- **SaaS**: launches and campaigns lift brand searches; measure non-brand target queries.
- **Local businesses**: Business Profile changes move local results; check none happened in the windows.
- **Missing data**: if Search Console data has gaps in either window, say which days and drop the same days from the baseline.
- **Anonymised queries**: query-level numbers miss hidden queries; measure the page total as the main number and target queries as the explanation.

## Common mistakes

- Reporting a before/after with no baseline.
- Measuring too early: in the first days after a change, Google may not have recrawled the page.
- Including Search Console's last 2 to 3 days.
- Windows of different lengths or different weekdays.
- Reading average position as proof when the query mix changed.
- Calling a 4% net change a win on a page with 80 clicks, or a +50% change on a page with 20.
- Picking a control group that was also changed, or that competes with the changed page for the same queries.
- Forgetting to log the change, so the date is guessed later.
- Testing a title when Google shows a different one.
- Judging a migration by the new URLs only, without the old URLs' traffic.

## Output

```markdown
# Change impact: <what changed> on <URL or pattern>
Change date: <date>. Before: <date> to <date>. After: <date> to <date>.

**Verdict: <WORKED / NO CLEAR EFFECT / HURT>.** Net change in clicks: <+x%> against <the site / a control group of n pages>.

| Metric | Before | After | Change | Site/control change | Net |
|---|---|---|---|---|---|
| Clicks | | | | | |
| Impressions | | | | | |
| CTR | | | | | |
| Average position | | | n/a | n/a | n/a |
| Organic sessions (GA4) | | | | | |
| Key events (GA4) | | | | | |

**What moved:** <ranking / title or snippet / reach>, because <evidence>.

**Target queries**
| Query | Clicks before | Clicks after | Position before | Position after |
|---|---|---|---|---|

**Noise check:** <before-window clicks; biggest weekly swing; Google updates in the windows>.

**Next:** <keep and repeat on similar pages / wait 28 more days / roll back>, because <reason>.

Logged in seo-changes.md: <the updated line>.

Data: <source>, <windows>, <control group or site baseline>. Skipped: <checks not run and why>.
```

A full example with calculations is in `references/worked-example.md`.

## Done when

- [ ] The change is in `seo-changes.md` with date, URLs, what changed, why and target queries.
- [ ] The change was confirmed live and recrawled before the after window.
- [ ] Before and after windows are equal, weekday-matched and avoid the last 3 days.
- [ ] A baseline (site or control group) is in the table, and the net effect uses it.
- [ ] The noise check and Google update check are stated.
- [ ] The verdict is one of the three words, with the net number and the lever that moved.
- [ ] The next step and the result line in the log are written.

## Rules

- Never report a before/after without a baseline.
- One snapshot is not a trend. Measure again at 56 days for big decisions.
- Never claim causation the data can't show; "likely" is fine when the baseline is weak.
