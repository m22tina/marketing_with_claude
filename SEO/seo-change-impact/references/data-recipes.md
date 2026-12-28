# Data recipes: change impact

Example used below: a title rewrite on `https://example.com/templates/gantt-chart` went live on 2026-10-14.

| Window | Dates | Rule |
|---|---|---|
| Before | 2026-09-16 to 2026-10-13 | 28 days ending the day before the change |
| After | 2026-10-17 to 2026-11-13 | 28 days starting 3 days after the change |
| Earliest measure date | 2026-11-17 | After window end + 3 days of Search Console lag (34 days after the change) |
| Weekly ratio check | 2026-08-19 to 2026-10-13 | 8 weeks before the change |

You need, for each window: clicks, impressions, CTR and position for (a) the changed page(s), (b) the baseline, and (c) the target queries on the changed page. Daily rows let you build weekly ratios.


## Search Console API

`POST https://www.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query`. Reference: https://developers.google.com/webmaster-tools/v1/searchanalytics/query

Changed page, daily rows across both windows plus the 8 weeks before:

```json
{
  "startDate": "2026-08-19",
  "endDate": "2026-11-13",
  "dimensions": ["date"],
  "type": "web",
  "dimensionFilterGroups": [
    { "groupType": "and", "filters": [
      { "dimension": "page", "operator": "equals", "expression": "https://example.com/templates/gantt-chart" }
    ] }
  ],
  "rowLimit": 25000,
  "startRow": 0,
  "dataState": "final"
}
```

Baseline: the same body with `"operator": "notEquals"` (one page) or `"operator": "excludingRegex"` with a pattern of all changed URLs.

Control group: `"operator": "includingRegex"` with a pattern matching the control URLs.

Target queries: `"dimensions": ["query"]` with the page filter, once per window.

Several changed pages: `"dimensions": ["date"]` with `includingRegex` on `page` gives their combined daily total.

## GA4 Data API (optional)

`POST https://analyticsdata.googleapis.com/v1beta/properties/{propertyId}:runReport`

```json
{
  "dateRanges": [
    { "startDate": "2026-09-16", "endDate": "2026-10-13", "name": "before" },
    { "startDate": "2026-10-17", "endDate": "2026-11-13", "name": "after" }
  ],
  "dimensions": [{ "name": "landingPage" }],
  "metrics": [{ "name": "sessions" }, { "name": "keyEvents" }],
  "dimensionFilter": {
    "andGroup": { "expressions": [
      { "filter": { "fieldName": "sessionDefaultChannelGroup", "stringFilter": { "matchType": "EXACT", "value": "Organic Search" } } },
      { "filter": { "fieldName": "landingPage", "stringFilter": { "matchType": "EXACT", "value": "/templates/gantt-chart" } } }
    ] }
  }
}
```

With two date ranges, each row also carries a `dateRange` dimension value (`before` or `after`).

## Search Console website (no code)

1. Performance, Search results, Web.
2. + Add filter, Page, Exact URL, the changed URL.
3. Date, Compare, Custom: the after window against the before window.
4. Export, Download CSV. `Dates.csv` has daily rows for both periods; `Queries.csv` has the target queries for both.
5. Change the page filter to "URLs not containing" the changed URL (or the folder for a group). Export again: that is the baseline.
6. For a control group, use Page, Custom (regex), with the control URLs, and export.
7. Optional: right-click the chart on the change date to add an annotation (up to 120 characters). Annotations don't show in comparison mode.

Annotations help: https://support.google.com/webmasters/answer/16530728

## Data Studio (formerly Looker Studio) (no code, many pages)

1. Create, Data source, Search Console, the site, **URL Impression**, Web. Connect. Create report.
2. Table: dimensions Date, Landing Page; metrics URL Clicks, Impressions, Average Position.
3. Add a filter: Landing Page, RegExp Match, the changed URLs (and a second table for the control URLs).
4. Date range: from 8 weeks before the change to the end of the after window.
5. ⋮ menu, Export, CSV.

## Expected columns

| Source | Columns |
|---|---|
| Website `Dates.csv` in Compare mode | Date, and Clicks, Impressions, CTR, Position for each period |
| API (date) | keys[0] = date, clicks, impressions, ctr, position |
| Data Studio | Date, Landing Page, URL Clicks, Impressions, Average Position |
| MCP `search` `trend` | points with date, clicks, impressions, ctr, position |

## Validate before measuring

- The before window ends the day before the change; the after window starts at least 3 days after it; both are 28 days (or both 56).
- The after window ended at least 3 days before you pull data.
- Days with no data: the API omits them. Count rows per window; a missing day must be dropped from the baseline too.
- The page filter is the exact canonical URL Google reports (check `https://` and `www`, and the trailing slash).
- The baseline excludes every changed page.
- Note any other entry in `seo-changes.md` inside the windows.
