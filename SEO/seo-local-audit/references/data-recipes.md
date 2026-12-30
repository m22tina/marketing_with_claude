# Local SEO audit: data recipes

Exact steps for each data path. Use the first one the user has, and say which checks the others would have added.

## 1. Google results and profiles (always)

**Search list.** For each of the top 3 services and the main 2 towns:
- `[service] [town]`, e.g. `boiler repair riverton`
- `[service] near me`, searched as if from the town centre
- one high-value variant if the business has one, e.g. `emergency plumber riverton`

**How to search.** Free options, best first:
1. Ask the owner (or anyone in the town) to search on a phone in a private window, standing in the town centre, and send screenshots of the map block.
2. Open Google Maps in a browser, move the map to the town, and search `[service]`; the list ranks businesses for that map view. Record the first 20.
3. A search tool that lets you set the country and location.

A plain web search from the agent's machine is located wherever that machine is, so its "near me" results are for the wrong place; use it only for `[service] [town]`. Record the location used. Results change street by street, so each row is one sample. Paid grid rank trackers repeat this from many points; they're optional.

**Record for each search:**

| Field | Where it shows |
|---|---|
| The 3-pack businesses, in order | The map block above the organic results |
| Each one's primary category | Under the business name on its profile |
| Review count and rating | Beside the name |
| Storefront or service area | An address shown, or only an area |
| Top 5 organic results | Below the map block; note directories and national chains |

**The business's own profile.** Search its exact name plus town. Record: name as shown, primary category, address or area, hours, phone, website link (and its UTM tags if any), number of photos and the newest photo's age, latest post date, review count, rating, the date of the 5 most recent reviews, and the share of reviews with an owner reply (from the most recent 20).

**Leaders' pace.** For each 3-pack leader, sort reviews by newest and count the reviews from the last 90 days.

**Directory listings (citations), free.** Search Google for the phone number in quotes in each format people write it (`"01632 960123"`, `"+44 1632 960123"`), then `"[business name]" [town]`. Open the first 20 results and record name, address, phone and website as each listing shows them. Repeat with any old phone number or address. Check the top 5 to 10 directories for the country and trade by name if they didn't come up. Paid listing tools do this faster; they're optional.

**The owner's view** (their login): open the profile from Google Search or Maps while signed in, or business.google.com. Record verification status, primary and secondary categories, services, any edits Google has suggested or made, and Performance for the last 6 months (calls, direction requests, website clicks, searches). Search Maps for the business name to spot a second profile for the same place.


## 3. Search Console API

`POST https://www.googleapis.com/webmasters/v3/sites/sc-domain%3Aexample.com/searchAnalytics/query`
```json
{
  "startDate": "2026-09-01",
  "endDate": "2026-11-30",
  "dimensions": ["query", "page"],
  "type": "web",
  "dimensionFilterGroups": [
    { "groupType": "and", "filters": [ { "dimension": "query", "operator": "includingRegex", "expression": "riverton|millbrook|near me" } ] }
  ],
  "rowLimit": 25000,
  "startRow": 0,
  "dataState": "final"
}
```
Page through with `startRow: 25000` and so on until fewer than 25,000 rows return. The regex uses RE2 syntax. Docs: https://developers.google.com/webmaster-tools/v1/searchanalytics/query

## 4. GA4 Data API

`POST https://analyticsdata.googleapis.com/v1beta/properties/PROPERTY_ID:runReport`
```json
{
  "dateRanges": [{ "startDate": "2026-09-01", "endDate": "2026-11-30" }],
  "dimensions": [{ "name": "landingPagePlusQueryString" }, { "name": "sessionSource" }],
  "metrics": [{ "name": "sessions" }, { "name": "keyEvents" }],
  "dimensionFilter": { "filter": { "fieldName": "sessionDefaultChannelGroup", "stringFilter": { "matchType": "EXACT", "value": "Organic Search" } } },
  "limit": 10000
}
```
If the profile's website link carries `utm_source=google&utm_medium=organic&utm_campaign=gbp`, visits from the profile show with campaign `gbp`; add `{ "name": "sessionCampaignName" }` to split them from other Google visits. Docs: https://developers.google.com/analytics/devguides/reporting/data/v1/rest/v1beta/properties/runReport

## 5. No-code exports

**Search Console website (local queries):** Performance, Search results. Add filter, Query, Custom (regex), enter `riverton|millbrook|near me`. Date range: last 3 months, or Compare with the same period last year for seasonal trades. Queries tab, then Export (top right), CSV. Then remove the query filter, add a Page filter containing `/areas/`, open the Pages tab and export again.

Expected columns: `Top queries` (or `Top pages`), `Clicks`, `Impressions`, `CTR`, `Position`. The website shows at most 1,000 rows per table. If a table has exactly 1,000 rows, narrow the filter (one town at a time) or use the API or Data Studio (formerly Looker Studio).

**Data Studio (for more than 1,000 rows):** Create, Data source, Search Console, pick the site, "URL Impression" table, search type Web, Connect, Create report. Add a Table chart with dimensions Landing Page and Query and metrics Url Clicks and Impressions. Add a filter on Query matching your town regex. Export CSV from the table's ⋮ menu.

**GA4 website:** Reports, Engagement, Landing page. Add filter: Session default channel group exactly matches Organic Search. Set rows per page to the largest option, then Share this report, Download file, CSV. Expected columns: Landing page, Sessions, Key events (and Total revenue if set up). Check the row count against the table's total.

**Business Profile performance (owner login):** Business Profile Manager, tick the profiles, Actions, Insights, pick the timeframe, Download Report. Columns include views on Search and Maps, calls, direction requests and website clicks per profile. The searches metric (terms people used) updates at the start of each month and can take up to 5 days to appear. Performance includes interactions from ads as well as organic results.

## 6. Validating what you got

- The date range covers at least 3 months, or 12 months plus the same months last year for seasonal trades.
- Search Console's last 2 to 3 days are incomplete; end ranges 3 days ago.
- Town regex catches misspellings and postcodes customers use (for example `riverton|riverston|rv1`).
- Branded searches (the business name) are kept apart; they show how well known the business is, not local SEO reach.
- Business Profile numbers and website numbers are never added together; a call from the profile and a visit to the site are different actions.
