# Worked example: indexing health

A made-up site: example.com sells project-management software. From `seo-context.md`: money pages `/pricing`, `/pricing/enterprise`, `/signup`, `/solutions/*`; templates `/blog/*`, `/blog/tag/*`, `/templates/*`, `/integrations/*` (generated pages for pairs of apps, such as `/integrations/app-a-app-b`). `seo-changes.md` says 1,400 new integration pair pages went live on 12 November 2026.

Data: Search Console page indexing report, exported 8 December 2026 (report date 5 December). Last month's export (8 November) was saved.

## Input: report totals

Indexed 1,840. Not indexed 6,320.

| Reason | URLs | Exported examples |
|---|---|---|
| Discovered, currently not indexed | 2,900 | 1,000 (sample) |
| Crawled, currently not indexed | 2,150 | 1,000 (sample) |
| Excluded by "noindex" tag | 640 | 640 |
| Page with redirect | 410 | 410 |
| Not found (404) | 110 | 110 |
| Duplicate, Google chose different canonical than user | 95 | 95 |
| Soft 404 | 15 | 15 |

Two reasons have more URLs than the 1,000-row export, so their template split was scaled from the sample, then checked with Search Console's sitemap filter (one sitemap per template).

## Step 1: group by template

| Template | Indexed | Crawled, not indexed | Discovered, not indexed | Other reasons | Indexed share |
|---|---|---|---|---|---|
| /integrations/* | 260 | 1,240 | 2,300 | Soft 404: 15 | 260 ÷ 3,815 = 6.8% |
| /templates/* | 410 | 220 | 0 | Duplicate, Google chose different canonical: 94 | 410 ÷ 724 = 56.6% |
| /blog/* (posts) | 520 | 80 | 0 | Page with redirect: 410 (old slugs) | 520 ÷ 600 = 86.7% (redirects left out) |
| /blog/tag/* | 30 | 610 | 0 | | 30 ÷ 640 = 4.7% |
| /blog/page/* | 15 | 0 | 400 | | 3.6% |
| /app/* | 0 | 0 | 0 | noindex: 600 | 0% (intended) |
| /thank-you, /signup/success | 0 | 0 | 0 | noindex: 39 | intended |
| Other (home, money pages, features, glossary) | 605 | 0 | 200 | 404: 110 | |

Check: indexed 260 + 410 + 520 + 30 + 15 + 605 = 1,840; crawled 1,240 + 610 + 220 + 80 = 2,150 crawled; 2,300 + 400 + 200 = 2,900 discovered; 600 + 39 + 1 (see money pages) = 640 noindex.

## Step 2: money pages one by one (URL Inspection API, 14 URLs)

- `/pricing`, `/signup`, 11 of 12 `/solutions/*` pages: indexed, canonical to themselves, in the sitemap.
- `/pricing/enterprise`: "Excluded by 'noindex' tag". Indexed on 8 November, noindexed since a release on 26 November.
- `/solutions/agencies`: "Duplicate, Google chose different canonical than user". Google chose `/solutions/marketing-teams`; the two pages share most of their text.

## Step 3: what's new since 8 November

- `/integrations/*` discovered, not indexed: 900 → 2,300 (+1,400), matching the 12 November launch.
- `/pricing/enterprise`: indexed → noindex on 26 November.

## Step 4: sitemaps

- `sitemap-blog.xml`: 410 of its URLs are old slugs that redirect.
- `sitemap-integrations.xml`: lists all 3,815 pair pages, including 15 empty ones Google calls soft 404.

## Step 5: interpret the integration template

Three of the four triage questions in `reason-playbook.md` are "no": most pair pages get no searches, the pages differ only by the two app names, and they are linked only from the sitemap. About 180 pairs have a real, documented integration with setup steps. Those pass.

## Output as delivered

```markdown
# Indexing health: example.com
Data as of 5 December 2026 (Search Console page indexing report and URL Inspection)

**In short:** 1,840 indexed, 6,320 not indexed. Biggest group: integration pair pages (3,555 not indexed, mostly "discovered" and "crawled, not indexed"). Two money pages are out of the index.

## Money pages with a problem
| URL | State | Problem | Fix |
|---|---|---|---|
| /pricing/enterprise | Excluded by "noindex" tag | Noindexed by the 26 November release | Remove the noindex, then inspect the URL and request indexing for this one page |
| /solutions/agencies | Google chose different canonical | Google treats it as a copy of /solutions/marketing-teams | Rewrite it around agencies' jobs (client reporting, approvals) or merge it into /solutions/marketing-teams with a 301 |

## By template
| Template | Reason | URLs | Indexed share | Intended? | Fix | Priority |
|---|---|---|---|---|---|---|
| /pricing/enterprise, /solutions/agencies | noindex; Google chose different canonical | 2 | | No | See above | P1 |
| /integrations/* | Discovered and crawled, not indexed; soft 404 | 3,555 | 6.8% | No | Keep the ~180 pairs with a real integration and setup steps; noindex the rest and remove them from the sitemap; link the kept pages from /integrations | P2 |
| /templates/* | Google chose different canonical | 94 | 56.6% | No | The "-copy" template URLs duplicate the originals: 301 them to the originals and fix internal links | P2 |
| /templates/* | Crawled, not indexed | 220 | 56.6% | No | Add a preview, a use case and steps to the thinnest templates, starting with those that get impressions | P2 |
| /blog/tag/* | Crawled, not indexed | 610 | 4.7% | Low value | Noindex tag pages and remove them from the sitemap | P3 |
| /blog/* | Crawled, not indexed | 80 | 86.7% | Partly | Merge or refresh the 80 thin posts; noindex or remove the ones with no search demand | P3 |

## New since last check
| Template or URL | From | To | When |
|---|---|---|---|
| /integrations/* (1,400 URLs) | new | Discovered, not indexed | after 12 November launch |
| /pricing/enterprise | Indexed | Excluded by "noindex" tag | 26 November |

## Sitemap problems
- sitemap-blog.xml: 410 URLs redirect. Replace them with their final URLs.
- sitemap-integrations.xml: 3,815 URLs, including 15 empty pages (soft 404) and about 3,600 pages to noindex. Keep only the pages that stay indexable.

## Fine as they are
- /app/*: 600 URLs with noindex (the product, behind login).
- /thank-you and /signup/success: 39 URLs with noindex.
- Page with redirect: 410 old blog slugs, redirecting correctly (only the sitemap needs fixing).
- /blog/page/*: 400 paginated archive pages "discovered"; posts are linked elsewhere.
- Not found (404): 110 removed pages with no replacement. Check that no internal links point to them.

Data: Search Console page indexing report dated 5 December 2026; "discovered" and "crawled" template splits scaled from 1,000-URL samples and checked with per-template sitemap counts; 14 money pages and 50 URLs per main template inspected with the URL Inspection API on 8 December 2026. Skipped: server logs (not provided).
```
