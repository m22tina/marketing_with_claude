# Data recipes: indexing health

You need:

1. Counts of indexed and not-indexed URLs by reason, with a date.
2. The URLs in each reason (as many as the source gives).
3. The state of every money page.
4. The URLs listed in each sitemap.
5. History, if any: last month's counts or URL states, to see what's new.


## URL Inspection API

`POST https://searchconsole.googleapis.com/v1/urlInspection/index:inspect`. Reference: https://developers.google.com/webmaster-tools/v1/urlInspection.index/inspect

```json
{
  "inspectionUrl": "https://example.com/pricing",
  "siteUrl": "sc-domain:example.com",
  "languageCode": "en-GB"
}
```

Read `inspectionResult.indexStatusResult`: `verdict`, `coverageState`, `robotsTxtState`, `indexingState`, `pageFetchState`, `lastCrawlTime`, `googleCanonical`, `userCanonical`, `sitemap`, `referringUrls`, `crawledAs`.

Quota: 2,000 inspections per property per day and 600 per minute. Spend it on:

- every money page,
- about 50 URLs per template (fewer for small templates), picked across old and new pages,
- every URL from a sitemap that you suspect is not indexable.

The API reports Google's last stored view, not a live test. Use the live test in the Search Console website to check a fix.

## Search Console website: page indexing export

1. Indexing, Pages. Note the date shown and the Indexed and Not indexed totals.
2. The filter at the top says "All known pages". Switch to "All submitted pages" or a single sitemap to see the indexed share for URLs you submitted. With one sitemap per template, this gives the indexed share per template.
3. Under "Why pages aren't indexed", click each reason. On the reason's page, Export, Download CSV. Each export holds up to 1,000 example URLs with their last crawl date, plus the chart's daily counts.
4. Name each file by reason and date, for example `crawled-not-indexed-2026-12-08.zip`.
5. Indexing, Sitemaps: note each sitemap's status and discovered URL count.

Save this month's files. Next month's comparison needs them.

## Sitemaps (any path)

1. Read `/robots.txt` for `Sitemap:` lines.
2. Open each sitemap or sitemap index; list every URL.
3. For each URL (or a sample of 200 on big sites), check: status code 200, no redirect, no `noindex` in the HTML or `X-Robots-Tag` header, canonical pointing to itself.
4. Count per sitemap: total, non-200, redirected, noindexed, non-canonical.

## No data

Without Search Console, check causes only:

- `/robots.txt`: which folders are blocked.
- Sitemaps: steps above.
- 10 key pages (money pages first): status code, robots meta, canonical, whether the main text is in the raw HTML, internal links pointing to them.

Say in the data line that this checks causes, not Google's index.

## Expected columns

| Source | Columns |
|---|---|
| Page indexing export (per reason) | URL, Last crawled; and a chart file with Date and counts |
| URL Inspection API | the `indexStatusResult` fields above |
| MCP `indexing` `urls` | the row fields above |
| Your sitemap check | URL, sitemap, status, final URL, noindex, canonical |

## Validate before grouping

- Dates: every export carries the same report date. The page indexing report runs a few days behind.
- Row counts: an export with exactly 1,000 URLs is a sample; the reason's total is on the report page. Say "sample of 1,000 of <total>".
- Property: a Domain property (`sc-domain:`) covers all subdomains and protocols; a URL-prefix property covers only its prefix. Make sure the money pages are inside the property you exported.
- Templates: after grouping, no more than about 5% of URLs should sit in "other". If more, add patterns.
