# Known problems by platform

Check these first once you know the platform (`how-to-fetch.md` section 7). They are common, not certain: report one only with evidence from this site. The platform is rarely the root cause of weak SEO; don't blame it, fix the setting.

## Shopify
- **Collection-path product URLs.** Collection grids link to `/collections/x/products/y`, which canonicalise to `/products/y`. Google has to crawl both and often indexes the wrong one. Fix in the theme: link product cards to the plain `/products/` URL.
- **Filter, tag and sort URLs** (`/collections/shoes/red`, `?filter.`, `?sort_by=`) crawlable and indexable with no plan. Most should not be indexed; the few that match real searches deserve their own collection.
- **Markets and translations** creating `/en-gb/`, `/en-ca/` copies with the same content, sometimes with canonicals or hreflang that point the wrong way.
- **No H1 on the homepage** or collection pages in many themes; collection pages that are only a product grid with no text.
- **Apps** that add scripts to every page long after they stopped being used (speed), and apps or themes that add a second set of product markup.
- **Internal notes** in product or collection text left visible to crawlers.
- **`*.myshopify.com`** should redirect to the main domain.

## WordPress and WooCommerce
- **"Discourage search engines from indexing this site"** left on after launch (adds `noindex` site-wide and changes robots.txt).
- **Tag, category, author and date archives** indexed as hundreds of thin pages.
- **Two SEO plugins** or a plugin plus the theme each writing titles, canonicals or schema. After switching plugins, titles and descriptions that were never imported.
- **Hacked pages**: unexpected Japanese or pharma pages in the sitemap or index, sometimes shown only to Googlebot (compare a Googlebot fetch with a browser fetch).
- **Attachment pages** (`?attachment_id=`, `/attachment/`) indexed.

## Wix
- Pages set to "hide from search results" by mistake, per page or site-wide.
- A Search Console property that was never verified (the fix is usually a DNS TXT record).
- More pages in the sitemap than the owner thinks they published (old dynamic pages, store pages, member pages).
- Intermittent error responses to Googlebot that show up as "Duplicate, Google chose different canonical" in Search Console.

## Squarespace
- Deleted blog categories and tags staying indexed for months; pages with "hide from search" on.
- Limited control of speed and markup: fix what the settings allow, don't promise more.

## Webflow
- **The `*.webflow.io` staging copy indexed**: turn off subdomain indexing in the site's SEO settings.
- CMS collection pages "Discovered, currently not indexed" because they're thin or poorly linked.
- Missing alt text on CMS images; CMS fields not mapped to the SEO title and description.

## Framer
- The free plan can't verify Search Console and runs on `*.framer.website`.
- The CMS title doubles as the SEO title unless a separate field is set up.
- `www` vs apex domain redirect confusion.

## Next.js and Vercel
- Content fetched in the browser (`useEffect`, client components) so the raw HTML is a shell: the biggest risk for AI crawlers.
- Streamed metadata: titles or canonicals added to `<body>` late, or missing in the first HTML for some bots.
- Trailing-slash 308 redirects, both `/page` and `/page/` returning 200, or middleware redirects that loop.
- `*.vercel.app` preview and production URLs indexed or used in canonicals.
- `robots.ts`, metadata `robots` and `sitemap.ts` disagreeing.

## React, Vite and AI site builders (Lovable, Bolt, v0 and similar)
- The raw HTML is `<div id="root"></div>`: Google may index little and AI crawlers see nothing. Fix with pre-rendering, server rendering or a static export of the marketing pages.
- Client-side routes with no real URLs, or every URL returning the same title and canonical.

## Local and service businesses
- Address, phone or hours on the site differ from the Google Business Profile, Bing Places and Apple Business Connect.
- City pages that only swap the town name (doorway pages).
- No LocalBusiness markup with address, hours and geo coordinates; no contact method on the page.
- Business Profile checks (primary category, reviews, photos) are manual or need the profile owner: list them under "Not checked" if you can't see them, and hand off to `seo-local-audit`.

## SaaS
- Key product and feature content only in JavaScript.
- Missing canonicals on UTM-tagged, A/B test, integration and regional copies.
- Blog, docs or help centre on a subdomain with its own unmanaged robots.txt and no links back to product pages.
- App, login and signup URLs in the sitemap; docs versions competing with each other.

## Any site behind Cloudflare
- Cloudflare's managed robots.txt adds `Disallow` rules for AI bots above the site's own rules. Fetch `/robots.txt` and look for `# BEGIN Cloudflare Managed content` before trusting the file in the CMS.
- AI Crawl Control or Bot Fight Mode blocking search bots (OAI-SearchBot, PerplexityBot) the owner meant to allow, or even Googlebot when "Block" is chosen for all AI bots.
- Sites often block OAI-SearchBot thinking it is the training bot; GPTBot is the training bot.
