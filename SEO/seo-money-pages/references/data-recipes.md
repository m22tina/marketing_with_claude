# Data recipes: money pages

Use the same dates in both sources. Default: the 90 days ending 3 days ago (Search Console's lag). Run on 2026-12-08, that is 2026-09-07 to 2026-12-05.

You need two tables, joined later by normalised URL (`url-join-rules.md`):

| Table | Rows | Columns |
|---|---|---|
| Search Console | One per page | page, clicks, impressions, position (optionally non-brand clicks) |
| GA4 | One per landing page | landing page, sessions, key events (in total and per event), revenue |

Filter GA4 to Organic Search, and to source "google" when you compare with Search Console, since Organic Search also includes Bing and other engines.


## Search Console API

`POST https://www.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query`. Reference: https://developers.google.com/webmaster-tools/v1/searchanalytics/query

```json
{
  "startDate": "2026-09-07",
  "endDate": "2026-12-05",
  "dimensions": ["page"],
  "type": "web",
  "rowLimit": 25000,
  "startRow": 0,
  "dataState": "final"
}
```

Page with `startRow` (25000, 50000 ...) until a response has fewer than 25,000 rows. For non-brand clicks per page, add a `dimensionFilterGroups` filter on `query` with `excludingRegex` and your brand pattern; those totals exclude anonymised queries.

For the "value of a gain" step, also pull `["query", "page"]` for the pages in the first list, so you know each page's main queries and positions.

## GA4 Data API

`POST https://analyticsdata.googleapis.com/v1beta/properties/{propertyId}:runReport`. Reference: https://developers.google.com/analytics/devguides/reporting/data/v1/rest/v1beta/properties/runReport

```json
{
  "dateRanges": [{ "startDate": "2026-09-07", "endDate": "2026-12-05" }],
  "dimensions": [{ "name": "landingPagePlusQueryString" }],
  "metrics": [
    { "name": "sessions" },
    { "name": "engagedSessions" },
    { "name": "keyEvents" },
    { "name": "keyEvents:generate_lead" },
    { "name": "totalRevenue" }
  ],
  "dimensionFilter": {
    "andGroup": { "expressions": [
      { "filter": { "fieldName": "sessionDefaultChannelGroup", "stringFilter": { "matchType": "EXACT", "value": "Organic Search" } } },
      { "filter": { "fieldName": "sessionSource", "stringFilter": { "matchType": "EXACT", "value": "google" } } }
    ] }
  },
  "orderBys": [{ "metric": { "metricName": "sessions" }, "desc": true }],
  "limit": "100000",
  "offset": "0"
}
```

- `keyEvents:<event_name>` gives one key event's count; replace `generate_lead` with the events you agreed (`purchase`, `sign_up`, a form or call event).
- `totalRevenue` includes purchases, subscriptions and ad revenue; shops can use `purchaseRevenue` for purchases only.
- If `rowCount` in the response is above `limit`, page with `offset`.
- Use `landingPage` instead if you don't need query strings; it is easier to join.

## GA4 website (no code)

1. Reports, Engagement, Landing page. If your menu has no such report, use the search bar ("landing page") or build it in Explore, Free form, with dimension Landing page + query string.
2. Date range: the same dates as Search Console.
3. Add filter (under the report title): Session default channel group, exactly matches, Organic Search. Apply. Add a second condition Session source exactly matches google if you will compare with Search Console.
4. In the Key events column header, pick the events that count (or keep All events if all count).
5. Share this report, Download File, Download CSV.

## Search Console website (no code)

1. Performance, Search results. Web. Date: Custom, the same dates.
2. Pages tab. Export, Download CSV. Use `Pages.csv` (top 1,000 pages by clicks).
3. For more than 1,000 pages use Data Studio (formerly Looker Studio): Create, Data source, Search Console, the site, table **URL Impression**, search type Web, Connect, Create report, Table with dimension Landing Page and metrics URL Clicks, Impressions, Average Position; ⋮ menu, Export, CSV.

## Expected columns

| Source | Columns |
|---|---|
| Search Console `Pages.csv` | Top pages, Clicks, Impressions, CTR, Position |
| Data Studio URL Impression | Landing Page, URL Clicks, Impressions, Average Position |
| GA4 Landing page CSV | Landing page (usually with query string), Sessions, Active users, Key events, Total revenue, and others; the file starts with `#` lines that state the property and dates |
| GA4 API | dimensionValues[0] = landing page; metricValues in the order requested |

## Validate before joining

- Dates: the `#` header lines of the GA4 file and the Search Console date range match.
- Channel: the GA4 file was filtered to Organic Search (organic sessions are usually well under all sessions; if the file's total equals the site's total sessions, the filter is missing).
- Row counts: exactly 1,000 rows in `Pages.csv` means cut off. Compare the GA4 CSV's row count with the report's row total.
- Key events: the events in the file are the ones agreed; note if a key event was created during the period.
- Totals: GA4 organic sessions from Google usually come in below Search Console clicks (consent banners, blockers) and rarely far above them. If sessions are far above clicks, or a small fraction of them, check consent settings, cross-domain tracking and the filters before joining.
- Currency: one currency per property; note it.
