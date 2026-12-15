# How to fetch the site without fooling yourself

Most wrong audit findings come from how pages were fetched, not from the checks. A tool that returns a cleaned-up summary drops the `<head>`, headers and JSON-LD; a firewall serves a challenge page that looks like content; a crawler that obeys robots.txt never sees the blocked money page. This file covers the fetch method, sampling, bot probes and platform detection.

## 1. Pick the best fetch tool you have

| Environment | Raw HTML and headers | Rendered page | What to do |
|---|---|---|---|
| Shell with `curl` (Claude Code, a terminal, code execution with network) | Yes | Only if a headless browser is installed | Use `curl` for every raw fetch. Use Playwright or Chrome headless for the render pass if available |
| A web fetch or browse tool only | Usually no: most return text or Markdown | Sometimes | Use it to read content; mark header, raw-vs-rendered and bot checks as **not measured** |
| A browser tool (Claude in Chrome, a computer-use browser) | No headers; view-source works | Yes | Use view-source for raw HTML; the page for rendered |
| Nothing that can fetch | No | No | Ask the user to paste exports (Search Console, a crawler CSV) and the page source of key pages, or stop |

Say in the report which method you used. Never present a check as passed when the tool couldn't see what it checks.

### Raw fetch with curl

```bash
# Headers and body, no redirects followed, as a normal browser
curl -sS -o page.html -D headers.txt -w '%{http_code} %{time_starttransfer}s %{size_download}B\n' \
  -A 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36' \
  https://example.com/pricing

# The redirect path, one line per hop
curl -sSIL -o /dev/null -w '%{url_effective} %{http_code} hops=%{num_redirects}\n' https://example.com/old-page
curl -sSI https://example.com/old-page   # first hop only: status and Location

# Uncompressed HTML size (Googlebot reads the first 2 MB)
curl -sS --compressed https://example.com/ | wc -c
```

Read from the raw HTML: `<title>`, meta robots (generic and `googlebot`/`bingbot`), canonical, hreflang, meta description, H1, `<a href>` links, JSON-LD blocks, `lang`, viewport, word count of the main content. From the headers: status, `Location`, `X-Robots-Tag`, `Link` (canonical, hreflang), `Content-Type`, `Cache-Control`, `server`, `cf-ray`, `cf-mitigated`, `x-vercel-id` and other platform headers.

### Render pass

Render one or two pages per template in a headless browser at a phone size (412 × 915), wait for the network to settle, and read the same fields from the DOM. Compare with the raw fetch:

- words of main content (raw ÷ rendered),
- title, canonical and meta robots (did JavaScript change them?),
- number of internal links,
- JSON-LD blocks,
- H1 text.

If you can't render, say "rendering not checked" and use clues instead: an empty `<div id="root">`, `<div id="__next">` with no text, or a body that is mostly `<script>` tags means content is built in the browser.

## 2. Pace and politeness

- One request at a time, about 1 per second. Stop and wait 30 seconds after any 429 or 503, then go slower.
- Identify as a normal browser for the main crawl. Use bot user agents only for the short probe set in section 4.
- Read robots-blocked and noindexed pages anyway, as an auditor reading their own site. A blocked money page is a finding, and you can only see what's on it by fetching it. Don't fetch anything behind a login, a form or a payment step.
- Never submit forms, add to cart, or follow `logout`, `delete` or `?action=` links.

## 3. How many pages to read

