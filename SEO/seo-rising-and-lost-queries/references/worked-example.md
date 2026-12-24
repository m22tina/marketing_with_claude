# Worked example: rising and lost queries

A made-up site: example.com sells project-management software to small teams. From `seo-context.md`: brand terms `example`, `exampel`, `example app`; market United Kingdom, English; money pages `/pricing`, `/signup`, `/solutions/*`.

Run on 2026-12-08. Windows: now = 2026-11-08 to 2026-12-05; before = 2026-10-11 to 2026-11-07; last year = 2025-11-09 to 2025-12-06. Search type Web, country United Kingdom.

## Input (query rows, impressions)

| # | Query | Before | Now | Last year | Position now | Page now (before, if different) |
|---|---|---|---|---|---|---|
| 1 | gantt chart template excel | 0 | 340 | 0 | 14.2 | /templates/gantt-chart |
| 2 | gantt chart template google sheets | 0 | 120 | 0 | 18.9 | /templates/gantt-chart |
| 3 | free gantt chart template | 40 | 410 | 35 | 11.6 | /templates/gantt-chart |
| 4 | project management software for construction | 25 | 260 | 20 | 24.5 | /blog/construction-project-tips |
| 5 | construction project scheduling software | 0 | 90 | 0 | 31.0 | /blog/construction-project-tips |
| 6 | how to run a sprint retrospective with a remote team | 0 | 45 | 0 | 8.3 | /blog/sprint-retrospective |
| 7 | what is a resource histogram in project management | 0 | 38 | 0 | 6.1 | /glossary/resource-histogram |
| 8 | year end project review template | 30 | 280 | 260 | 9.8 | /templates/project-review |
| 9 | best project management software 2026 | 0 | 520 | 0 | 22.0 | /blog/best-pm-software |
| 10 | best project management software 2025 | 480 | 15 | 410 | 48.0 | /blog/best-pm-software |
| 11 | kanban board for marketing teams | 150 | 160 | 140 | 9.1 | /blog/kanban-marketing (was /use-cases/marketing) |
| 12 | example time tracking integration | 0 | 210 | 0 | 1.2 | /integrations/time-tracking |
| 13 | resource leveling tool | 120 | 0 | 95 | n/a | /features/resource-leveling |
| 14 | resource leveling software | 90 | 0 | 70 | n/a | /features/resource-leveling |
| 15 | automatic resource leveling | 60 | 0 | 40 | n/a | /features/resource-leveling |
| 16 | project charter template word | 55 | 0 | 50 | n/a | /templates/project-charter |
| 17 | gant chart maker | 0 | 32 | 0 | 57.0 | /templates/gantt-chart |

Site total clicks in "now": 4,100. Sum of query-row clicks: 2,870. Hidden (anonymised) share: (4,100 − 2,870) ÷ 4,100 = 30%.

## Step 1: prepare

- Row 12 matches the brand pattern (`example`). Removed.
- Rows 9 and 10 normalise to "best project management software {year}": before 0 + 480 = 480, now 520 + 15 = 535. Change +11%. Neither new nor lost. Removed from both lists.
- Row 11 is at query level 150 → 160 (+7%). It only changed page. Not lost: flagged as a URL swap. The site's `seo-changes.md` has no entry for it, so it goes to `seo-cannibalization`.

## Step 2: classify

| # | Class | Calculation |
|---|---|---|
| 1 | New | 0 → 340, ≥ 30 |
| 2 | New | 0 → 120 |
| 3 | Breakout | 410 ÷ 40 = 10.3×, now ≥ 100 |
| 4 | Breakout | 260 ÷ 25 = 10.4× |
| 5 | New | 0 → 90 |
| 6 | New, long question | 0 → 45; 10 words, starts with "how" |
| 7 | New, long question | 0 → 38; 8 words, starts with "what" |
| 8 | Breakout on the previous period (280 ÷ 30 = 9.3×) | Last year 260: 280 ÷ 260 = 1.08, under 1.5 → **seasonal** |
| 13, 14, 15 | Lost | 120, 90, 60 → 0, all ≥ 50 |
| 16 | Lost | 55 → 0 |
| 17 | New, weak | 32 impressions at position 57: a lone tool-intent query at 50+ is Google testing → watch |

Counts: new 5 (rows 1, 2, 5, 6, 7; row 17 on the watch list), breakout 2, long questions 2, lost 4 queries on 2 pages.

## Step 3: cluster and decide

