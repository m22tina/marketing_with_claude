# Verdict rubric and refresh plan for seo-content-decay

Use this after the method has flagged a page and named a likely cause.

## Verdict rubric

Two questions decide the verdict: is the page still good (quality), and why did its clicks fall (cause)? Answer both for every flagged page. Age, seasonality and lost demand explain the traffic; they never excuse a weak page.

**Step A. Rule out a broken site first.** Did a site change break it (redirect, noindex, template, removed links, a changed URL)? Then it is not decay. Fix the change; hand to `seo-traffic-drop` if several pages are affected.

**Step B. Quality.** The page is **weak** if any of these is true. Quote the part of the page that shows it.

- Facts, prices, product names, screenshots, laws or statistics are out of date or wrong.
- It is thin next to the top 3 results: it skips the main question or answers it in a line.
- It repeats another of your pages for the same reader.
- It was made for search engines, not people: stuffed keywords, filler, mass-produced or scraped text, or a page that exists only to rank.
- It doesn't do the job its main query asks for (wrong format, no answer, dead tool or download).

**Step C. Verdict.** Take the first row that fits.

| # | Situation | Verdict |
|---|---|---|
| 1 | Another page of yours serves the same reader for the same queries | MERGE into the stronger page, 301 the weaker |
| 2 | Weak, and the topic has demand (now or next season) | REFRESH. For a seasonal page, finish before the season starts |
| 3 | Weak, can't be made useful, and nothing depends on it (see Remove steps) | REMOVE: 301 to the closest relevant page, or 410 if nothing is close |
| 4 | Not weak; fell by a similar share in the same months last year | KEEP (seasonal) |
| 5 | Not weak; impressions fell about as much as clicks, position steady | KEEP (demand fell). REMOVE only if demand is gone for good and row 3's checks pass |
| 6 | Not weak; position held, impressions steady, clicks fell | KEEP; run `seo-ctr-leak` (results page takes the click) |
| 7 | Not weak, but position fell and demand is there | REFRESH: competitors moved ahead; match what today's top 3 add |
| 8 | Too early to read the traffic (page under about 6 months old, seasonality unknown) and not weak | KEEP, marked "watch" with a recheck date |

A young page, a seasonal page or a page whose demand fell can still be weak. Rows 1 to 3 come first, so it gets fixed, merged or removed now; age never earns a "wait".

Which page is "stronger" in a MERGE: the one that better matches the searcher's intent on today's results, then more external links, then more conversions, then more clicks.

## Refresh checklist

Work from what the current top 3 results do, not from a generic list.

**Before editing**
- [ ] List the page's top 10 queries in its best month and in the latest month. Which queries did it lose? Those set the scope.
- [ ] Read the top 3 results for the 2 biggest lost queries. Note format (guide, list, template, tool, video), depth, date, and sections they share that the page lacks.
- [ ] Check the page's own facts: prices, years, product names, screenshots, laws, statistics, links to dead tools.

**Edit**
- [ ] Answer the main question in the first 100 words.
- [ ] Add each section that 2 or more of the top 3 cover and the page doesn't.
- [ ] Add one thing only you can offer: your data, a real example, a template, a photo or screenshot of the real thing.
- [ ] Replace outdated facts and screenshots. Remove sections that no longer help.
- [ ] Match the format searchers now get (a table, steps, a downloadable file) when all top results use it.
- [ ] Add 2 to 3 internal links to the page from related pages, and from the page to the money page.
- [ ] Keep the URL, the main heading's topic and the page's purpose.
- [ ] Update the visible date only if the content truly changed.

**After publishing**
- [ ] Request indexing with URL Inspection in Search Console (optional; it speeds up the recrawl).
- [ ] Note the date in `seo-context.md` Notes (or the team's change log), so `seo-change-impact` can measure it.

## Merge steps

1. Pick the owner page (see above).
2. Move the weaker page's unique, still-useful parts into the owner. Don't paste it whole.
3. 301 redirect the weaker URL to the owner. Never a 302, and not to the homepage.
4. Update internal links that pointed at the weaker URL so they point at the owner directly.
5. Remove the weaker URL from the sitemap.
6. Note which external links pointed at the weaker page (Search Console, Links, Top linked pages).

## Remove steps

1. Confirm nothing depends on the page: no clicks worth keeping, no external links, no key events in 6 months, no visits from other channels (email, paid, referral, direct), not a campaign or ad destination, not used by sales or support, not cited in AI answers, nothing a visitor needs. If people still need the URL but it shouldn't be in search (a support or campaign page), keep it and noindex it instead; that is not a removal.
2. If a close page exists, 301 to it. If not, return 410 (gone).
3. Remove internal links to it and drop it from the sitemap.
4. Never noindex a page you mean to remove; noindex leaves it to be crawled and keeps a dead end for visitors.

## Priority when there's more to do than time

Score each REFRESH page, highest first:

| Factor | Points |
|---|---|
| Money page, or the page produced key events in GA4 | +3 |
| Clicks lost ≥ 3× the gate | +2 |
| Position fell from the top 3 | +2 |
| Topic changes yearly (rates, laws, "best of", statistics) | +1 |
| The fix is small (one section, screenshots, facts) | +1 |
| Seasonality unknown | −1 |

Batch the work: refreshing 5 to 10 pages in one go and measuring them together gives a clearer result than one page at a time.

## Measuring

- Wait until Google has recrawled the page (URL Inspection shows the last crawl), then 28 days.
- Compare clicks for the page's main queries, 28 days after vs 28 days before, against how the rest of the site moved (`seo-change-impact`).
- Check again at 90 days. Some refreshes recover slowly, especially after a core update.
- Track the share of pages in decay over time. A rising share means the publishing plan needs a refresh slot, not just new posts.
