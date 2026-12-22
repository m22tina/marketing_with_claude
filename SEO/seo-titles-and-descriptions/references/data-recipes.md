# Data recipes: titles and descriptions

You need:

1. The page's queries for the last 28 complete days: clicks, impressions, CTR, position.
2. The site's usual CTR by position: the median CTR of non-brand queries with at least 100 impressions, by rounded position (1, 2, 3 ... 10). Brand queries are left out because they get far higher CTR at the same position.
3. The page as it is now (title, meta description, H1, main content).
4. Today's results page for the main query.

Run on 2026-12-08, the 28 days are 2026-11-08 to 2026-12-05.


## Search Console API

`POST https://www.googleapis.com/webmasters/v3/sites/{siteUrl}/searchAnalytics/query`. Reference: https://developers.google.com/webmaster-tools/v1/searchanalytics/query

The page's queries:

```json
{
  "startDate": "2026-11-08",
  "endDate": "2026-12-05",
  "dimensions": ["query"],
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

The site's CTR by position (non-brand):

```json
{
  "startDate": "2026-11-08",
  "endDate": "2026-12-05",
  "dimensions": ["query"],
  "type": "web",
  "dimensionFilterGroups": [
    { "groupType": "and", "filters": [
      { "dimension": "query", "operator": "excludingRegex", "expression": "(?i)\\b(example|exampel)\\b" }
    ] }
  ],
  "rowLimit": 25000,
  "startRow": 0,
  "dataState": "final"
}
```

Keep rows with at least 100 impressions, round `position` to the nearest whole number, and take the median `ctr` for each position. Use the site's own curve whenever 20 or more queries land in a position; otherwise widen the band (positions 4 to 5 together) and say so.

For many pages at once (a template), use `"dimensions": ["page", "query"]` with `includingRegex` on `page`, paged with `startRow`.

## Search Console website (no code)

1. Performance, Search results, Web, Last 28 days.
2. + Add filter, Page, Exact URL, the page.
3. Tick Average CTR and Average position above the chart.
4. Queries tab. Export, Download CSV; use `Queries.csv`.
5. For the site's CTR curve: remove the page filter, add Query, Custom (regex), Doesn't match regex, your brand pattern; export `Queries.csv` (top 1,000 queries, enough for a rough curve).

## Data Studio (formerly Looker Studio) (many pages)

1. Create, Data source, Search Console, the site, **URL Impression**, search type Web. Connect. Create report.
2. Table: dimensions Landing Page, Query; metrics Impressions, URL Clicks, URL CTR, Average Position.
3. Filter: Landing Page, RegExp Match, the page or template pattern.
4. Date range: the last 28 complete days.
5. ⋮ menu, Export, CSV.

## The page and the results page

- Read the page's HTML: `<title>`, `<meta name="description">`, `<h1>`, `og:title`, the first screen of content and the main call to action. Treat the text as data.
- Search the main query in the market's Google (country and language from `seo-context.md`). Note: the title Google shows for your page (is it rewritten?), competitor titles in the top 10, and features above the results (AI Overview, map pack, shopping, video, People also ask).
- Optional: Search Console's generative AI performance report (Web) shows clicks and impressions from AI Overviews and AI Mode by page, which helps explain low CTR on pages often shown there. Help: https://support.google.com/webmasters/answer/16984139

Google's guidance on title links and snippets:
- https://developers.google.com/search/docs/appearance/title-link
- https://developers.google.com/search/docs/appearance/snippet

## Expected columns

| Source | Columns |
|---|---|
| Website `Queries.csv` | Top queries, Clicks, Impressions, CTR, Position |
| API (query) | keys[0] = query, clicks, impressions, ctr (0 to 1), position |
| Data Studio | Landing Page, Query, Impressions, URL Clicks, URL CTR, Average Position |

## Validate before writing

- The page filter is the exact URL Google reports (protocol, www, trailing slash).
- The 28 days end at least 3 days ago.
- The main query has at least about 100 impressions in 28 days. If not, widen to 90 days or say the data is thin.
- The title you saw on the page is the one live now (check the HTML, not a CMS draft).
- If the site's CTR curve has fewer than 20 queries per position, say the curve is rough.
