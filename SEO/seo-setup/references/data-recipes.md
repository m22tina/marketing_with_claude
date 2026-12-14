# Data recipes for seo-setup

How to confirm each data path works and covers what the other skills need. Run only the section for the path the user picked.

Dates: Search Console runs 2 to 3 days behind. "Last complete day" means today minus 3 days. All Search Console dates are Pacific Time.


## Path A: Your own Google data

### Search Console access

1. Find the property. In the Search Console website, open the property picker. `sc-domain:example.com` is a Domain property (all subdomains and both protocols). `https://www.example.com/` is a URL-prefix property (that host and protocol only).
2. Check how far back data goes: Performance, Search results, Date, "Last 16 months", then the Dates tab. Note the first date with impressions.
3. Check the brand filter: in Performance, open "+ Add filter". If a branded or non-branded query option is offered, the property is eligible. Note it.

With the API, one request confirms access and coverage (`POST https://www.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query`, where `siteUrl` is URL-encoded, for example `sc-domain%3Aexample.com`):

```json
{
  "startDate": "2025-08-05",
  "endDate": "2026-12-05",
  "dimensions": ["date"],
  "type": "web",
  "dataState": "final",
  "rowLimit": 25000,
  "startRow": 0
}
```

The response has one row per day with `keys` (the date), `clicks`, `impressions`, `ctr` and `position`. Days without data are left out. The first row's date is the earliest data. Fewer than about 480 rows means less than 16 months of history.

To test brand classification on the API (eligible properties only, data from 21 February 2026), add a filter group. It can't be combined with a `query` filter in the same request:

```json
"dimensionFilterGroups": [
  { "groupType": "and", "filters": [ { "dimension": "brandedClassification", "operator": "equals", "expression": "NON_BRANDED" } ] }
]
```

Reference: https://developers.google.com/webmaster-tools/v1/searchanalytics/query

### GA4 access

1. In GA4, Admin, Data display, Key events: list the key events. Record them in `Key events`.
2. Reports, Engagement, Landing page. Add a filter: Session default channel group exactly matches "Organic Search". If rows show sessions and key events, the data works.

With the GA4 Data API (`POST https://analyticsdata.googleapis.com/v1beta/properties/{propertyId}:runReport`):

```json
{
  "dateRanges": [ { "startDate": "28daysAgo", "endDate": "yesterday" } ],
  "dimensions": [ { "name": "landingPage" } ],
  "metrics": [ { "name": "sessions" }, { "name": "keyEvents" }, { "name": "totalRevenue" } ],
  "dimensionFilter": {
    "filter": { "fieldName": "sessionDefaultChannelGroup", "stringFilter": { "matchType": "EXACT", "value": "Organic Search" } }
  },
  "orderBys": [ { "metric": { "metricName": "sessions" }, "desc": true } ],
  "limit": 1000
}
```

Returns `rows` with `dimensionValues` (the landing page path) and `metricValues` in the order requested. If `keyEvents` is 0 everywhere, key events are not set up or not firing.

Reference: https://developers.google.com/analytics/devguides/reporting/data/v1/rest/v1beta/properties/runReport

### Exports, no code

Two ways to get Search Console data as CSV:

**Search Console website** (small sites, under 1,000 rows per table):
1. Performance, Search results. Search type: Web. Date: the range the skill asks for.
2. Export (top right), Download CSV. You get a zip with one CSV per tab (Queries, Pages, Countries, Devices, Search appearance, Dates) plus a Filters file that records what was applied.
3. Each table stops at 1,000 rows. The Queries tab has no page column.

**Data Studio** (formerly Looker Studio; any size, query and page together):
1. Create, Data source, Search Console connector, pick the site, table "URL Impression", search type Web, Connect.
2. Create report. Add a Table chart. Dimensions and metrics depend on the skill (each skill lists them). Set the date range on the chart.
3. On the table's ⋮ menu, Export, CSV.
4. The menu wording may differ slightly in the redesigned app; the connector and table names are the same. It reads through the same API, so very large sites can still hit Google's daily row cap.

GA4 export: in the Landing page report with the organic filter, use Share this report, Download file, CSV.

## Path B: No data

Record `Data: C none`. Confirm you can read the live site (homepage loads, robots.txt readable). Note that every skill will skip its numeric checks and say so.

## Validate any file the user gives you

| Check | How | If it fails |
|---|---|---|
| Date range | Read the Filters file or the min and max of the Date column | Ask for the right range; don't stretch a short file |
| Search type | Filters file says Web | Re-export with Web |
| Row count | Exactly 1,000 rows means the table was cut off | Use Data Studio or the API |
| Columns | Match what the skill lists | Ask for the missing column |
| Totals | Page table clicks close to the chart total; query table lower | A lower query total is normal: Google leaves out rare (anonymised) queries |
| Brand | Filters file shows no brand filter unless intended | Note it in the data line |

Record the earliest date and any gaps in `Data coverage`.
