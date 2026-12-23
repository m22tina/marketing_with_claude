# Fix playbook for seo-cannibalization

Step-by-step for each fix, what to check before, and how to tell it worked.

## Choose the fix

| Situation | Fix |
|---|---|
| Same intent, the weaker page adds little | MERGE + 301 |
| Same topic, but the weaker page could own a different query that has demand | RETARGET |
| Both pages are needed (a city page and a service page, a guide and a product page) | RELINK |
| Near-duplicates that must both exist (filters, sort orders, print or tracking-parameter versions) | CANONICAL |
| The wrong kind of page ranks for a buying search | Wrong page ranks: link and strengthen |
| Different intents on today's results | Sharpen both; no merge |

## MERGE + 301

Before:
- [ ] Today's results show one intent for the query.
- [ ] You know which page owns it (intent, then links and conversions, then clicks).
- [ ] You listed the weaker page's external links (Search Console, Links, Top linked pages) and its other queries with clicks.

Do:
1. Copy into the owner only what is unique and still useful: a section, an example, data, a table. Rewrite it to fit; don't paste the whole page.
2. Check the weaker page's other queries. If one of them has real clicks and the owner doesn't cover it, add a short section for it.
3. Add a 301 redirect from the weaker URL to the owner URL. Not a 302, not a meta refresh, not a JavaScript redirect.
4. Update every internal link that points at the weaker URL to point at the owner. Redirects work, but direct links are cleaner and faster to crawl.
5. Remove the weaker URL from the XML sitemap.
6. Keep the redirect in place permanently.

Don't:
- Redirect to the homepage or a category "nearby".
- Redirect several unrelated pages into one.
- Change the owner's URL at the same time.

## RETARGET

Use when the weaker page can own a different, real query.

1. Pick the new query from the weaker page's own query list (something it already gets impressions for) or from "People also ask" on the shared query.
2. Rewrite the title, H1 and first paragraph around the new query.
3. Cut or shorten the sections that answer the shared query, and link to the owner there with the shared query's words.
4. Keep the URL unless it names the old query exactly and the change is worth a redirect (usually it isn't).

Example: a page "Boiler losing pressure: causes and how to repressurise" becomes "Why is my boiler losing pressure? 6 causes", with a two-line summary of repressurising linking to the how-to page.

## RELINK

Use when both pages stay and one should clearly lead for the query.

1. On the non-owner page, link to the owner with the query's words (or a close variant) as link text, near the first mention.
2. Change internal links across the site that use the query's words as link text so they point at the owner only.
3. Reduce the non-owner's coverage of the query to a short mention; keep its own focus.
4. Don't remove the non-owner from navigation if people need it.

Finding links that use the query's words: search `site:example.com "boiler repair"` and open the pages; or use a crawler's anchor-text report if you have one.

## CANONICAL

Use for near-duplicates that must stay reachable.

1. Add `<link rel="canonical" href="<owner URL>">` to the duplicate's `<head>`. Make sure the owner has a self-referencing canonical.
2. Internal links should point to the canonical URL, not the duplicate.
3. Keep both pages' content near-identical. If the pages are really different, Google may ignore the canonical; use RELINK or RETARGET instead.
4. For tracking parameters, also fix the source: use the clean URL in the Business Profile, emails and ads where you can.

## Wrong page ranks

Use when a blog post, glossary entry or city page outranks the page that should win a buying search.

1. From the ranking page, link to the right page near the top, with the query's words.
2. Strengthen the right page for the query: its title and H1 say the query plainly; the first screen shows what a buyer needs (price or price range, area served, how to start).
3. Add 2 to 3 more internal links to the right page from related pages.
4. Don't de-optimise the ranking page aggressively; it may hold other useful queries.

## Mixed intent: sharpen both

1. Decide which intent each page serves (for example, "installers" and "cost").
2. Make each page's title, H1 and intro say its intent clearly.
3. Link them to each other once, with each other's query words.
4. Re-check the results page in 4 to 6 weeks; if Google settles on one kind of result, revisit.

## Measuring

- Wait for Google to recrawl the changed pages (URL Inspection shows the date), then 28 days.
- For each query: fewer swaps (ideally the owner leads every day), a better position for the owner, and more total clicks than before.
- For merges: the old URL's impressions move to the owner within a few weeks. If the owner's total for the query is lower after 8 weeks, check the redirect and internal links first.
- Run `seo-change-impact` to compare against how the rest of the site moved.
