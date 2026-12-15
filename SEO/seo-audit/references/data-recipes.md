# SEO audit: data recipes

Exact steps for each data path. Use the first one the user has; say which checks the others would have added.

## 1. Live site (always)

How to fetch, sample and probe the live site is in `how-to-fetch.md`. Everything below adds Google's, Bing's and real visitors' view on top.


## 3. Search Console API

**URL Inspection** (one URL per call). Quota: 2,000 calls a day and 600 a minute per property.

`POST https://searchconsole.googleapis.com/v1/urlInspection/index:inspect`
```json
{ "inspectionUrl": "https://example.com/pricing", "siteUrl": "sc-domain:example.com", "languageCode": "en-US" }
```
Read `inspectionResult.indexStatusResult`: `verdict`, `coverageState`, `robotsTxtState`, `indexingState`, `pageFetchState`, `googleCanonical`, `userCanonical`, `lastCrawlTime`, `crawledAs`, `sitemap`, `referringUrls`. `siteUrl` must match the property exactly (`sc-domain:` for domain properties, the full prefix with trailing slash for URL-prefix properties).

**Pages with impressions** (`searchanalytics.query`)

`POST https://www.googleapis.com/webmasters/v3/sites/sc-domain%3Aexample.com/searchAnalytics/query`
```json
{
  "startDate": "2026-09-01",
  "endDate": "2026-11-30",
  "dimensions": ["page"],
  "type": "web",
  "dimensionFilterGroups": [
    { "groupType": "and", "filters": [ { "dimension": "page", "operator": "contains", "expression": "/pricing" } ] }
  ],
  "rowLimit": 25000,
  "startRow": 0,
  "dataState": "final"
}
```
Drop the filter group to get every page. If 25,000 rows come back, repeat with `startRow: 25000`, and so on, until fewer rows return. `dataState: "final"` leaves out the last 2 to 3 days that are still filling in.

Docs: https://developers.google.com/webmaster-tools/v1/urlInspection.index/inspect and https://developers.google.com/webmaster-tools/v1/searchanalytics/query

## 4. Search Console website (no code)

| Report | Where | What to take |
|---|---|---|
| Manual actions and security | Security & manual actions | Anything listed. Screenshot it |
| Page indexing | Indexing, Pages | Indexed and not-indexed totals; each reason with its count. Switch the top filter from "All known pages" to "All submitted pages" to see only sitemap URLs |
| Example URLs per reason | Click a reason, then Export (top right) | Up to 1,000 example URLs with last crawl date |
| Crawl stats | Settings, Crawl stats, Open report | Host status (robots.txt fetch, DNS, server connectivity); By response (share of 5xx, 4xx, 3xx); average response time |
| Core Web Vitals | Experience, Core Web Vitals, Open report (mobile and desktop) | Poor and needs-improvement URL groups and their example URLs |
| URL Inspection | Search bar at the top, paste a URL | Indexing state, Google-selected canonical, user-declared canonical, last crawl; Test live URL, View tested page, HTML and Screenshot for the render check |
| Sitemaps | Indexing, Sitemaps | Each submitted sitemap's status, discovered URLs and last read date |

Validation:
- An export of a reason is capped at 1,000 URLs. If the reason's total on screen is higher, say the list is a sample.
- Page indexing totals lag by a few days. Note the "Last updated" date shown above the chart.
- Core Web Vitals only lists URLs with enough real-user visits; an empty report on a small site means "not enough data", not "passed".

## 5. Speed without Search Console (free)

Both APIs below are free. Get a key in Google Cloud (enable "PageSpeed Insights API" and "Chrome UX Report API") and add `key=`; without a key PageSpeed Insights allows only a few calls before it returns 429.

**CrUX API** (real-user data only; fastest, one call per origin or URL and device):

`POST https://chromeuxreport.googleapis.com/v1/records:queryRecord?key=KEY`
```json
{ "origin": "https://example.com", "formFactor": "PHONE" }
```
Use `"url": "https://example.com/pricing"` instead of `origin` for one page, and `"formFactor": "DESKTOP"` for desktop. Read `record.metrics.largest_contentful_paint`, `interaction_to_next_paint` and `cumulative_layout_shift`: `percentiles.p75` is the value to judge (LCP and INP in milliseconds; CLS comes as a string such as `"0.05"`), `histogram` gives the good, needs-improvement and poor shares. `record.collectionPeriod` gives the 28-day window. A 404 `NOT_FOUND` answer means not enough real visits: "not measured", never "failed". For a trend over the last 25 weeks, send the same body to `records:queryHistoryRecord`.

**PageSpeed Insights API** (real-user data plus a lab test that shows the cause):

`GET https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=https%3A%2F%2Fexample.com%2Fpricing&strategy=mobile&category=performance&key=KEY`

Read `loadingExperience.metrics` (this URL's real-user data) and `originLoadingExperience.metrics` (the whole site): `LARGEST_CONTENTFUL_PAINT_MS`, `INTERACTION_TO_NEXT_PAINT`, `CUMULATIVE_LAYOUT_SHIFT_SCORE` (divide by 100), each with `percentile` (the 75th) and `category` (`FAST`, `AVERAGE`, `SLOW`). If `loadingExperience` is missing, or has `origin_fallback: true`, the page has too few visits of its own and the numbers are the site's. `lighthouseResult` is a lab test on one simulated slow phone: use it to find the cause (the LCP element and its phases, large scripts, layout-shift culprits), never as the Core Web Vitals result. A single lab run varies by 10 to 20 percent; don't compare two runs as a change.

**No code:** run https://pagespeed.web.dev on each money page and use only the "Discover what your real users are experiencing" section. If it says there isn't enough data, report speed as not measured.

Order of preference for field data: Search Console's Core Web Vitals report (groups of URLs), then the CrUX API, then PageSpeed Insights. All three come from the same Chrome data, so don't add them up or present them as separate evidence.

## 6. AI referrals and AI reports

- **GA4** (Reports, Acquisition, Traffic acquisition; dimension Session source): sessions from `chatgpt.com`, `perplexity.ai`, `gemini.google.com`, `copilot.microsoft.com`, `claude.ai` and `utm_source=chatgpt.com`.
- **Search Console**, Performance, Generative AI (AI Overviews and AI Mode together): impressions, clicks and pages. There is no API for it yet, so read it in the website.
- **Bing Webmaster Tools**, AI Performance: citations, cited pages and the grounding queries behind them.
- **AI crawler visits**: Cloudflare AI Crawl Control, or server logs filtered by user agent and verified by IP.

## 7. Bing Webmaster Tools

Site Scan (Bing's own crawl audit), URL Inspection, and Search Performance. Useful when Google data is missing and for Copilot. Add the site with a Search Console import in a minute.

## 8. Recording the evidence

For every finding keep: the URL, what you saw (the exact header, tag or rule), where you saw it (raw HTML, rendered page, header, Search Console report), and the date. The output's Evidence column is built from these.
