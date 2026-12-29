# AI search visibility: data recipes

Exact steps for each data path. Use what the user has, and list what the others would have added under "Not measured".

## 1. Live checks (always, free)

- `/robots.txt`: read every group; build the access table with `references/bot-reference.md`.
- `/llms.txt`: skip it. Its presence or absence changes nothing in AI answers, so it never goes in the findings.
- 10 key pages (money pages, the top 3 guides, pricing, comparisons, about): read the raw HTML (`curl -sL`, no JavaScript) and the rendered page. Record for the quotability table: the first 3 sentences, headings, tables and lists, author, updated date, sources for statistics, the key facts (prices, plan names, years, numbers), and the word count of each version. Raw words ÷ rendered words: 80% or more passes, 50 to 80% (or the price or answer only after rendering) needs work, under 50% or an empty app shell fails. Also note any `nosnippet`, `max-snippet`, `noindex` or `bingbot` `ai-grounding` meta tags and `X-Robots-Tag` headers.
- **Facts agree**: list the facts that appear on several pages (prices, plan limits, years in business, customer counts, locations) and check every page states the same value.

**Bot probes.** Fetch the homepage and 3 key pages with each user agent below, one after another, 1 to 2 seconds apart, and compare status code, body size and word count with the browser fetch:

```bash
for ua in "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36" \
  "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot" \
  "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; ChatGPT-User/1.0; +https://openai.com/bot" \
  "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; Claude-SearchBot/1.0; +https://www.anthropic.com" \
  "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; Claude-User/1.0; +https://www.anthropic.com" \
  "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot" \
  "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36; compatible; Perplexity-User/1.0; +https://perplexity.ai/perplexity-user" \
  "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm) Chrome/131.0 Safari/537.36"; do
  curl -s -o /tmp/probe.html -w "%{http_code} %{size_download}  $ua\n" -A "$ua" "https://example.com/pricing"; sleep 2
done
```

The strings follow each operator's published pattern; check the operator's bot page for the current version. Reading the results:
- Same 200 and about the same size as the browser: open.
- 403, 429 or 503, a "Just a moment..." or "Access denied" page, or a `cf-mitigated` header: blocked at the firewall for that user agent.
- 402 with a `crawler-price` header: pay-per-crawl is on (a business choice).
- The browser control is refused too (common from cloud machines): inconclusive. Say so; don't report a block.

A borrowed user agent tests the firewall's user-agent rules, not the real bot: firewalls check real bots by IP address, so a 200 doesn't prove the real bot gets in. Confirm with bot visit data or logs when you have them.


## 3. Search Console website: Generative AI report

Performance, Search results, then the Generative AI view (listed under Performance). Available to all sites since 31 August 2026; it doesn't show for sites without enough data. Google hasn't announced an API for it; use the website export.

Also open Settings, the "Search generative AI" control: include (the default for a standalone property), exclude, or inherit (a property under a parent property follows the parent; this is the default there). Exclude removes the property from AI Overviews, AI Mode and Discover's AI features, usually within a few days. It works per property.
- Metrics: clicks, impressions and CTR from AI Overviews and AI Mode. These clicks are also inside the normal Web totals, so don't add the two together.
- Dimensions: Pages, Countries, Devices, Dates. There is no query dimension.
- Export (top right) downloads chart and table; `~` and `-` values become zeros.
- The 1,000-row table limit applies.

Then compare with the normal Performance report, Pages tab, same dates: a page whose AI impressions rise while its clicks fall is worth a closer look in `seo-ctr-leak`. There is no AI CTR to compare.

## 4. Bing Webmaster Tools: AI Performance

Sign in, pick the site, AI Performance. Record total citations, average cited pages per day, the top cited pages and the grounding queries shown. Grounding queries are a sample. The report covers Microsoft Copilot, AI summaries in Bing and some partner experiences.

## 5. GA4

**Website:** Reports, Acquisition, Traffic acquisition. Primary dimension Session source. Add filter: Session source, partially matches regex:
```
chatgpt|openai|perplexity|claude|gemini|copilot|you\.com|poe\.com|meta\.ai|deepseek|grok|mistral
```
Add the secondary dimension "Landing page + query string". Export with Share this report, Download file, CSV. Expected columns: Session source, Landing page + query string, Sessions, Key events. If your GA4 only offers "matches regex" (a full match), wrap the pattern as `.*(chatgpt|openai|...).*`.

**Data API:**

`POST https://analyticsdata.googleapis.com/v1beta/properties/PROPERTY_ID:runReport`
```json
{
  "dateRanges": [{ "startDate": "2026-09-01", "endDate": "2026-11-30" }],
  "dimensions": [{ "name": "sessionSource" }, { "name": "landingPagePlusQueryString" }],
  "metrics": [{ "name": "sessions" }, { "name": "keyEvents" }],
  "dimensionFilter": {
    "filter": {
      "fieldName": "sessionSource",
      "stringFilter": { "matchType": "PARTIAL_REGEXP", "value": "chatgpt|openai|perplexity|claude|gemini|copilot|you\\.com|poe\\.com|meta\\.ai|deepseek|grok|mistral", "caseSensitive": false }
    }
  },
  "limit": 10000
}
```
Docs: https://developers.google.com/analytics/devguides/reporting/data/v1/rest/v1beta/properties/runReport

Clicks from Google AI Overviews and AI Mode arrive as `google / organic` and can't be split out here; use section 3 for them.

## 6. Server or CDN logs

Filter requests where the user agent contains any token from `references/bot-reference.md`. For each bot, count requests per day, per path and per status code over the last 30 days. User agents can be faked; where the CDN marks verified bots, prefer those counts.

## 7. Prompt check (free, by hand)

Write the 10 questions from `seo-context.md` before searching, and don't change the wording once you start: 3 category ("best X for Y", no brand or competitor named), 3 competitor ("what are the best alternatives to [competitor]?", one real, comparable competitor each), 2 cost or how-to, 2 brand ("is [brand] good for Y?"). One question, one intent, under about 18 words, in the words a buyer would use in that market's language. If a question would only make sense to someone who already knows the answer is the site, rewrite it.

Run each in a fresh, signed-out session where possible. Record one row per question and place:

| Field | Record |
|---|---|
| Question | The exact words |
| Where | Google (AI Overview), Google AI Mode, ChatGPT, Perplexity, Copilot |
| Date and country | One row per run |
| Status | Answered / AI Overview not triggered / failed |
| Mentioned? | The brand is named in the answer |
| Recommended? | Named as a good choice, and in which position |
| Cited? | A link to the site (which page) |
| Accurate? | For brand questions: is what it says about the brand right? Note anything wrong |
| Competitors present | Which |
| Third-party pages cited | Which (review sites, lists, forums, directories) |

Count only answered rows: "mentioned in 4 of 9 answers (1 AI Overview not triggered)". A failed run or a missing AI Overview is not a "no". Answers vary between runs, so rerun a question (another day or another session) before a single result decides a fix, and never compare runs with different wording as a trend.

## 8. Validating

- Bot data covers at least 28 days; a site that connected tracking last week can't show "never visited".
- AI referrals are a floor (missing referrers show as direct). Say so next to the number.
- Search Console Generative AI and Bing AI Performance count different things (impressions vs citations). Don't add them together.
