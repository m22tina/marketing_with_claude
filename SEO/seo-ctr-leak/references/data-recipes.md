# Data recipes for seo-ctr-leak

You need:
1. Query × page rows (clicks, impressions, average position) for the last 28 complete days, web search.
2. The same for the same 28 days a year earlier, if Search Console still has them (it keeps 16 months).
3. Optional: search appearance rows, if the site has rich results.
4. Optional: the Generative AI performance report by page, same 28 days.

Example dates assume today is 2026-12-08: current period 2026-11-08 to 2026-12-05; a year earlier, weekdays matched, 2025-11-09 to 2025-12-06.


## Path A: Search Console API or MCP

`POST https://www.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query`

Current period:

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
        { "dimension": "query", "operator": "excludingRegex", "expression": "example ?plumb|exampleplumbing" },
        { "dimension": "country", "operator": "equals", "expression": "gbr" }
      ]
    }
  ],
  "dataState": "final",
  "rowLimit": 25000,
  "startRow": 0
}
```

- Page through with `startRow` 25000, 50000 and so on until fewer than 25,000 rows come back.
- Year earlier: the same body with `startDate` 2025-11-09 and `endDate` 2025-12-06.
- Instead of the brand regex, eligible properties can filter `brandedClassification` equals `NON_BRANDED` (data from 21 February 2026 only, so not for last year's period; can't be combined with a `query` filter).
- Rows: `keys` [query, page], `clicks`, `impressions`, `ctr` (0 to 1), `position`.

Search appearance (rich results). First list the values the site has:

```json
{ "startDate": "2026-11-08", "endDate": "2026-12-05", "dimensions": ["searchAppearance"], "type": "web" }
```

Then, for each value that matters (for example review snippets or product results), filter by it and group by query and page:

```json
{
  "startDate": "2026-11-08",
  "endDate": "2026-12-05",
  "dimensions": ["query", "page"],
  "type": "web",
  "dimensionFilterGroups": [ { "groupType": "and", "filters": [ { "dimension": "searchAppearance", "operator": "equals", "expression": "<value from the first request>" } ] } ],
  "rowLimit": 25000
}
```

Run the same pair for last year. A query that had an appearance last year and not this year has lost a rich result.

Reference: https://developers.google.com/webmaster-tools/v1/searchanalytics/query

## Path B: exports, no code

**Query × page table, Data Studio** (formerly Looker Studio):
1. Create, Data source, Search Console connector, the site, table "URL Impression", search type Web, Connect.
2. Create report, Table chart. Dimensions: Query, Landing Page. Metrics: Impressions, Url Clicks, Average Position.
3. Date range: 2026-11-08 to 2026-12-05. Optional filter: Country equals your main market.
4. ⋮ menu, Export, CSV. Then change the date range to 2025-11-09 to 2025-12-06 and export again.

Expected columns: `Query`, `Landing Page`, `Impressions`, `Url Clicks`, `Average Position`. Compute CTR yourself (Url Clicks ÷ Impressions); don't average a CTR column.

**Search Console website** (small sites):
1. Performance, Search results, Web, custom dates. Export, Download CSV.
2. `Queries.csv` has Top queries, Clicks, Impressions, CTR, Position, without pages. For each leak, filter Query exactly matches it and read the Pages tab to find the page.
3. `Search appearance.csv` lists rich result types for the period. Export last year's too and compare.
4. Over 1,000 rows in a tab: switch to Data Studio.

**Generative AI performance report** (Search Console website):
1. Open the property, then the Generative AI performance report for Search from the Search Console menu (the help page below has a direct link). If it doesn't open, the site hasn't had enough AI-feature impressions yet.
2. Set the same 28 days. Tick Total clicks, Total impressions and Average CTR.
3. Pages tab. Export. Values shown as "~" or "-" export as zeros.
4. Expected columns: page, clicks, impressions, CTR. Table rows are aggregated by page, like the Pages tab of the main report.

Help page: https://support.google.com/webmasters/answer/16984139

## Validate before using

| Check | Pass |
|---|---|
| Dates | 28 complete days; last year's file has the same weekdays |
| Search type | Web in both files |
| Brand | Removed with the same regex in both periods |
| Rows | Not exactly 1,000 (website export) |
| Position | Use rows with position 10 or better for flagging; keep all rows for the curve |
| CTR | Recomputed from clicks and impressions |
| AI report | Same dates as the main export; page URLs match the Landing Page format (protocol, trailing slash) |

If last year's file is missing (the site is younger than a year, or the property is new), write "last year: not available" and skip that check.
