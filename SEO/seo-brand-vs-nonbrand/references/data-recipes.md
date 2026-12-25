# Data recipes: brand vs non-brand

You need, for each complete calendar month in the last 16 months:

- clicks (and impressions) for brand queries,
- clicks (and impressions) for non-brand queries,
- the site's total clicks with no query filter (to compute hidden queries),
- the top non-brand queries for the latest month and the same month last year.

Hidden clicks for a month = total clicks − brand clicks − non-brand clicks.


## Search Console API

Endpoint: `POST https://www.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query`. Reference: https://developers.google.com/webmaster-tools/v1/searchanalytics/query

Filtering on `query` returns daily totals of matching queries only, which leaves anonymised queries out automatically. Three requests, same dates.

Brand:

```json
{
  "startDate": "2025-09-01",
  "endDate": "2026-11-30",
  "dimensions": ["date"],
  "type": "web",
  "dimensionFilterGroups": [
    { "groupType": "and", "filters": [
      { "dimension": "query", "operator": "includingRegex", "expression": "(?i)\\b(example|exampel|example\\s?app)\\b" }
    ] }
  ],
  "rowLimit": 25000,
  "startRow": 0,
  "dataState": "final"
}
```

Non-brand: the same body with `"operator": "excludingRegex"`.

Total: the same body with no `dimensionFilterGroups`.

Sum the daily rows by month. Search Console keeps about 16 months, so on 8 December 2026 the first complete month is September 2025: 15 complete months, with year-over-year for September to November 2026. That is about 455 daily rows, well under one page.

Google's own split (cross-check, from 21 February 2026, eligible properties only):

```json
{
  "startDate": "2026-11-01",
  "endDate": "2026-11-30",
  "dimensions": ["date"],
  "type": "web",
  "dimensionFilterGroups": [
    { "groupType": "and", "filters": [
      { "dimension": "brandedClassification", "operator": "equals", "expression": "NON_BRANDED" }
    ] }
  ],
  "rowLimit": 25000,
  "dataState": "final"
}
```

`brandedClassification` only supports `equals` with `BRANDED` or `NON_BRANDED`, and can't be combined with a `query` filter in the same request. Google changed the classification on 5 December 2026, so don't compare its numbers across that date.

To test your pattern, pull all queries for the latest month (`"dimensions": ["query"]`, page with `startRow` in steps of 25,000) and run the pattern over them locally.

## Export from the Search Console website

1. Performance, Search results. Search type Web. Date: Last 16 months.
2. Brand: + Add filter, Query, Custom (regex), Matches regex, `(?i)\b(example|exampel|example\s?app)\b`. If the property shows Google's Branded / Non-branded query filter, you can use it for months from 21 February 2026 instead, but keep the regex for the trend.
3. Export, Download CSV. Use `Dates.csv` (one row per day; 16 months fits under 1,000 rows). `Queries.csv` holds only the top 1,000 queries.
4. Change the filter to "Doesn't match regex" with the same pattern, export again.
5. Remove the filter, export again for the total.
6. Sum each `Dates.csv` by month.

## Data Studio (formerly Looker Studio)

1. Create, Data source, Search Console, the site, table **Site Impression**, search type Web. Connect.
2. Add a field: `Brand group` = `CASE WHEN REGEXP_MATCH(Query, "(?i).*\\b(example|exampel|example\\s?app)\\b.*") THEN "Brand" ELSE "Non-brand" END`. Data Studio's REGEXP_MATCH must match the whole text, hence `.*` at both ends.
3. Create report, Table. Dimensions: Date (set its type to Year Month), Brand group. Metric: Clicks (add Impressions if needed).
4. Date range: the last 16 complete months.
5. If a row with an empty Query appears, those are hidden queries; keep them as their own group rather than calling them non-brand.
6. ⋮ menu on the table, Export, CSV.

## Expected columns

| Source | Columns |
|---|---|
| Website `Dates.csv` | Date, Clicks, Impressions, CTR, Position |
| API (date) | keys[0] = date (YYYY-MM-DD), clicks, impressions, ctr, position |
| Data Studio | Date (Year Month), Brand group, Clicks, Impressions |

## Validate before analysing

- Each export's filter is right: open `Filters.csv` and check the regex and its direction (matches or doesn't match).
- Brand + non-brand ≤ total for every month. If brand + non-brand is greater, a filter was applied twice or the windows differ.
- Months are complete: first and last month start on day 1 and end on the month's last day, and the last month ended at least 3 days ago.
- The same search type and country filter on all three files.
- If brand + non-brand equals the total exactly, the query filter was probably not applied: anonymised queries almost always leave a gap.
