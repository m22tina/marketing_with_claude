# Data recipes: rising and lost queries

You need query rows (with page) for three windows of the same length:

| Window | Default | Why |
|---|---|---|
| Now | Last 28 complete days, ending 3 days ago | The period you report |
| Before | The 28 days just before "now" | New, breakout and lost |
| Last year | The same 28 days one year earlier, weekdays matched (364 days back) | Seasonality check |

Example for a report run on 2026-12-08: now = 2026-11-08 to 2026-12-05; before = 2026-10-11 to 2026-11-07; last year = 2025-11-09 to 2025-12-06.


## Search Console API

Endpoint: `POST https://www.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query`, where `siteUrl` is URL-encoded `sc-domain:example.com` or `https://www.example.com/`. Reference: https://developers.google.com/webmaster-tools/v1/searchanalytics/query

Run this body three times, once per window:

```json
{
  "startDate": "2026-11-08",
  "endDate": "2026-12-05",
  "dimensions": ["query", "page"],
  "type": "web",
  "dimensionFilterGroups": [
    {
      "groupType": "and",
      "filters": [
        { "dimension": "query", "operator": "excludingRegex", "expression": "example|exampel|example app" },
        { "dimension": "country", "operator": "equals", "expression": "GBR" }
      ]
    }
  ],
  "rowLimit": 25000,
  "startRow": 0,
  "dataState": "final"
}
```

- Paging: if a response returns 25,000 rows, repeat with `startRow` 25000, 50000 and so on until a response has fewer rows.
- Drop the country filter if the site serves several markets equally; run per market otherwise.
- Brand: the regex filter above is your own pattern. Google's `brandedClassification` filter (`NON_BRANDED`) can't be combined with a `query` filter in the same request and only has data from 21 February 2026, so for this skill the regex is simpler.
- For query-level totals that match the Performance report, also run with `"dimensions": ["query"]` only. Query + page rows split a query's impressions across pages.
- The API returns top rows, not every row. Very large sites still lose some tail.

## Export from the Search Console website

1. Performance, Search results. Search type: Web.
2. Date: Custom, set the "now" window. Don't use Compare: a Compare export lists the top 1,000 rows by the current period, so lost queries fall out.
3. Add a filter if needed: Query, "Doesn't match regex", your brand pattern with `(?i)` in front.
4. Export, Download CSV. You get a zip with `Queries.csv`, `Pages.csv`, `Countries.csv`, `Devices.csv`, `Search appearance.csv`, `Dates.csv` and `Filters.csv`.
5. Repeat for the "before" and "last year" windows. Rename the zips by window.

The website export has no query + page rows. To find the ranking page for a cluster, click the query in the table, then the Pages tab.

## Data Studio (formerly Looker Studio) (no code, more than 1,000 rows)

1. Open Data Studio, then Create, Data source, Search Console.
2. Pick the site, then the table **URL Impression** (it has Query and Landing Page together), search type **Web**. Connect.
3. Create report. Add a chart, Table.
4. Dimensions: Query, Landing Page. Metrics: Impressions, URL Clicks, Average Position.
5. Date range: Custom, the "now" window. Add a filter control or chart filter to exclude brand (Query, Exclude, RegExp Match, your pattern).
6. Set rows per page high, then on the table's ⋮ menu choose Export, CSV.
7. Change the date range to "before", export again; then "last year".

For query totals without the page split, use the **Site Impression** table instead (dimension Query; metrics Impressions, Clicks, Average Position).

## Expected columns

| Source | Columns |
|---|---|
| Website export `Queries.csv` | Top queries, Clicks, Impressions, CTR, Position |
| API (query, page) | keys[0] = query, keys[1] = page, clicks, impressions, ctr (0 to 1), position |
| Data Studio URL Impression | Query, Landing Page, Impressions, URL Clicks, Average Position |

CTR in the website export is text with a % sign ("3.2%"); convert before calculating.

## Validate before analysing

- Each file covers the window it is named for (check `Filters.csv` in website exports, or the date range you set).
- None of the windows includes the last 3 days.
- Row count: exactly 1,000 rows in a website export means it was cut off. Say so in the data line.
- Sum of clicks in the query file is below the site total in `Dates.csv`; the gap is anonymised queries. Report it as a percentage.
- All three windows use the same filters (brand, country, search type).
- Spot-check 3 queries in the Search Console website against the file.
