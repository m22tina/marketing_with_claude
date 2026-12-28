# Worked example: change impact

A made-up site: example.com sells project-management software. `seo-changes.md` has this line:

```
2026-10-14 | /templates/gantt-chart | Title: "Gantt Chart Template | Example" → "Free Gantt Chart Template (Excel, Sheets, PDF)" | Low CTR at position 4 | gantt chart template; free gantt chart template | /templates/(kanban-board|project-timeline|raci-chart|risk-register|project-charter) |
```

The user asks on 18 November 2026: "Did the title change work?"

## Step 1: windows and checks

- Before: 16 September to 13 October 2026 (28 days).
- After: 17 October to 13 November 2026 (28 days, starting 3 days after the change).
- Measured on 18 November, 5 days after the after window ended.
- Live check: the page's title is the new one; URL Inspection shows a crawl on 15 October. Searching "gantt chart template" shows the new title, so Google is using it.
- Control group: 5 template pages chosen when the change was logged, same template, each with 0.5 to 1 times the page's clicks (2,000 clicks together), unchanged, not ranking for gantt queries.
- Google updates in these dates (Google Search Status Dashboard): the September 2026 spam update (from 24 September, about 2 weeks) sits in the before window, and the November 2026 core update started on 10 November, the last 4 days of the after window. Both hit the control group too, since it is on the same template, and the weekly page-to-control ratio stayed steady through the spam update.

## Step 2: input

| Metric | Page before | Page after | Control before | Control after |
|---|---|---|---|---|
| Clicks | 620 | 870 | 2,000 | 2,206 |
| Impressions | 20,000 | 18,900 | 52,000 | 50,500 |
| Average position | 4.2 | 4.1 | 5.0 | 5.0 |
| Organic sessions (GA4) | 590 | 820 | | |
| Key events: sign_up (GA4) | 18 | 22 | | |

Weekly page ÷ control click ratio, 8 weeks before the change: 0.30, 0.33, 0.31, 0.33, 0.29, 0.32, 0.31, 0.32.

Target queries:

| Query | Clicks before | Clicks after | Position before | Position after |
|---|---|---|---|---|
| gantt chart template | 310 | 450 | 3.9 | 3.8 |
| free gantt chart template | 120 | 190 | 4.6 | 4.5 |
| gantt chart template excel | 40 | 85 | 6.0 | 5.4 |

## Step 3: calculations

- Page clicks: 870 ÷ 620 − 1 = +40.3%.
- Control clicks: 2,206 ÷ 2,000 − 1 = +10.3%.
- Net clicks: 1.403 ÷ 1.103 − 1 = +27.2%.
- Page impressions: 18,900 ÷ 20,000 − 1 = −5.5%. Control: 50,500 ÷ 52,000 − 1 = −2.9%. Net: 0.945 ÷ 0.971 − 1 = −2.7%.
- Page CTR: 620 ÷ 20,000 = 3.1% → 870 ÷ 18,900 = 4.6% (+48.5%). Control CTR: 3.85% → 4.37% (+13.6%). Net: 1.485 ÷ 1.136 − 1 = +30.7%.
- Noise band: week-to-week changes in the ratio were +10.0%, −6.1%, +6.5%, −12.1%, +10.3%, −3.1%, +3.2%. Largest swing 12.1%; all under 30%, so the control fits. Net +27.2% is well outside the band.
- Before-window clicks 620: above 300.
- GA4: sessions +39%; sign-ups 18 → 22 (+22%); sign-up rate 3.05% → 2.68%. Too few sign-ups (under 30) to judge the rate change.
- Mechanism: position almost unchanged (4.2 → 4.1), impressions slightly down, CTR up by half. A title effect.
- Verdict: net +27% ≥ +10%, passes the noise check, enough clicks, the updates hit the control too → WORKED. Confidence is "likely", not "measured", because Google updates fall inside both windows (rubric). Measuring again at 56 days, after the core update settles, would firm it up.

## Output as delivered

```markdown
# Change impact: new title on /templates/gantt-chart
Change date: 14 October 2026. Before: 16 September to 13 October 2026. After: 17 October to 13 November 2026.

**Verdict: WORKED (likely).** Net change in clicks: +27% against a control group of 5 similar template pages.

| Metric | Before | After | Change | Site/control change | Net |
|---|---|---|---|---|---|
| Clicks | 620 | 870 | +40.3% | +10.3% | +27.2% |
| Impressions | 20,000 | 18,900 | −5.5% | −2.9% | −2.7% |
| CTR | 3.1% | 4.6% | +48.5% | +13.6% | +30.7% |
| Average position | 4.2 | 4.1 | n/a | n/a | n/a |
| Organic sessions (GA4) | 590 | 820 | +39% | not measured | n/a |
| Key events: sign-ups (GA4) | 18 | 22 | +22% | not measured | n/a |

**What moved:** the title. The page held the same position and showed slightly less often, but half again as many searchers clicked. Google shows the new title.

**Target queries**
| Query | Clicks before | Clicks after | Position before | Position after |
|---|---|---|---|---|
| gantt chart template | 310 | 450 | 3.9 | 3.8 |
| free gantt chart template | 120 | 190 | 4.6 | 4.5 |
| gantt chart template excel | 40 | 85 | 6.0 | 5.4 |

**Noise check:** 620 clicks in the before window. Before the change, the page-to-control ratio moved at most 12% from one week to the next; the net effect is 27%. Two Google updates fall in the windows (September 2026 spam update in the before window, November 2026 core update in the last 4 days of the after window); both hit the control group too, which is why the confidence is "likely". Measure again at 56 days.

**Next:** keep the title. Repeat the pattern (free, formats in brackets) on 5 other template pages at positions 3 to 6 with low CTR, log them as one group with a new control, and measure on the same schedule. Sign-ups rose with sessions, but there are too few to judge the sign-up rate; check again at 56 days.

Logged in seo-changes.md:
2026-10-14 | /templates/gantt-chart | Title: "Gantt Chart Template | Example" → "Free Gantt Chart Template (Excel, Sheets, PDF)" | Low CTR at position 4 | gantt chart template; free gantt chart template | /templates/(kanban-board|project-timeline|raci-chart|risk-register|project-charter) | 2026-11-18: WORKED (likely), net clicks +27%, CTR 3.1% → 4.6% at the same position

Data: Search Console (Web), daily rows 19 August to 13 November 2026; control group of 5 template pages; GA4 organic sessions and sign_up key events. Skipped: brand split (the target queries contain no brand terms).
```
