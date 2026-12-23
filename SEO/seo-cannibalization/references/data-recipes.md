# Data recipes for seo-cannibalization

You need:
1. Query × page rows (clicks, impressions, average position) for the last 28 complete days, web search.
2. For each flagged query: page × date rows over the same 28 days, to see which page led each day.
3. Optional: GA4 key events by landing page, and external links per page, to choose the owner.

Example dates assume today is 2026-12-08: 2026-11-08 to 2026-12-05.


## Path A: Search Console API or MCP

`POST https://www.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query`

Step 1, query × page:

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

Page through with `startRow` until fewer than 25,000 rows return. Rows: `keys` [query, page], `clicks`, `impressions`, `ctr`, `position`.

Then, per query: total impressions = the sum of its rows' impressions; each page's share = its impressions ÷ that total. Flag queries with 100+ impressions and 2+ pages at 10% or more.

Step 2, daily leaders for each flagged query:

```json
{
  "startDate": "2026-11-08",
  "endDate": "2026-12-05",
  "dimensions": ["date", "page"],
  "type": "web",
  "dimensionFilterGroups": [
    { "groupType": "and", "filters": [ { "dimension": "query", "operator": "equals", "expression": "boiler repair leeds" } ] }
  ],
  "rowLimit": 25000
}
```

For each date, the leader is the flagged page with the best (lowest) position that day. Count the days on which the leader differs from the previous day with data: that's the swap count. Days with no impressions for either page are skipped. `equals` is case-sensitive for queries; Search Console stores queries in lowercase.

Reference: https://developers.google.com/webmaster-tools/v1/searchanalytics/query

## Path B: exports, no code

**Data Studio** (formerly Looker Studio):
1. Create, Data source, Search Console connector, the site, table "URL Impression", search type Web, Connect.
2. Create report, Table chart. Dimensions: Query, Landing Page. Metrics: Impressions, Url Clicks, Average Position. Date range 2026-11-08 to 2026-12-05.
3. ⋮ menu, Export, CSV. This is step 1.
4. For step 2, add a filter on the chart (Query equals the flagged query), add Date as the first dimension, and export again. Or add Date for all queries and filter the file yourself (large).

Expected columns: `Query`, `Landing Page`, `Impressions`, `Url Clicks`, `Average Position`, and `Date` for step 2.

**Search Console website** (small sites, a few queries):
1. Performance, Search results, Web, last 28 days.
2. Filter Query, exact, the query. Pages tab: each page's clicks, impressions and position. That is step 1 for one query.
3. Then also filter Page, exact, one of the pages, and open the Dates tab. Repeat for the other page. Compare positions day by day: that is step 2.
4. There's no query × page export from the website; for more than a handful of queries use Data Studio.

**External links per page**: Search Console, Links, External links, Top linked pages. Export it.

**GA4**: Reports, Engagement, Landing page, filter Session default channel group = Organic Search, last 3 months. Download CSV for key events per page.

## Validate before using

| Check | Pass |
|---|---|
| Dates | 28 complete days, same range in both steps |
| Search type | Web |
| Brand | Removed before flagging |
| Country | One market for multi-country sites |
| URL variants | Same page with and without a trailing slash, parameters or `http`: report as a technical duplicate, don't count it as two pages |
| Rows | Not exactly 1,000 (website export) |
| Shares | Each query's page shares add up to 100% |

Note: impressions by page add up to more than impressions for the query in the main Performance chart, because the chart counts one impression when two of your pages show together. Use the page-level sum consistently for shares.
