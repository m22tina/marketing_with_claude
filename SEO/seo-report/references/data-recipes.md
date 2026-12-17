# Data recipes: SEO report

Example: a monthly report for November 2026, written on 8 December 2026.

| Period | Dates |
|---|---|
| This month | 2026-11-01 to 2026-11-30 |
| Last month | 2026-10-01 to 2026-10-31 |
| Same month last year | 2025-11-01 to 2025-11-30 |

For a weekly report: the last full Monday-to-Sunday week ending at least 3 days ago, the week before, and the same week 364 days earlier.

You need, for each period: clicks (all, brand, non-brand), impressions, average position, organic sessions, key events (and revenue for shops); the top pages and queries by change in clicks; dated notes and Google updates; and the state of each data source.


## Search Console API

`POST https://www.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query`. Reference: https://developers.google.com/webmaster-tools/v1/searchanalytics/query

Totals for one period (no dimensions returns one row):

```json
{
  "startDate": "2026-11-01",
  "endDate": "2026-11-30",
  "type": "web",
  "dataState": "final"
}
```

Non-brand totals: add

```json
"dimensionFilterGroups": [
  { "groupType": "and", "filters": [
    { "dimension": "query", "operator": "excludingRegex", "expression": "(?i)\\b(example|exampel)\\b" }
  ] }
]
```

Brand totals: the same with `includingRegex`. Run each body for the three periods.

Movers: `"dimensions": ["page"]` (then `["query"]`), `"rowLimit": 25000`, `"startRow": 0`, for this month and last month; join on page and subtract.

## GA4 Data API

`POST https://analyticsdata.googleapis.com/v1beta/properties/{propertyId}:runReport`

```json
{
  "dateRanges": [
    { "startDate": "2026-11-01", "endDate": "2026-11-30", "name": "this_month" },
    { "startDate": "2026-10-01", "endDate": "2026-10-31", "name": "last_month" },
    { "startDate": "2025-11-01", "endDate": "2025-11-30", "name": "last_year" }
  ],
  "dimensions": [{ "name": "sessionDefaultChannelGroup" }],
  "metrics": [{ "name": "sessions" }, { "name": "keyEvents" }, { "name": "totalRevenue" }],
  "dimensionFilter": { "filter": { "fieldName": "sessionDefaultChannelGroup", "stringFilter": { "matchType": "EXACT", "value": "Organic Search" } } }
}
```

GA4 allows up to four date ranges in one request; each row carries a `dateRange` value.

## Search Console website (no code)

1. Performance, Search results, Web.
2. Date, Compare, Custom: this month vs last month. Export, Download CSV (`Dates.csv`, `Queries.csv`, `Pages.csv`).
3. Repeat with this month vs the same month last year.
4. Add Query, Custom (regex), Doesn't match regex, your brand pattern; export both comparisons again for non-brand.
5. Optional: open the generative AI performance report (clicks and impressions from AI Overviews and AI Mode, by page, country and device) and export it for the same dates. Help: https://support.google.com/webmasters/answer/16984139

## GA4 website (no code)

1. Reports, Acquisition, Traffic acquisition. Date range: this month; Compare: last month (then same month last year).
2. Read the Organic Search row: Sessions, Key events, Total revenue.
3. Reports, Engagement, Landing page, filtered to Session default channel group = Organic Search, for the pages behind the movers.
4. Share this report, Download File, CSV.

## Data Studio (formerly Looker Studio) (monthly trend)

1. Create, Data source, Search Console, the site, **Site Impression**, Web. Connect. Create report.
2. Add a field for the brand split (see `seo-brand-vs-nonbrand`), then a Table: dimensions Date (as Year Month) and Brand group; metrics Clicks, Impressions, Average Position.
3. Date range: the last 13 complete months. ⋮ menu, Export, CSV.

## Validate before writing

- Every source covers the full period: Search Console's last day with data is at least the period's last day; GA4's `observedThrough` likewise.
- The period ended at least 3 days ago.
- Brand + non-brand is below the total (anonymised queries make the gap).
- The same filters on every comparison (search type, country, brand rule).
- Exports with exactly 1,000 rows are cut off: movers from them cover only the top pages and queries.
- A property, tracking or consent change during the period goes in the report's first lines.
