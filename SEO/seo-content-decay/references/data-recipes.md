# Data recipes for seo-content-decay

You need, per page and per complete calendar month: clicks, impressions and average position. Six months for the check, plus the same months a year earlier for seasonality. Optional: GA4 key events by landing page, Google update dates, and each high page's top queries.

Example dates assume today is 2026-12-08. The latest complete month is November 2026. The six months are June to November 2026. A year earlier is June to November 2025. Search Console keeps 16 months, so in December 2026 data starts around early August 2025: June and July 2025 are gone, and seasonality for a page whose best month was June or July 2026 is "unknown".


## Path A: Search Console API or MCP

The lightest way is one request per month with the `page` dimension. That returns one row per page instead of one per page per day.

`POST https://www.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query`

```json
{
  "startDate": "2026-11-01",
  "endDate": "2026-11-30",
  "dimensions": ["page"],
  "type": "web",
  "aggregationType": "auto",
  "dataState": "final",
  "rowLimit": 25000,
  "startRow": 0
}
```

- Repeat for every month from the earliest available to November 2026 (up to 16 requests). Page through with `startRow` if a month returns 25,000 rows.
- Rows: `keys` [page], `clicks`, `impressions`, `ctr`, `position`.
- Alternative: `"dimensions": ["page", "date"]` over the whole range, then sum by month. Same numbers, many more rows.
- A page's top queries for one month: `"dimensions": ["query"]` with a filter `{ "dimension": "page", "operator": "equals", "expression": "https://example.com/blog/boiler-pressure/" }`.
- Brand: page-level data can't remove brand queries. Leave out brand pages (homepage, about, login) or judge them on query-level data.

Reference: https://developers.google.com/webmaster-tools/v1/searchanalytics/query

GA4 Data API (optional), `POST https://analyticsdata.googleapis.com/v1beta/properties/{propertyId}:runReport`:

```json
{
  "dateRanges": [ { "startDate": "2026-06-01", "endDate": "2026-11-30" } ],
  "dimensions": [ { "name": "landingPage" }, { "name": "yearMonth" } ],
  "metrics": [ { "name": "sessions" }, { "name": "keyEvents" } ],
  "dimensionFilter": {
    "filter": { "fieldName": "sessionDefaultChannelGroup", "stringFilter": { "matchType": "EXACT", "value": "Organic Search" } }
  },
  "limit": 100000
}
```

## Path B: exports, no code

**Data Studio** (formerly Looker Studio):
1. Create, Data source, Search Console connector, the site, table "URL Impression", search type Web, Connect.
2. Create report, Table chart.
3. Dimensions: Landing Page, Date. Click the type icon next to Date and set it to Year Month.
4. Metrics: Url Clicks, Impressions, Average Position.
5. Date range: the last 16 months, ending on the last day of the latest complete month.
6. ⋮ menu, Export, CSV.

Expected columns: `Landing Page`, `Date` (as YYYYMM), `Url Clicks`, `Impressions`, `Average Position`. One row per page per month. Pages with no clicks in a month may be missing: treat a missing month as 0 clicks only if the page existed then.

Optional pivot: put Date in columns (Pivot table chart) to get one row per page with a column per month. Easier to read; same data.

**Search Console website**: there is no page-by-month export. You can check one page: Performance, add filter Page, Date "Last 16 months", Dates tab, then add up by month. Fine for 5 pages, not for a site.

**GA4 website** (optional): Reports, Engagement, Landing page, filter Session default channel group = Organic Search, last 6 months. Download the CSV for key events per page.

**Google update dates**: Google Search Status Dashboard, Ranking incidents. Note each update's start and end date. Core updates often take two weeks or more to roll out; use the dates the dashboard lists.

## Validate before using

| Check | Pass |
|---|---|
| Months | Complete calendar months only; the current month is left out |
| Coverage | The earliest month in the file; months before it are "unknown" for seasonality |
| Search type | Web |
| Rows | One per page per month; no duplicate page and month pairs |
| URLs | Same format throughout (protocol, `www`, trailing slash). Merge variants of one page |
| Migrations | URLs that changed are joined old to new using the redirect map |
| Totals | The sum of page clicks per month is close to the site's monthly clicks |

Write the months used and the earliest available month in the data line.
