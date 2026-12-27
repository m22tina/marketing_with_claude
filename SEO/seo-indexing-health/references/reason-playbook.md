# Reason playbook

Google's reasons, as named in the Search Console page indexing report, what they usually mean, how to check, the fix, and when the group is fine. Page indexing report help: https://support.google.com/webmasters/answer/7440203

## Technical blocks (fix first)

| Reason | Usual cause | Check | Fix | Fine when |
|---|---|---|---|---|
| Server error (5xx) | Server overload, timeouts, crashes on one template | Fetch samples; look at server logs and Crawl stats (Settings, Crawl stats) by response | Fix the error; add capacity; cache heavy pages | Never for pages you want indexed |
| Redirect error | Redirect loops, chains too long, redirect to an invalid URL | Follow the redirect chain | One hop to the final 200 URL | Never |
| Blocked by robots.txt | A `Disallow` rule matches the URL | Test the URL against robots.txt | Remove the rule if the page should be indexed | Internal search, cart, account and infinite filter URLs |
| Blocked due to unauthorized request (401) / access forbidden (403) | Login walls, firewall or bot protection blocking Googlebot | Fetch as a normal client; check WAF rules for Googlebot | Allow verified Googlebot; make public pages public | Private or account pages |
| Blocked due to other 4xx issue | Unusual client errors (429 rate limits, 410 on live pages) | Fetch samples | Fix the status code | Removed pages returning 410 |
| Not found (404) | Deleted pages, broken internal links, typos in sitemaps | Find who links to them (URL Inspection referring URLs, a crawl) | Fix internal links; 301 to a close replacement if one exists | Pages removed on purpose with no replacement |

## Quality and duplication decisions

| Reason | Usual cause | Check | Fix | Fine when |
|---|---|---|---|---|
| Crawled, currently not indexed | Thin or near-duplicate template pages; low value compared with indexed pages | Read 5 samples per template; compare with an indexed page of the same template | Add unique content, merge pages, or noindex the template and drop it from sitemaps | Tag, archive, paginated and filter pages you don't need in search |
| Discovered, currently not indexed | Too many URLs; weak internal links; slow server | Count URLs per template; check links to them; Crawl stats response times | Link from strong pages; prune low-value URLs; speed up the server; keep sitemaps clean | New sites and new sections in their first weeks |
| Duplicate without user-selected canonical | Same content on several URLs, no canonical tag | Compare the URL with Google's chosen canonical in URL Inspection | Add a canonical tag to the preferred URL; remove the duplicates or redirect them | Parameter variants (sorting, tracking) when Google picked the right main URL |
| Duplicate, Google chose different canonical than user | Your canonical points to one URL but Google prefers another (more links, near-identical content) | Read both pages; check internal links and sitemaps point to your preferred URL | Make signals agree: canonical, internal links, sitemap and redirects all point to one URL; make the pages genuinely different if both should be indexed | Never ignore it on money pages |
| Alternate page with proper canonical tag | A page canonicalises to another URL and Google agrees | Spot-check | None | Almost always fine (AMP, print, tracking variants) |
| Soft 404 | Page returns 200 but looks empty or "not found": empty categories, out-of-stock products, thin search pages | Read samples | Add real content; or return 404 or 410; avoid redirecting many pages to the homepage | Never for real pages |
| Excluded by "noindex" tag | A noindex tag or header | Confirm it is intended; search templates for stray noindex after releases | Remove noindex where pages should be indexed | Utility, thank-you, login and internal search pages |
| Page with redirect | The URL redirects | Check internal links and sitemaps still point to the old URL | Update links and sitemaps to the final URL | Old URLs after a migration |

## Indexed with a warning

| Reason | Meaning | Fix |
|---|---|---|
| Indexed, though blocked by robots.txt | Google indexed the URL from links without reading the page | If unwanted: unblock and add noindex. If wanted: unblock so Google can read it |

## Template triage questions

For each template with many "crawled" or "discovered" URLs, answer:

1. Does each page answer a search someone makes? (Check Search Console for queries landing on indexed pages of this template.)
2. Does each page carry something the others don't (data, inventory, local detail, a unique tool result)?
3. How many pages of this template are empty or nearly empty?
4. Are the pages linked from somewhere other than the sitemap?

Three "no" answers: noindex the template, or keep only the pages that pass, and take the rest out of the sitemap. One or two: improve the template and link the best pages from hubs. Re-check the indexed share after 4 to 8 weeks.

## Indexed share targets

There is no official target. As working rules:

- Money pages: every one indexed.
- Valuable templates (products, services, integrations, locations with real content): aim for most pages indexed; under 50% means Google doesn't value the template.
- Programmatic templates: roll out in batches and only add more when the last batch is mostly indexed.
- Low-value templates: a low share is fine if they are noindexed or out of the sitemap on purpose.
