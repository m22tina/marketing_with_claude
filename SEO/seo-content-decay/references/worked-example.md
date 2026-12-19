# Worked example: seo-content-decay

A made-up project-management SaaS at example.com. All names, numbers, competitor domains and results pages below are invented for this example. The Google update is real (Google Search Status Dashboard).

`seo-context.md`: money pages /pricing/, /signup/, /features/*, /templates/*; seasonality: none known; Notes: none in 2026.

Today is 2026-12-08. Months: June to November 2026 (November is the latest complete month). Search Console data starts 2025-08-05, so the year-earlier months available are September, October and November 2025 (August 2025 is incomplete, June and July 2025 are gone).

Site clicks in November 2026: 18,000. Gate: the larger of 10 clicks or 2% of 18,000 (360), capped at 100 → **100 clicks**. "3× the gate" = 300 clicks.

## Input: clicks per page per month (excerpt)

| Page | Jun | Jul | Aug | Sep | Oct | Nov |
|---|---|---|---|---|---|---|
| /templates/gantt-chart-excel/ | 2,100 | 2,050 | 2,200 | 2,300 | 1,500 | 1,250 |
| /blog/project-status-report/ | 820 | 790 | 760 | 850 | 610 | 390 |
| /blog/agile-retrospective-ideas/ | 1,450 | 1,380 | 1,300 | 1,240 | 1,150 | 1,020 |
| /blog/q4-planning-checklist/ | 300 | 320 | 350 | 980 | 900 | 560 |
| /blog/kanban-vs-scrum/ | 640 | 610 | 600 | 580 | 470 | 450 |
| /features/resource-planning/ | 520 | 540 | 500 | 530 | 450 | 410 |
| /glossary/burndown-chart/ | 260 | 240 | 250 | 230 | 150 | 120 |
| /blog/new-features-march-2024/ | 140 | 130 | 120 | 100 | 70 | 30 |
| /blog/okr-examples/ | 60 | 55 | 50 | 48 | 40 | 30 |
| /blog/how-to-write-a-project-brief/ | 900 | 950 | 980 | 1,010 | 1,060 | 1,120 |
| /tag/agile/ | 310 | 290 | 280 | 260 | 200 | 150 |
| /pricing/ | 3,900 | 3,700 | 3,800 | 3,600 | 3,500 | 3,300 |

## Steps 2 and 3: best month, change, gates

| Page | Best (Jun–Oct) | Latest | Change | Lost | ≥20 best | ≤ −20% | ≥ 100 lost | Flag |
|---|---|---|---|---|---|---|---|---|
| /templates/gantt-chart-excel/ | Sep 2,300 | 1,250 | −46% | 1,050 | Yes | Yes | Yes | Yes |
| /blog/project-status-report/ | Sep 850 | 390 | −54% | 460 | Yes | Yes | Yes | Yes |
| /blog/agile-retrospective-ideas/ | Jun 1,450 | 1,020 | −30% | 430 | Yes | Yes | Yes | Yes |
| /blog/q4-planning-checklist/ | Sep 980 | 560 | −43% | 420 | Yes | Yes | Yes | Yes |
| /blog/kanban-vs-scrum/ | Jun 640 | 450 | −30% | 190 | Yes | Yes | Yes | Yes |
| /features/resource-planning/ | Jul 540 | 410 | −24% | 130 | Yes | Yes | Yes | Yes |
| /glossary/burndown-chart/ | Jun 260 | 120 | −54% | 140 | Yes | Yes | Yes | Yes |
| /blog/new-features-march-2024/ | Jun 140 | 30 | −79% | 110 | Yes | Yes | Yes | Yes |
| /blog/okr-examples/ | Jun 60 | 30 | −50% | 30 | Yes | Yes | No | No |
| /blog/how-to-write-a-project-brief/ | | | growing | | | | | No |
| /tag/agile/ | | | | | | | | Skipped (tag URL) |
| /pricing/ | | | | | | | | Skipped (brand-driven page) |

Example: /templates/gantt-chart-excel/: 1,250 ÷ 2,300 − 1 = −45.7%, shown as −46%. Lost 2,300 − 1,250 = 1,050.

## Step 4: seasonality

| Page | Last year, same two months | Change last year | Seasonal? |
|---|---|---|---|
| /templates/gantt-chart-excel/ | Sep 2025 1,900 → Nov 2025 1,850 | −3% | No |
| /blog/project-status-report/ | Sep 2025 700 → Nov 2025 680 | −3% | No |
| /blog/q4-planning-checklist/ | Sep 2025 870 → Nov 2025 470 | −46% | **Yes** (−15% or worse) |
| Pages with a June or July best month | Not available | | Unknown |

## Step 5: Google updates

The Google Search Status Dashboard lists the September 2026 spam update from 2026-09-24 to about 2026-10-08. Two pages' drops start in early October, inside that rollout: /templates/gantt-chart-excel/ and /blog/project-status-report/. That is a timing match only.

## Step 6: severity

- High (−40% or worse, or 300+ lost): gantt-chart-excel (−46%, 1,050), project-status-report (−54%), agile-retrospective-ideas (430 lost), burndown-chart (−54%), new-features-march-2024 (−79%).
- Watch: kanban-vs-scrum (−30%, 190), resource-planning (−24%, 130).
- Seasonal, left out: q4-planning-checklist.

## Step 7: likely cause (same months, impressions and position)

| Page | Impressions best → latest | Position best → latest | Likely cause |
|---|---|---|---|
| /templates/gantt-chart-excel/ | 96,000 → 86,000 (−10%) | 2.0 → 4.8 | Lost rankings |
| /blog/project-status-report/ | 41,000 → 36,000 (−12%) | 3.1 → 6.4 | Lost rankings |
| /blog/agile-retrospective-ideas/ | 60,000 → 58,000 (−3%) | 2.4 → 2.6 | Results page takes the click |
| /blog/kanban-vs-scrum/ | 22,000 → 15,000 (−32%) | 3.0 → 3.1 | Less demand |
| /features/resource-planning/ | 19,000 → 18,000 (−5%) | 5.2 → 6.9 | Lost rankings |
| /glossary/burndown-chart/ | 9,800 → 6,100 | 4.1 → 7.9 | Cannibalization: /blog/what-is-a-burndown-chart/ now ranks for its top queries |
| /blog/new-features-march-2024/ | 9,000 → 2,500 (−72%) | 6.0 → 9.5 | Less demand: the feature was renamed in 2025 |

## Steps 8 to 10: results, quality and verdicts

- gantt-chart-excel: the top 3 for "gantt chart template excel" (competitor-a.example/templates/gantt, competitor-b.example/gantt-excel, competitor-c.example/free-gantt) all offer a Google Sheets version and show screenshots dated 2026. This page offers Excel only, with 2023 screenshots. REFRESH.
- project-status-report: the top 3 for "project status report template" lead with a filled-in example and a one-page format; this page starts with 400 words of theory. REFRESH.
- agile-retrospective-ideas: still position 2.6; an AI Overview lists ten ideas above the results. The page itself is current (30 ideas, examples from 2026); not weak. KEEP; run `seo-ctr-leak`.
- kanban-vs-scrum: impressions fell as much as clicks; position steady. The page answers the comparison in a table at the top and its facts are current; not weak. KEEP, recheck in March 2027.
- resource-planning: money page; the top 3 show a capacity view and pricing per seat; this page has neither. REFRESH, first in the plan.
- burndown-chart glossary: 180 words; the blog post covers it fully and now ranks. MERGE into /blog/what-is-a-burndown-chart/ with a 301.
- new-features-march-2024: 0 key events in 6 months, no external links (Search Console, Links), the feature is now "Automations". REMOVE: 301 to /features/automations/.

## The finished output

## Content decay: example.com

**214 pages checked; 7 decaying (5 high, 2 watch); 1 seasonal left out. About 2,510 clicks a month lost against each page's best month.**

| Page | Best month (clicks) | Latest month (clicks) | Change | Seasonal last year? | Likely cause | Quality | Verdict | First fix |
|---|---|---|---|---|---|---|---|---|
| /templates/gantt-chart-excel/ | 2026-09 (2,300) | 2026-11 (1,250) | −46% | No (−3%) | Lost rankings (2.0 → 4.8) | Weak: Excel only, 2023 screenshots | REFRESH | Add a Google Sheets version and current screenshots |
| /blog/project-status-report/ | 2026-09 (850) | 2026-11 (390) | −54% | No (−3%) | Lost rankings (3.1 → 6.4) | Weak: 400 words of theory before the template | REFRESH | Open with a filled-in one-page example |
| /blog/agile-retrospective-ideas/ | 2026-06 (1,450) | 2026-11 (1,020) | −30% | Unknown | Results page takes the click | Good | KEEP | Run `seo-ctr-leak` |
| /glossary/burndown-chart/ | 2026-06 (260) | 2026-11 (120) | −54% | Unknown | Your blog post now ranks instead | Weak: repeats the blog post | MERGE | Move its example into /blog/what-is-a-burndown-chart/, 301 |
| /blog/new-features-march-2024/ | 2026-06 (140) | 2026-11 (30) | −79% | Unknown | Less demand (feature renamed) | Weak: describes a renamed feature | REMOVE | 301 to /features/automations/ |
| /blog/kanban-vs-scrum/ | 2026-06 (640) | 2026-11 (450) | −30% | Unknown | Less demand (impressions −32%) | Good | KEEP | Recheck March 2027 |
| /features/resource-planning/ | 2026-07 (540) | 2026-11 (410) | −24% | Unknown | Lost rankings (5.2 → 6.9) | Weak: no capacity view or pricing | REFRESH | Add a capacity view example and per-seat pricing |

### Refresh plan

**1. /features/resource-planning/** (money page; main queries "resource planning tool", "resource planning software"). Trial starts from organic fell from 14 in July to 11 in November.
- Add: a capacity view example with a real-looking team of 8 (all top 3 show one: competitor-a.example/resource-planning, competitor-b.example/features/capacity, competitor-c.example/resource-management).
- Add: per-seat pricing in a short table, linked to /pricing/.
- Update: screenshots from the current product.
- Links: from /blog/capacity-planning/ and /templates/resource-plan/, with "resource planning tool" as link text.

**2. /templates/gantt-chart-excel/** (main queries "gantt chart template excel", "free gantt chart template"). Trial starts fell from 38 in September to 21 in November.
- Add: a Google Sheets version beside the Excel download (all top 3 offer both).
- Update: screenshots and the "how to use" steps for current Excel menus.
- Cut: the 2023 "what's new" paragraph.
- Links: from /features/gantt-charts/ and /blog/project-timeline/.

**3. /blog/project-status-report/** (main queries "project status report template", "project status report example").
- Add: a filled-in one-page example at the top, then the template (the top 3 all lead with an example).
- Cut: the 400-word history of status reporting; keep 2 lines.
- Update: the tool list; two of the five tools named no longer exist.
- Links: to /templates/ from the example.

Keep each URL. Update the visible date only where the content truly changed.

### Google updates in the period

| Update | Dates | Pages whose drop started then |
|---|---|---|
| September 2026 spam update | 2026-09-24 to about 2026-10-08 | /templates/gantt-chart-excel/, /blog/project-status-report/ |

Timing match only. The refreshes above answer what the current top results do better, whatever the cause.

### Checked and left

| Page | Why |
|---|---|
| /blog/q4-planning-checklist/ | Seasonal: fell 46% between the same months last year |
| /blog/okr-examples/ | Lost 30 clicks, under the 100-click gate |
| /tag/agile/ | Tag page, not content |
| /pricing/ | Driven by brand searches; judge with `seo-brand-vs-nonbrand` |

**Data:** Search Console, web, monthly clicks June to November 2026; last year September to November 2025 (earlier months no longer available); brand pages left out. Trial starts from GA4, organic.

**Next:** run `seo-change-impact` on the 3 refreshed pages 28 days after Google recrawls them.
