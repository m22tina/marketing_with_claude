# Data recipes for seo-striking-distance

You need one table: query, page, clicks, impressions and average position for the last 28 complete days, web search. Optional: GA4 organic sessions and key events by landing page, to rank by value.

Example dates below assume today is 2026-12-08. The last complete day is 2026-12-05 (Search Console runs 2 to 3 days behind), so 28 days is 2026-11-08 to 2026-12-05.


## Path A: Search Console API or MCP

`POST https://www.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query` (`siteUrl` URL-encoded, for example `sc-domain%3Aexample.com`).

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
        { "dimension": "country", "operator": "equals", "expression": "gbr" },
        { "dimension": "query", "operator": "excludingRegex", "expression": "example ?plumb|exampleplumbing" }
      ]
    }
  ],
  "aggregationType": "auto",
  "dataState": "final",
  "rowLimit": 25000,
  "startRow": 0
}
```

- Drop the country filter if the site has no main country. Countries are 3-letter ISO codes.
- The brand regex comes from `seo-context.md`. Alternatively, on eligible properties, filter `brandedClassification` equals `NON_BRANDED` instead (it can't be combined with a `query` filter in the same request, and has data from 21 February 2026).
- Paging: repeat with `startRow` 25000, 50000 and so on until a response has fewer than 25,000 rows.
- Each row: `keys` = [query, page], then `clicks`, `impressions`, `ctr` (0 to 1) and `position`.
- Google returns top rows only, with a documented cap of 50,000 rows per day per search type. On very large sites, run it per folder with a `page` `contains` filter.

Reference: https://developers.google.com/webmaster-tools/v1/searchanalytics/query and https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data

GA4 Data API (optional), `POST https://analyticsdata.googleapis.com/v1beta/properties/{propertyId}:runReport`:

```json
{
  "dateRanges": [ { "startDate": "2026-11-08", "endDate": "2026-12-05" } ],
  "dimensions": [ { "name": "landingPage" } ],
  "metrics": [ { "name": "sessions" }, { "name": "keyEvents" }, { "name": "totalRevenue" } ],
  "dimensionFilter": {
    "filter": { "fieldName": "sessionDefaultChannelGroup", "stringFilter": { "matchType": "EXACT", "value": "Organic Search" } }
  },
  "limit": 10000
}
```

`landingPage` is a path without the domain or query string; join it to the Search Console page by path.

## Path B: exports, no code

**Data Studio** (formerly Looker Studio). Best for any site with more than a few hundred queries.
1. Create, Data source, Search Console connector, pick the site, table "URL Impression", search type Web, Connect.
2. Create report. Insert a Table chart.
3. Dimensions: Query, Landing Page. Metrics: Impressions, Url Clicks, Average Position.
4. Date range on the chart: 2026-11-08 to 2026-12-05 (custom).
5. Optional filter on the chart: Country equals your main market.
6. On the table's ⋮ menu: Export, CSV.

Expected columns: `Query`, `Landing Page`, `Impressions`, `Url Clicks`, `Average Position`.

**Search Console website** (small sites only):
1. Performance, Search results. Search type Web, Date: custom 28 days.
2. Export, Download CSV. Use `Queries.csv` (Top queries, Clicks, Impressions, CTR, Position).
3. It has no page column. For each shortlisted query, filter Query exactly matches it and read the Pages tab.
4. Each table stops at 1,000 rows. If `Queries.csv` has exactly 1,000 rows, the list was cut off; switch to Data Studio.

**GA4 website** (optional): Reports, Engagement, Landing page. Add filter Session default channel group exactly matches Organic Search. Same 28 days. Share this report, Download file, CSV.

## Validate the file before using it

| Check | Pass |
|---|---|
| Dates | Exactly 28 complete days, ending at least 2 days before today |
| Search type | Web |
| Columns | Query and page together (or Queries only, website path) |
| Rows | Not exactly 1,000 (website export) |
| Positions | Mostly between 1 and 100; position 0 or blank rows removed |
| Brand | Brand rows removed with the regex, and the count of removed rows noted |
| Totals | Query-level clicks lower than the site total is normal (rare queries are hidden) |

If the file covers a different period, say so and scale to 30 days with the real day count (× 30 ÷ days).
