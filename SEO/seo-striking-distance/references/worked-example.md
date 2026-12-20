# Worked example: seo-striking-distance

A made-up project-management SaaS at example.com. All names, numbers, competitor domains and results are invented.

`seo-context.md` says: brand terms "example", "example app"; money pages /pricing/, /signup/, /features/*, /solutions/*; market: United States, English. Data: Search Console API and GA4.

Today is 2026-12-08. Range: 2026-11-08 to 2026-12-05 (28 complete days), web, country USA.

## Input: query × page rows (excerpt)

| # | Query | Page | Clicks | Impressions | Position |
|---|---|---|---|---|---|
| 1 | gantt chart software | /features/gantt-charts/ | 80 | 4,200 | 6.4 |
| 2 | online gantt chart | /features/gantt-charts/ | 30 | 2,100 | 7.8 |
| 3 | gantt chart maker free | /features/gantt-charts/ | 4 | 900 | 12.3 |
| 4 | project timeline template | /templates/project-timeline/ | 52 | 3,600 | 8.6 |
| 5 | project management for agencies | /solutions/agencies/ | 11 | 1,500 | 11.2 |
| 6 | resource planning tool | /features/resource-planning/ | 14 | 1,100 | 9.4 |
| 7 | how to write a project brief | /blog/project-brief/ | 120 | 2,800 | 4.6 |
| 8 | project brief template | /blog/project-brief/ | 6 | 1,300 | 14.8 |
| 9 | kanban vs scrum | /blog/kanban-vs-scrum/ | 9 | 2,400 | 5.2 |
| 10 | free project management software | /pricing/ | 12 | 3,000 | 17.5 |
| 11 | example login | /login/ | 310 | 1,200 | 1.4 |
| 12 | project management software | / | 7 | 6,500 | 24.0 |
| 13 | what is a raci chart | /blog/raci-chart/ | 140 | 1,900 | 2.1 |
| 14 | capacity planning template | /templates/capacity-planning/ | 2 | 80 | 9.0 |
| 15 | task management app | /features/tasks/ | 15 | 1,400 | 9.8 |
| 16 | task management app | /blog/task-apps/ | 6 | 1,100 | 13.5 |

GA4, organic, same 28 days:

| Landing page | Sessions | Key events (trial_start) | Rate |
|---|---|---|---|
| /features/gantt-charts/ | 410 | 9 | 2.2% |
| /blog/project-brief/ | 260 | 1 | 0.4% |
| /templates/project-timeline/ | 300 | 3 | 1.0% |
| /solutions/agencies/ | 60 | 3 | 5.0% |
| /features/resource-planning/ | 70 | 2 | 2.9% |
| /blog/kanban-vs-scrum/ | 40 | 0 | 0.0% |

## Step 1: filter

- Row 11: brand ("example login"). Dropped.
- Row 12: position 24.0, outside 3.5 to 20.5. Dropped.
- Row 13: position 2.1, already top 3. Dropped (goes to "checked and left").
- Row 14: 80 impressions, under 100. Dropped.
- Rows 15 and 16: the same query on two pages, each with over 10% of its impressions. Sent to `seo-cannibalization`, not estimated here.

10 rows remain, on 7 pages.

## Step 2: estimate the gain

First, the site's own CTR by whole position, from every non-brand row in the full US export (not just this excerpt):

| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11–20 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Impressions | 2,600 | 3,900 | 4,800 | 6,100 | 7,400 | 9,800 | 5,200 | 6,300 | 4,900 | 800 | under 1,000 each |
| Site CTR | 12.7% | 6.9% | 5.2% | 3.6% | 2.9% | 2.1% | 1.8% | 1.4% | 1.2% | n/a | n/a |
| CTR used | 12.7% | 6.9% | 5.2% | 3.6% | 2.9% | 2.1% | 1.8% | 1.4% | 1.2% | 1.1% (curve) | curve |

Positions 1 to 9 have 1,000+ impressions, so the site's own CTR is used there. Position 10 and below use the conservative curve. Within 11–15 the curve falls 0.1 points per position (11: 0.9%, 15: 0.5%); within 16–20 it falls 0.025 points per position. Each value is no higher than the one above it.

**Row 1, "gantt chart software", position 6.4, 4,200 impressions, 80 clicks**
- CTR at 6.4 = 2.1% − 0.4 × (2.1% − 1.8%) = 1.98%. Expected clicks now = 4,200 × 1.98% = 83.2.
- Results-page factor = (80 + 4) ÷ (83.2 + 4) = 0.96. The page gets about what the position should give.
- Target = 6.4 − 2 = 4.4. CTR at 4.4 = 3.6% − 0.4 × (3.6% − 2.9%) = 3.32%.
- Clicks at target = 4,200 × 3.32% × 0.96 = 134.3.
- Extra clicks a month = (134.3 − 80) × 30 ÷ 28 = **58**.

**Row 9, "kanban vs scrum", position 5.2, 2,400 impressions, 9 clicks**
- CTR at 5.2 = 2.9% − 0.2 × (2.9% − 2.1%) = 2.74%. Expected clicks now = 65.8.
- Factor = (9 + 4) ÷ (65.8 + 4) = 0.19, raised to the 0.3 floor. The results page is taking most clicks.
- Target 3.2: CTR = 5.2% − 0.2 × (5.2% − 3.6%) = 4.88%. Clicks at target = 2,400 × 4.88% × 0.3 = 35.1.
- Extra clicks a month = (35.1 − 9) × 30 ÷ 28 = **28**. Low confidence: flagged.

All rows:

| Query | Position → target | Factor | Extra clicks/mo |
|---|---|---|---|
| gantt chart software | 6.4 → 4.4 | 0.96 | 58 |
| online gantt chart | 7.8 → 5.8 | 0.97 | 17 |
| gantt chart maker free | 12.3 → 10.3 | 0.73 | 3 |
| project timeline template | 8.6 → 6.6 | 1.00 | 18 |
| project management for agencies | 11.2 → 9.2 | 0.87 | 5 |
| resource planning tool | 9.4 → 7.4 | 1.00 | 4 |
| how to write a project brief | 4.6 → 2.6 | 1.00 | 48 |
| project brief template | 14.8 → 12.8 | 0.93 | 3 |
| kanban vs scrum | 5.2 → 3.2 | 0.30 | 28 |
| free project management software | 17.5 → 15.5 | 0.90 | 2 |

## Step 3 and 4: group by page and weight by value

| Page | Extra clicks/mo | Key-event rate | Extra key events/mo |
|---|---|---|---|
| /features/gantt-charts/ | 79 | 2.2% | 1.7 |
| /blog/project-brief/ | 51 | 0.4% | 0.2 |
| /blog/kanban-vs-scrum/ | 28 | 0.0% | 0 |
| /templates/project-timeline/ | 18 | 1.0% | 0.2 |
| /solutions/agencies/ | 5 | 5.0% | 0.2 |
| /features/resource-planning/ | 4 | 2.9% | 0.1 |
| /pricing/ | 2 | (not needed) | |

Total: 186 extra clicks a month (sums use unrounded rows). Range: 93 to 186.

## Steps 5 to 7: page checks, results, fixes

- /features/gantt-charts/: its biggest query by clicks is "gantt chart software" itself, so a title change is safe. Title today: "Gantt charts | Example". The top 3 results (competitor-a.example/gantt-chart-software, competitor-b.example/features/gantt, competitor-c.example/gantt) all say "Gantt chart software" in the title and show dependencies and a critical path. Fix: title.
- /blog/project-brief/: the top 3 all include a filled-in example brief and a template; this page has neither. Fix: a section.
- /blog/kanban-vs-scrum/: an AI Overview and a "People also ask" box sit above all results; the top 2 results open with a comparison table. Fix: a table near the top, and run `seo-ctr-leak` on it.
- /pricing/ for "free project management software": the top 10 are all "best free tools" lists. Intent mismatch. Left.

## The finished output

## Striking distance: example.com

**10 queries on 7 pages qualify. Estimated 93–186 extra clicks a month** (half to the full estimate), about 2 extra trial starts a month at today's conversion rates.

| # | Page | Top query | Position | Impressions (28d) | Est. extra clicks/mo | Est. extra key events/mo | The fix |
|---|---|---|---|---|---|---|---|
| 1 | /features/gantt-charts/ | gantt chart software | 6.4 | 4,200 | 79 | 1.7 | Rewrite the title to lead with "Gantt chart software" (today: "Gantt charts \| Example") |
| 2 | /blog/project-brief/ | how to write a project brief | 4.6 | 2,800 | 51 | 0.2 | Add a "Project brief example" section with a filled-in brief and a copyable template |
| 3 | /blog/kanban-vs-scrum/ | kanban vs scrum | 5.2 | 2,400 | 28 (low confidence) | 0 | Put a side-by-side comparison table in the first screen |
| 4 | /templates/project-timeline/ | project timeline template | 8.6 | 3,600 | 18 | 0.2 | Add links from 4 timeline blog posts, with "project timeline template" as link text (only 2 internal links today) |
| 5 | /solutions/agencies/ | project management for agencies | 11.2 | 1,500 | 5 | 0.2 | Add a section on client approvals and billable time, which all top 3 cover |
| 6 | /features/resource-planning/ | resource planning tool | 9.4 | 1,100 | 4 | 0.1 | Refresh: 220 words against 1,200+ on the top 3; add a capacity view example and dated screenshots |

### Top 3 in detail

**1. /features/gantt-charts/** for "gantt chart software" (position 6.4).
The top results (competitor-a.example/gantt-chart-software, competitor-b.example/features/gantt, competitor-c.example/gantt) put "Gantt chart software" at the start of the title and show task dependencies in the first screen. This page's title says "Gantt charts" only and its dependency section is below the fold.
The fix: title "Gantt Chart Software: Plan Timelines and Dependencies | Example". It keeps "online gantt chart" covered too.

**2. /blog/project-brief/** for "how to write a project brief" (position 4.6).
All three top results show a complete example brief and offer a template. This page explains the parts of a brief but never shows one.
The fix: a "Project brief example" section after the introduction: one filled-in brief, then a copyable template. It also serves "project brief template" (position 14.8).

**3. /blog/kanban-vs-scrum/** for "kanban vs scrum" (position 5.2).
An AI Overview and "People also ask" sit above every result. The page gets 9 clicks from 2,400 impressions, about a fifth of what position 5 usually earns. The top two results open with a comparison table.
The fix: a comparison table (roles, cadence, board, changes mid-cycle, best for) right after the first paragraph. The estimate is low confidence because the results page takes most clicks; run `seo-ctr-leak` on this page.

### Checked and left

| Page | Query | Why left |
|---|---|---|
| /blog/raci-chart/ | what is a raci chart | Already top 3 (position 2.1) |
| /pricing/ | free project management software | Wrong intent: the top 10 are lists of free tools |
| /features/tasks/ and /blog/task-apps/ | task management app | Two of your pages split it: run `seo-cannibalization` first |
| / | project management software | Position 24.0, outside the range |
| /templates/capacity-planning/ | capacity planning template | 80 impressions, under the 100 minimum |

**Data:** Search Console API, web, United States, 2026-11-08 to 2026-12-05 (28 days), brand excluded (2 terms, 1 query removed). Estimates use the site's own CTR at positions 1 to 9 and the conservative curve below that. Key-event rates from GA4 organic sessions, same dates.

**Next:** make the fixes, then run `seo-change-impact` on these 6 pages in 28 days.