Raw fetches are cheap: read the whole site. `scripts/crawl.py` does it in one command and counts the cross-page problems for you (orphans, duplicate titles and descriptions, broken and redirected internal links, sitemap mismatches, thin pages against the site's own median, depth):

```bash
python3 scripts/crawl.py https://example.com --out crawl/            # every URL up to 5,000
python3 scripts/crawl.py https://example.com --out crawl/ --max 50000 --workers 8   # big sites
```

It fetches as a browser by default. Add `--obey-robots` only if the user asks; an audit reads blocked pages on purpose (each record still says whether Googlebot is blocked). Add `--include-subdomains` when the blog or docs live on their own host. Read `summary.json` first, then `pages.jsonl` for the per-URL detail that the explorer slide shows.

Rendering and API calls are slower, so they are picked by template:

| Site size (indexable URLs) | Raw fetch | Rendered | Account data |
|---|---|---|---|
| Up to about 500 | Every URL (crawl.py) | Every template (3+ each), the money pages, the top 10 by clicks; every page if under 50 | URL Inspection for every page if under 200, else money pages and 3 per template |
| 5,000 and more | Every URL up to `--max`; past that, every sitemap URL's status and a crawl per section | 40 to 60: every template ×5, top 20 by clicks | Page indexing report totals; URL Inspection for the top 100 |

Without a shell, fetch what you can, money pages first, and say "read N of about M pages" in the hero.

Group URLs into **templates** by path pattern (`/blog/*`, `/products/*`, `/locations/*`) and by the page's layout. Report problems per template, with the count of URLs affected, not once per URL. On a sample, say how many you read and scale with care ("8 of the 10 product pages read have no price in the HTML; probably most of the 1,200").

Duplicate checks (titles, near-duplicate pages) and cross-page checks (orphans, hreflang return links, canonical chains) need every URL in the group they compare, not a sample.

## 4. Bot probes: what each engine gets

Fetch the homepage and 3 key pages (one per money template) with each user agent below, one after another from the same machine, 1–2 seconds apart. Compare status, the `cf-mitigated` header, body length and word count with the browser fetch.

| Probe | User agent token | Why |
|---|---|---|
| Browser (control) | a current Chrome string | The baseline |
| Googlebot smartphone | `Googlebot` (full string on Google's crawler page) | Google Search, AI Overviews and AI Mode |
| bingbot | `bingbot` | Bing and Copilot |
| OAI-SearchBot | `OAI-SearchBot` | ChatGPT search citations |
| ChatGPT-User | `ChatGPT-User` | ChatGPT opening a page for a user |
| Claude-SearchBot | `Claude-SearchBot` | Claude search citations |
| Claude-User | `Claude-User` | Claude opening a page for a user |
| PerplexityBot | `PerplexityBot` | Perplexity citations |
| Perplexity-User | `Perplexity-User` | Perplexity opening a page for a user |

Full strings are in `ai-readiness.md` section 0.5. How to read the results:

- **Same 200 and same word count as the browser**: open.
- **403 or 503 with `cf-mitigated: challenge`, a "Just a moment..." body, or Cloudflare error 1010/1020**: blocked at the firewall for that user agent.
- **402 with a `crawler-price` header**: pay-per-crawl is on (a business choice).
- **The browser control is refused too** (common from cloud machines): the probe is **inconclusive**. Say so; don't report a block.

A probe with a borrowed user agent tests the response path, not the real bot. Firewalls check real bots by IP address. So a block on the probe is good evidence of a user-agent rule; a 200 doesn't prove the real bot gets through. Confirm with first-party data when you have it: Search Console Crawl stats, Bing Webmaster Tools, Cloudflare Security Events or AI Crawl Control, or server logs.

## 5. Bot walls and broken fetches: never report them as page problems

Before you record any finding on a page, check the response is the real page:

- status 403, 429 or 503; a `cf-mitigated` header; a title like "Just a moment...", "Attention Required", "Access denied" or "Verify you are human";
- a body under about 2 KB on a page that should have content;
- a cookie wall or region gate that hides the page;
- the same tiny response on every URL.

If so, record **"blocked, couldn't check"** for that URL, retry once slowly with the browser user agent, and if it still fails, move the URL's checks to "Not checked". Never report a challenge page as a duplicate title, thin content or a missing H1.

## 6. Hosts to check

- Every protocol and host variant: `http://`, `https://`, with and without `www`. Each should redirect in one hop to the one version that's canonical.
- Subdomains linked from the site: `blog.`, `docs.`, `help.`, `shop.`, `app.`. Each has its own robots.txt.
- Staging and preview copies: `staging.`, `dev.`, `test.`, `*.vercel.app`, `*.netlify.app`, `*.pages.dev`, `*.webflow.io`, `*.framer.website`, `*.myshopify.com`, `*.wixsite.com`. Find them in links, canonicals, sitemaps, `og:url` and the page source. A public, indexable copy is a finding.

## 7. Recognise the platform

The platform tells you which known problems to check first (see `platforms.md`).

| Platform | Signs in headers or HTML |
|---|---|
| Shopify | `cdn.shopify.com`, `x-shopid` or `x-shopify-stage` headers, `/collections/` and `/products/` paths |
| WordPress | `/wp-content/`, `/wp-json/`, `<meta name="generator" content="WordPress`, `?p=` links |
| WooCommerce | WordPress plus `woocommerce` classes, `/product/` and `/product-category/` |
| Wix | `static.wixstatic.com`, `x-wix-request-id`, `wix-` meta tags |
| Squarespace | `static1.squarespace.com`, `squarespace` in the generator or scripts |
| Webflow | `data-wf-site`, `data-wf-page`, `assets.website-files.com` or `cdn.prod.website-files.com` |
| Framer | `framerusercontent.com`, `data-framer-` attributes |
| Next.js | `/_next/static/`, `__NEXT_DATA__` or `self.__next_f`, `x-powered-by: Next.js` |
| Nuxt | `/_nuxt/`, `__NUXT__` |
| Gatsby | `___gatsby`, `/page-data/` |
| React or Vite app | an empty `<div id="root">` or `<div id="app">` and module scripts |
| Ghost | `ghost` in the generator, `/ghost/` |
| HubSpot CMS | `hs-scripts.com`, `hubspot` in scripts |
| Hosting and CDN | Vercel `x-vercel-id`; Netlify `x-nf-request-id`; Cloudflare `cf-ray`; Fastly `x-served-by`; CloudFront `x-amz-cf-id` |

## 8. Record the evidence as you go

For every URL keep: the URL, the time, the user agent, status and redirect path, the headers you used, and the exact HTML line or text behind each finding. Every finding in the report quotes this. A finding you can't back with a line of evidence goes to "Not verified", not into the score.

Count with a tool, not by eye: word counts, link counts, duplicate groups, percentages and scores come from a command, a script or a spreadsheet formula when one is available. Write the numbers into the report from that output.
