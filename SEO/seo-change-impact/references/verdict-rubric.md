# Control groups and verdict rubric

## Picking a control group

A control group is a set of pages left alone during the windows that would have moved like the changed pages if nothing had been done. It beats the whole site as a baseline when the site has several page types that move differently (blog vs product pages, for example).

Pick 5 to 20 pages that:

- use the **same template** as the changed page (template pages with template pages, blog posts with blog posts);
- have **similar traffic**: within about half to double the changed page's clicks in the before window;
- serve the **same market and language**;
- were **not changed** in the windows (check `seo-changes.md` and the site's release notes);
- **don't compete** with the changed page for its target queries (otherwise a gain on one is a loss on the other);
- have **no unusual event** in the windows (a feature in a newsletter, a viral post, a redirect).

Choose them before you look at the after window, and write them in the change log line. Choosing controls after seeing results makes any change look good or bad.

If fewer than 5 pages qualify, use the rest of the site (minus the changed pages) and say so.

## Pre-period fit

Before trusting a control, check it tracked the changed page before the change:

1. Weekly clicks for the changed page and the control for the 8 weeks before the change.
2. Ratio for each week = page ÷ control.
3. If the ratio swings by more than about 30% week to week, the control is a poor match; try another set or use the site.
4. The largest week-to-week change in the ratio is the noise band. A net effect smaller than that band is NO CLEAR EFFECT.

## Net effect

Net = (1 + page change) ÷ (1 + baseline change) − 1

| Page change | Baseline change | Net |
|---|---|---|
| +30% | +10% | +18% |
| +10% | +10% | 0% |
| −5% | −20% | +19% (the change protected the page in a falling market) |
| +15% | +25% | −8% (the page grew less than the baseline) |

## Verdict rubric

| Verdict | Conditions |
|---|---|
| WORKED | Net ≥ +10%, before-window clicks ≥ about 300 (or, if fewer, net ≥ +50% and at least 50 net extra clicks), net larger than the pre-period noise band, no Google update unique to one side |
| HURT | Net ≤ −10%, same conditions |
| NO CLEAR EFFECT | Net between −10% and +10%, or smaller than the noise band, or too few clicks |

When to move the ±10% line:

- **Large pages or groups** (thousands of clicks a window, stable ratio): ±5% can be real. Say why you used it.
- **Small or noisy pages**: keep ±10% and require the noise band check; expect more NO CLEAR EFFECT.
- **Expensive decisions** (rolling out to hundreds of pages, a migration): measure again at 56 days and act on the second reading.

## Confidence words

| Word | Use when |
|---|---|
| Measured | Control group with good pre-period fit, enough clicks, no update in the windows |
| Likely | Site baseline only, or a Google update in a window that hit the control too |
| Can't tell | Too few clicks, overlapping changes, or missing data in a window |

Put the word next to the verdict: "WORKED (measured)", "HURT (likely)".

## What to do next

| Verdict | Next |
|---|---|
| WORKED | Keep. Repeat on similar pages, starting with 5 to 10, and measure them as a group |
| NO CLEAR EFFECT | Keep if the change was right for users; wait 28 more days if the page has few clicks; don't roll out widely on this evidence |
| HURT | Roll back if the loss is in target queries or conversions; measure the roll-back too. If the cause is a break (error, noindex, lost redirect), fix it at once instead of waiting for a verdict |

## Log line, filled in

```
2026-10-14 | /templates/gantt-chart | Title: "Gantt Chart Template | Example" → "Free Gantt Chart Template (Excel, Sheets, PDF)" | Low CTR at position 4 | gantt chart template; free gantt chart template | /templates/(kanban-board|project-timeline|raci-chart|risk-register|project-charter) | 2026-11-18: WORKED (likely), net clicks +27%, CTR 3.1% → 4.6% at the same position
```