**Gantt chart templates** (rows 1, 2, 3): now 340 + 120 + 410 = 870; before 40; last year 35. Change (870 − 40) ÷ 40 = +2,075%. Weighted position (340 × 14.2 + 120 × 18.9 + 410 × 11.6) ÷ 870 = 13.6. Row 17 asks for a maker tool, not a template, so it stays out of the cluster. One good page ranks at 11 to 19 → `seo-striking-distance`. Two of the queries ask for a file format the page doesn't offer → add Excel and Google Sheets downloads as sections.

**Construction project management software** (rows 4, 5): now 350; before 25; last year 20. Change +1,300%. Weighted position (260 × 24.5 + 90 × 31.0) ÷ 350 = 26.2. The ranking page is a tips post; the searches are buying searches → new page. Fits: the product has scheduling and site-team features (from `seo-context.md`).

**Long questions** (rows 6, 7): row 7's glossary page answers it at position 6.1, no action. Row 6's post covers retrospectives but not remote teams → new section.

## Step 4: lost queries by page

- **/features/resource-leveling**: 3 queries, 270 impressions before, all gone. A whole page's queries vanishing: checked the page. Status 200, but the page carries `<meta name="robots" content="noindex">` since a template update. Technical cause.
- **/templates/project-charter**: 1 query, 55 impressions before at about position 38. The page keeps its other queries. A Word-format query at a weak position: a competitor or format mismatch. Low priority.

## Output as delivered

```markdown
# Rising and lost queries: example.com
Period: 8 Nov to 5 Dec 2026 vs 11 Oct to 7 Nov 2026 (and 9 Nov to 6 Dec 2025)

**In short:** 5 new, 2 breakout, 2 long questions, 4 lost queries (brand excluded). Gantt chart template searches grew from 40 to 870 impressions; the resource leveling feature page lost all its searches because it is set to noindex.

## Rising topics
| Topic | Example queries | Impressions now | Change | Last year | Ranking page (position) | Action |
|---|---|---|---|---|---|---|
| Gantt chart templates | free gantt chart template; gantt chart template excel | 870 | +2,075% | 35 | /templates/gantt-chart (13.6) | Striking distance; add Excel and Google Sheets downloads |
| Construction PM software | project management software for construction | 350 | +1,300% | 20 | /blog/construction-project-tips (26.2) | New page: /solutions/construction |

## Long questions worth answering
| Question | Impressions | Ranking page (position) | Answered on the page? |
|---|---|---|---|
| how to run a sprint retrospective with a remote team | 45 | /blog/sprint-retrospective (8.3) | No: add a "Remote teams" section |
| what is a resource histogram in project management | 38 | /glossary/resource-histogram (6.1) | Yes |

## Lost
| Page | Queries lost | Impressions before | Likely reason | Check to do |
|---|---|---|---|---|
| /features/resource-leveling | 3 | 270 | Page set to noindex by a template update | Remove noindex, confirm with URL Inspection, run seo-indexing-health on the features template |
| /templates/project-charter | 1 | 55 | Weak position (about 38) for a Word-format search | Look at who ranks for "project charter template word"; low priority |

## Page ideas
1. **Construction project management software** for "project management software for construction" and "construction project scheduling software" (350 impressions a month, growing). Fits because the product's scheduling and site-team features match these buyers. Type: new page at /solutions/construction.
2. **Gantt chart template downloads** for "gantt chart template excel" and "google sheets" (460 impressions). Fits because templates are a signup path for the product (from seo-context.md). Type: sections on /templates/gantt-chart.
3. **Remote retrospectives** for "how to run a sprint retrospective with a remote team" (45 impressions). Type: section on /blog/sprint-retrospective.

## Seasonal and watch list
- "year end project review template": 280 impressions, the same as last year (260). Seasonal. Refresh /templates/project-review before mid-December.
- "gant chart maker": 32 impressions at position 57. Watch.
- "kanban board for marketing teams" moved from /use-cases/marketing to /blog/kanban-marketing. Not lost; check with seo-cannibalization.

Data: Search Console (Web, United Kingdom), 8 Nov to 5 Dec 2026 vs 11 Oct to 7 Nov 2026 and 9 Nov to 6 Dec 2025. Brand pattern (example|exampel|example app). Thresholds: new ≥ 30, breakout ≥ 3× and ≥ 100, lost ≥ 50 impressions. Hidden queries 30% of clicks. Skipped: none.
```
