# Story patterns

Each pattern is a section order that answers the reader's questions in the order they ask them: what happened, how big, why, where, what to do. Component names are from `report-components.md`. Leave out any section you have no data for.

## General pattern (any report)

1. `hero`: the finding as the title (slides show no subtitles by default, so the title carries the point), coverage pills for the data used.
2. `stats`: three or four headline numbers with their comparison.
3. One or two evidence sections that show the cause (`line`, `bars`, `compare`, `table`).
4. `actions` or `issues`: what to do, in order.
5. `roadmap`: when, if the work runs over weeks.
6. `notes`: sources, dates, exclusions, not checked.

## Traffic drop (`seo-traffic-drop`)

1. `hero`: "Clicks fell N% after <date>, and <where> lost most of it".
2. `stats`: clicks, impressions, CTR, share of the loss on the top pages.
3. `line`: daily clicks with last year dashed and a `markers` entry for the update or change date.
4. `bars`: clicks lost by page (or query, device, country), with any page that grew in green.
5. `compare`: the biggest loser before and after (clicks, position, top query).
6. `donut`: the loss split by cause.
7. `table`: causes ruled out, with what was checked and the result.
8. `roadmap`: compare, improve, check again.
9. `notes`.

See `example-traffic-drop.json`.

## Monthly or weekly SEO report (`seo-report`)

1. `hero`: direction, size and main reason in one line. Set `meta.preparedFor` for a client.
2. `stats`: non-brand clicks, all clicks, impressions, search conversions, each with the change.
3. `line`: this period against last period and the same period last year.
4. `bars`: top movers up and down by clicks (green and red tones).
5. `text`: what we did and what it changed, with a confidence word for each cause.
6. `actions` with one item: the next thing to do and why.
7. `notes`: brand rule, sources, data gaps at the top of the list.

## Content decay (`seo-content-decay`)

1. `hero`: how much of the site earns its keep ("38% of pages got no clicks in 12 months").
2. `donut`: pages by verdict (keep, refresh, merge, redirect, remove).
3. `bars`: clicks by template or folder.
4. `quadrant`: pages by impact and effort to fix.
5. `table`: the top 15 pages to act on, with verdict and reason.
6. `roadmap`: refresh first, then merges and redirects, then removals.
7. `notes`: how verdicts were decided, what was excluded.

## Opportunity reports (`seo-striking-distance`, `seo-ctr-leak`, `seo-rising-and-lost-queries`)

1. `hero`: the size of the prize from the data ("12 pages are 2 places from about 1,900 more clicks a month").
2. `stats`: number of opportunities, extra clicks a month (with the formula in notes), pages involved.
3. `bars` or `table`: opportunities ranked by expected gain.
4. `serp`: the current title and description against the rewrite, for title and CTR work.
5. `issues` with `tip` or `medium` severity: one slide per page, with the exact change.
6. `notes`.

## AI visibility (`seo-ai-search-visibility`)

1. `hero`: an AI readiness score if one was computed, and the main blocker.
2. `matrix`: which AI and search bots can reach the site (rows: bots, cells: status).
3. `stats`: AI assistant referrals, AI crawler visits, prompts where the site was cited.
4. `bars`: citations or referrals by assistant.
5. `issues`: what blocks access or quoting.
6. `notes`, including the myths left out on purpose (llms.txt, "AI schema").


## Cannibalization (`seo-cannibalization`)

1. `hero`: how many searches are split and how many clicks are at stake.
2. `table`: search, competing pages, clicks each, the page that should own it.
3. `compare`: the worst case, page against page.
4. `issues`: one slide per search with the fix (merge, redirect, re-target, link).
5. `notes`.

## Local audit (`seo-local-audit`)

1. `hero`: a score if computed, and the biggest gap in Maps.
2. `checklist`: Business Profile basics.
3. `matrix`: name, address and phone across directories.
4. `bars`: reviews against nearby competitors (yours with `highlight`).
5. `issues` and `roadmap`.
6. `notes`.

## Indexing (`seo-indexing-health`)

1. `hero`: how many important pages Google doesn't index.
2. `funnel`: found → crawled → indexed → getting clicks.
3. `bars`: not-indexed pages by template or folder.
4. `issues`: one slide per group, with the fix and "done when".
5. `delta`: changes since last week, when there is a previous run.
6. `notes`.

## Change impact (`seo-change-impact`)

1. `hero`: "It worked", "It didn't" or "Too early to say", with the number.
2. `line`: changed pages against the rest of the site, with a marker on the change date.
3. `compare`: 28 days before and after.
4. `text`: confidence and what else changed in the same window.
5. `notes`.

## Money pages and brand split (`seo-money-pages`, `seo-brand-vs-nonbrand`)

1. `hero`: the finding in money or conversions, from the user's own data.
2. `stats`: conversions from search, share from non-brand, revenue if tracked.
3. `quadrant`: pages by impact and effort, so high converters that rank poorly show as quick wins.
4. `bars` or `line`: brand against non-brand over time.
5. `actions`.
6. `notes`.
