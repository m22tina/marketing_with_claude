# Checks: titles, content, links, images, video, structured data and previews

Columns: **ID** · **Check** · **Why it matters** · **From outside** (what to fetch and look for with no account access) · **With account data** (Search Console, GA4, PageSpeed/CrUX, Bing) · **Needs**: F plain fetch, R rendered in a browser, C crawl or cross-page comparison, S robots.txt or sitemap parsing, H HTML parse, API account data only, X outside data or manual check · **Severity** (the rule; then apply the scale modifiers in `scoring.md`) · **False alarms** (when it fires but nothing is wrong).

Read only the categories the site needs: skip VID on a site with no video, LOCAL on a SaaS with no premises, NEWS unless it publishes news.


## Titles, descriptions, headings and head metadata (META)

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| META-001 | Title missing or empty | Google must invent a title link; weak relevance | `<title>` absent/blank (raw and rendered) | Search Analytics CTR low | F | high | SVG `<title>` inside body isn't the document title |
| META-002 | Multiple `<title>` elements or title outside head | Ambiguous; may use wrong one | Count title elements in head/document | n/a | H | medium | SVG titles |
| META-003 | Duplicate titles across indexable pages | Hard to tell pages apart; often template bug or cannibalisation | Group by normalised title (exclude paginated series with page numbers) | Search Analytics: multiple URLs per query | C | medium; high if > 20% of pages | Paginated pages, hreflang siblings in different languages |
| META-004 | Boilerplate or keyword-stuffed titles | Google rewrites them; looks spammy | Same suffix/prefix > 50% of title; repeated words ≥3; long lists of keywords | n/a | C | medium | Short brand suffix is fine |
| META-005 | Title likely truncated (desktop ~580-600 px, roughly 50-60 chars; mobile wraps ~2 lines) | Truncation is cosmetic; no length limit exists; front-load key words | Estimate pixel width with Arial 20px metrics; flag > 600 px as info | Search Analytics CTR vs position | H | low (info). Never "error" | Google: no length limit; longer titles can still help relevance |
| META-006 | Very short / generic title ("Home", "Untitled", "Product") | Uninformative; Google likely rewrites | < 15 chars or in a generic list | n/a | H | medium | Brand-only homepage titles for famous brands |
| META-007 | Title doesn't match main visible heading/topic | Google uses H1 and prominent text when the title is misleading | Token overlap title vs H1 < 20% | Rewritten titles visible in SERP checks | H | low | — |
| META-008 | Meta description missing | Google builds a snippet from page text; fine for many pages, weaker CTR control on money pages | Absent/blank | CTR by page | F | low (medium on top landing pages) | Google often rewrites descriptions anyway |
| META-009 | Duplicate meta descriptions | Same text on many pages adds no value; Google ignores it | Group by normalised description | n/a | C | low (medium if templated on > 50% of pages) | Pagination |
| META-010 | Meta description length (truncation ~920-990 px desktop) | Cosmetic; no fixed limit | Pixel estimate; info if > 990 px or < 70 chars | n/a | H | info | Not a ranking factor; snippets often rewritten |
| META-011 | Multiple meta descriptions / description outside head | Ambiguous | Count | n/a | H | low | — |
| META-012 | H1 missing | Weaker main-heading signal and accessibility | No `<h1>` in rendered DOM | n/a | R | low (medium on article/product templates) | Pages using a styled `<div>` as visual heading: a11y issue more than SEO |
| META-013 | Multiple H1 | Fine for Google; can confuse title-link choice if several equally prominent headings | Count H1 | n/a | H | info (low if they compete visually) | HTML5 sectioning patterns |
| META-014 | Empty headings / headings used for styling | Accessibility and structure | Empty `<hN>`; headings > 120 chars | n/a | R | low | — |
| META-015 | Duplicate H1 across pages | Usually template bug or cannibalisation | Group H1 | n/a | C | low | Paginated series, store locators |
| META-016 | Missing `<html lang>` or wrong language code | Accessibility and some engines (Bing) use it; Google detects language from content | lang missing/invalid BCP 47; mismatch with detected language | n/a | H | low (medium for multilingual) | Google says it ignores lang for language detection |
| META-017 | Missing/invalid charset or mojibake | Garbled text in snippets and indexing | `<meta charset>` absent, Content-Type charset mismatch, "Ã©"-style sequences in text | n/a | F | medium if mojibake visible; low otherwise | — |
| META-018 | Invalid elements in `<head>` close it early | An `<img>`/`<div>`/`<iframe>` in head ends the head, so later meta robots, canonical and hreflang are ignored | Parse head in order; flag non-metadata elements before SEO tags | n/a | H | high if SEO tags follow the break | `<noscript>` with only link/style/meta is allowed |
| META-019 | Viewport meta missing/invalid | Mobile rendering and mobile-first indexing assume a responsive viewport | `<meta name=viewport>` with width=device-width | PSI Lighthouse viewport insight | H | high if missing | AMP/legacy desktop-only sites (then the bigger issue is MOB) |
| META-020 | Favicon missing, not square, < 8x8 px, unstable URL, or blocked | Favicon shows next to every search result | Find `<link rel=icon>`; fetch; check format (BMP, GIF, ICO, JPG, PNG, SVG, WebP), 1:1 ratio, ≥ 48 px recommended; robots allowed for Googlebot-Image | n/a | F | low (medium if missing on homepage) | Default `/favicon.ico` is used if no link element |
| META-021 | Site name signals inconsistent | Google picks a site name from WebSite structured data, title, og:site_name, headings | Check WebSite `name`/`alternateName` on homepage, og:site_name, title brand | SERP spot checks | H | low | Only the homepage matters for site names |
| META-022 | Unrendered template code or placeholders in title/description/text (`{{ }}`, `%%title%%`, lorem ipsum, TODO) | Looks broken in SERPs and to users | Regex on title, meta, visible text | n/a | F | medium (high on money pages) | Code tutorials showing template syntax on purpose |
| META-023 | Meta tags in `<body>` | Most meta tags only work in head | Meta elements after `<body>` | n/a | H | low (medium for robots/canonical) | — |
| META-024 | Title/H1 identical to meta description | Wasted snippet; template shortcut | Exact match | n/a | H | low | — |


## Content quality, duplication and cannibalisation (CONT)

Google's position (Dec 2026): no ideal page length, no word-count signal, no need to "chunk" or rewrite for AI; what counts is helpful, original, "non-commodity" content made for people, with facts and metadata checked (AI optimization guide, helpful content, gen-AI content guidance, updated Oct-Dec 2026). So the checks below measure relative thinness and duplication, never absolute word counts.

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CONT-001 | Thin pages relative to their template | Pages with little main content rarely get indexed or rank | Extract main content (boilerplate-stripped); flag pages < 25% of their template's median word count, or < 50 words of unique text | URL Inspection "Crawled - currently not indexed" concentration; zero impressions in 90 days | R,C | medium; high if a whole template is thin (e.g. auto tag pages) | Contact, login, calculators, image galleries, short definitions that fully answer intent |
| CONT-002 | Near-duplicate pages (shingle/MinHash similarity ≥ 0.85-0.9) | Duplicates compete and waste crawl | Shingle main text (5-word shingles); Jaccard ≥ 0.85 within site | "Duplicate, Google chose different canonical" | C | medium; high if money pages | Product variants that legitimately differ only by colour (should use variants/canonical) |
| CONT-003 | Doorway / location-swap pages (same text, city name swapped) | Doorway abuse is a spam policy | Cluster pages by template text after removing place names; flag clusters ≥ 10 with ≥ 80% identical text | n/a | C | high (spam risk) | Real location pages with unique hours, staff, photos, reviews |
| CONT-004 | Scaled/programmatic content with little value | Scaled content abuse policy covers AI or template mass pages made mainly to rank | Detect large page sets (≥ 100) sharing a skeleton with low unique-text ratio, generic intros, no unique data | Impressions concentrated on few pages; many "Crawled - not indexed" | C | high | Programmatic pages built on unique data (prices, specs, availability) can be fine |
| CONT-005 | AI-generated text published without review (pattern signals) | Hallucinated facts, generic filler; Google asks for fact-checking including titles, descriptions, structured data and alt text | Heuristics (signals only, never proof): repeated stock phrases ("In today's fast-paced world", "delve", "it's important to note"), identical structure across many posts, unsupported statistics with no sources, leftover prompt text ("As an AI language model", "Certainly! Here's") | n/a | R,C | medium; high if leftover prompt text or factual errors on YMYL | AI detectors are unreliable; human-written corporate copy trips the same phrases. Report as "review", not "AI detected" |
| CONT-006 | Keyword cannibalisation | Several pages compete for one query; Google flips between them | Cluster pages by title/H1 topic similarity | Search Analytics: queries where ≥ 2 URLs each get ≥ 10% of impressions over 90 days, with position swapping | API,C | medium; high for money queries | Brand queries, different intents (guide vs product) legitimately rank together |
| CONT-007 | Outdated content (stale facts, old years, expired offers) | Google asks to keep important info accurate; AI answers cite it | Detect "2023/2024" in titles of evergreen pages, dateModified > 18 months on YMYL/comparisons, expired event dates | Declining clicks year on year | R | medium | Historic articles meant to be dated |
| CONT-008 | Fake freshness (date bumped without changes) | Google warns against changing dates without significant updates | Compare visible updated date / dateModified with content diff over time (Wayback or stored crawls) | n/a | R,X | medium | — |
| CONT-009 | Copied / scraped content from other sites | Scraping is a spam policy; copies rarely rank | Sample 3 sentences per page and search exact quotes (manual or search API) | n/a | X | high if widespread | Quotes with attribution; syndicated content with canonical to original |
| CONT-010 | Keyword stuffing | Spam policy | Term frequency outliers (single term > 5% of words and > 3x site norm), long keyword lists, city lists | n/a | R | high | Technical pages where a product name naturally repeats |
| CONT-011 | Hidden text or links | Spam policy (hidden text and link abuse) | Rendered DOM: text with `display:none`/`visibility:hidden`/off-screen/font-size 0/same colour as background, excluding menus, accordions, screen-reader-only text | n/a | R | high | Accordions, tabs, skip links, `sr-only` labels are fine |
| CONT-012 | Main content hard to distinguish from ads/boilerplate | Page experience question in Google's docs; also hurts AI extraction | Ratio of main-content area to ads/aside above the fold in render | n/a | R | medium | — |
| CONT-013 | Commodity content with no first-hand value | Google's AI guide: unique viewpoint and non-commodity content matter most | Manual/LLM review of a sample: does the page add experience, data, examples, original images not found elsewhere? | n/a | X | medium (advisory) | Subjective: show evidence and examples, don't score |
| CONT-014 | Placeholder, lorem ipsum, "coming soon" pages indexable | Thin and unprofessional | Regex visible text | Impressions on such URLs | F | medium | — |
| CONT-015 | Unrendered markdown / broken HTML in visible text | Looks broken; often CMS import bugs | Visible `**`, `##`, `[text](url)`, raw HTML entities | n/a | R | low | Code samples |
| CONT-016 | Pages with zero impressions in 12-16 months (content pruning candidates) | Low-value inventory can drag site-level quality | n/a | Search Analytics: indexable URLs with 0 impressions over 16 months; GA4 sessions ≈ 0 | API | low (advisory) | New pages, seasonal pages, pages that serve users not search (legal) |
| CONT-017 | Decaying pages (clicks down > 30% YoY with stable impressions share) | Early sign that content is outdated or outcompeted | n/a | Search Analytics period compare by page | API | medium | Seasonality; SERP feature changes (AI Overviews) |
| CONT-018 | Readability very difficult for audience | UX, not ranking | Flesch/Kincaid or language-appropriate score | n/a | R | info | Not a ranking factor; technical audiences |
| CONT-019 | Spelling/grammar errors on key pages | Trust and UX, not a ranking factor | Spell check main content | n/a | R | low | Brand names, jargon |
| CONT-020 | Auto-translated pages with no review | Scaled content abuse if published to manipulate rankings (policy since Mar 2024) | Detect many language versions with identical structure and machine-translation artefacts | n/a | C,X | medium | Reviewed translations are fine |
| CONT-021 | Thin affiliate pages | Spam policy: thin affiliation | Pages whose main content is product feed text + affiliate links with no original review | n/a | R,C | high | Real reviews with first-hand testing |
| CONT-022 | User-generated spam in comments/forums/profiles | Spam policy; can trigger manual action | Outbound links in UGC without `ugc`/`nofollow`; spammy keywords; profile pages indexed | Manual actions | C | high | — |
| CONT-023 | Mojibake / encoding errors in visible text | Garbled snippets | Regex for UTF-8-as-Latin-1 sequences | n/a | F | medium | — |
| CONT-024 | Money page doesn't match what searchers want for its main query | The most common reason a technically clean page never ranks: a product page aiming at a query where Google shows guides or lists, or the reverse | Search the page's main query (from Search Console or the user) and note the type of the top 5 results (product, category, guide, list, tool, local pack) against the page's type | Search Analytics: the page's top queries, position stuck past 10 with high impressions | X | high for a money page whose type differs from most of the top 5; info otherwise | Mixed results pages (types split); brand queries; personalised or local results, so note the location searched from |


## Internal linking and site architecture (LINK)

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| LINK-001 | Orphan pages (indexable, no internal inlinks) | Hard to discover; low importance | URLs from sitemap, GSC, GA4, logs not found in link graph | Search Analytics/GA4 landing pages not in crawl | C,API | medium; high if they get traffic | Paid landing pages, pages only reachable via site search on purpose |
| LINK-002 | Important pages with few inlinks | Internal links show importance and pass PageRank | Count unique followed inlinks; flag money pages below site median or with 1 inlink | Low impressions relative to peers | C | medium | — |
| LINK-003 | Inlinks only from nav/footer | Contextual links carry more topical meaning | Classify inlinks by region (main vs chrome) | n/a | R,C | low | Small sites |
| LINK-004 | Pages with no outgoing internal links (dead ends) | Crawl and user dead ends | Zero internal hrefs in main + nav | n/a | C | low | Landing pages designed for conversion |
| LINK-005 | Internal links with `rel=nofollow` | Wastes equity and blocks discovery of own pages | rel contains nofollow on same-site links | n/a | C | medium (high if all inlinks to a page are nofollow) | Login/cart links |
| LINK-006 | Non-descriptive anchor text ("click here", "read more", empty, image without alt) | Anchors help Google and users understand targets | Anchor text in a generic list; empty anchors; linked images with empty alt | n/a | H | low (medium if most inlinks to money pages are generic) | "Read more" with aria-label/visually hidden context |
| LINK-007 | Excessive links on a page | Dilutes link signals; mega-menus with thousands of links | Count links; flag > 500 (warn), > 3,000 (a common crawler threshold) | n/a | H | low | Sitemaps-for-users pages |
| LINK-008 | Broken in-page anchors (`#id` not present) | UX; deep links fail | Fragment target IDs missing | n/a | R | low | IDs created by JS after load |
| LINK-009 | Links to non-indexable pages (noindex, canonicalised, blocked) | Wastes crawl and equity | Inlinks to non-indexable URLs from templates | n/a | C | low (medium if in global nav) | Login, cart, account links are expected |
| LINK-010 | Breadcrumbs missing on deep templates | Aid navigation, hierarchy and breadcrumb rich results | Detect breadcrumb nav + BreadcrumbList | n/a | H | low | Flat sites |
| LINK-011 | Pagination links missing or not crawlable | Items beyond page 1 can't be discovered | Category pages: crawlable `<a href>` to next pages; consider links from each page back to page 1 | n/a | H | high on large catalogues | — |
| LINK-012 | Paginated pages noindexed | Products only linked from deep pages may drop | noindex on `?page=2+` | n/a | C | medium | Acceptable if items are linked elsewhere |
| LINK-013 | rel=next/prev missing | Google hasn't used it since 2019 | — | — | H | info only | Don't report as an issue |
| LINK-014 | Isolated URLs reachable only via canonical/redirect/noindex pages | Weak discovery | URLs whose only inlinks are from non-indexable pages | n/a | C | medium | — |
| LINK-015 | Hub/topic pages not linking to their children (and vice versa) | Topic clusters help crawling and relevance | Group URLs by folder/topic; check parent↔child links | n/a | C | low | — |
| LINK-016 | Same anchor text pointing to different URLs (and vice versa) | Mixed signals and confusing navigation | Map anchor→targets | n/a | C | low | "Learn more" style anchors |
| LINK-017 | HTTPS pages linking to HTTP internal URLs | Extra redirects; mixed signals | Internal hrefs with ` | n/a | C | low | — |
| LINK-018 | Outbound paid/sponsored links not qualified | Link spam policy: paid links must use `sponsored`/`nofollow` | External links in sponsored posts, "partners" pages, widgets without rel qualifiers | n/a | C,X | high if a paid-link pattern exists | Editorial links don't need qualifiers |
| LINK-019 | UGC links not qualified (`ugc`/`nofollow`) | Spam magnet; link spam risk | External links in comments/forums/profile fields | n/a | C | medium | Trusted moderators' links |
| LINK-020 | Sitewide footer/widget links to other sites (link schemes) | Keyword-rich sitewide links are a link spam example | Same external link on > 50% of pages, especially exact-match anchor | n/a | C | high if exact-match/commercial; info for "made by" credits with nofollow | Your own other properties linked plainly |
| LINK-021 | `target=_blank` external links without `noopener` | Security (tabnabbing) in old browsers | Missing rel=noopener | n/a | H | low | Modern browsers imply noopener |
| LINK-022 | Outbound links to spammy, hacked or malware hosts | Trust and user safety | Check outbound domains against Safe Browsing | n/a | C,X | high if malware | — |


## Images (IMG)

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| IMG-001 | Content images missing `alt` | Accessibility (WCAG 1.1.1) and image understanding | `<img>` without alt attribute | Lighthouse image-alt | H | medium (high for product images) | Decorative images should have `alt=""` (correct, not an error) |
| IMG-002 | Alt text useless (filename, "image", keyword lists, > 125 chars) | Poor a11y; keyword stuffing in alt is a spam pattern | Alt equals filename, generic words, repeated keywords | n/a | H | low | Long alt for charts/infographics may be appropriate |
| IMG-003 | Broken images (4xx/5xx) | UX and lost image search traffic | Status of every img src/srcset | n/a | R,C | medium | Lazy placeholders before load |
| IMG-004 | Important images only as CSS backgrounds | Google doesn't index CSS background images | Hero/product images set via background-image | n/a | R | medium (product/recipe sites) | Decorative backgrounds |
| IMG-005 | Unsupported image format in src | Google Images supports BMP, GIF, JPEG, PNG, WebP, SVG, AVIF | Content-type of images | n/a | F | low | — |
| IMG-006 | `<picture>`/srcset without `<img src>` fallback | Some crawlers ignore srcset | picture without img or img without src | n/a | H | medium | — |
| IMG-007 | Images missing width/height (or aspect-ratio) | Causes layout shift (CLS) | img without dimensions/CSS aspect ratio | PSI cls-culprits insight / unsized-images | H,R | medium | Images in fixed-size containers |
| IMG-008 | Oversized image transfers | Slower LCP and wasted bandwidth | Transfer size > 200 KB (warn) / > 500 KB (error) for content images; intrinsic size > 2x displayed size | PSI image-delivery insight | R | medium (high if LCP image) | Photography sites with zoom views |
| IMG-009 | Not using modern formats (WebP/AVIF) where large | Smaller files, faster LCP | Large JPEG/PNG without modern alternatives | PSI image-delivery insight | R | low | — |
| IMG-010 | LCP image lazy-loaded or not prioritised | Delays LCP | LCP element has `loading=lazy`, lacks `fetchpriority=high`/preload, discovered late | PSI lcp-discovery insight | R | high if LCP > 2.5 s | — |
| IMG-011 | Below-the-fold images not lazy-loaded | Wasted bandwidth, slower first load | Offscreen images without `loading=lazy` | (offscreen-images audit removed in LH13) | R | low | — |
| IMG-012 | Image URLs change on every load / shared images under many URLs | Google can't index or cache unstable URLs; reference shared images consistently | Compare image URLs across two renders and across pages | n/a | R,C | low | Signed CDN URLs with stable base |
| IMG-013 | Preferred image not specified (og:image / schema image) | Since Mar 2026 Google documents both og:image and schema.org image as sources for thumbnails in Search and Discover | Check og:image and primaryImageOfPage/image in schema exist and are large, relevant, crawlable | n/a | F | low (medium for publishers/ecommerce) | — |
| IMG-014 | Discover-eligible images too small | Discover recommends images ≥ 1,200 px wide plus `max-image-preview:large` | Check largest article image width and robots meta | GSC Discover report | F | medium for publishers | Non-publisher sites |
| IMG-015 | Images blocked for Googlebot-Image | Removes image search traffic | robots.txt rules for Googlebot-Image or image paths | n/a | S | medium | Intentional for licensed photos |
| IMG-016 | AI-generated images without IPTC DigitalSourceType (ecommerce) | Merchant Center requires `TrainedAlgorithmicMedia` metadata on AI images | Read IPTC/XMP of product images | Merchant Center diagnostics | F,X | medium for Merchant Center sellers | — |
| IMG-017 | Animated GIFs used instead of video | Large payloads | GIF > 500 KB | PSI image-delivery insight | R | low | — |


## Video (VID)

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VID-001 | Video not on a dedicated watch page / not prominent | Google shows video results mostly for pages where the video is the main content | Detect pages with video; check video is in main content, above fold | GSC Video indexing report "Video isn't on a watch page" | R | medium | Embeds supporting an article |
| VID-002 | Video file/thumbnail not fetchable | Google needs the bytes (contentUrl) or a supported embed; thumbnail must be crawlable | Check contentUrl/embedUrl/thumbnailUrl status and robots | Video indexing report errors | F,S | high for video sites; for explicit content, unfetchable files can demote the whole site (Dec 2026) | YouTube embeds are handled by YouTube |
| VID-003 | VideoObject structured data missing/invalid | Needed for key moments, live badges, rich video features | Validate name, thumbnailUrl, uploadDate (+ contentUrl/embedUrl, duration) | Rich result report | H | medium | — |
| VID-004 | Video loaded only after interaction (facade without markup) | Google may not see the video at all | Video element/iframe absent until click and no VideoObject | n/a | R | medium | Facades with VideoObject markup are fine |
| VID-005 | No video sitemap for large video libraries | Discovery of videos and metadata | Check `video:` sitemap entries | Sitemaps API | S | low | — |
| VID-006 | Videos without captions/transcript | Accessibility (WCAG 1.2.2) and text for AI/search | `<track kind=captions>` or transcript text | n/a | H | low | Decorative background videos |


## Structured data (SD)

**Status of Google rich results, Dec 2026** (from the search gallery and docs changelog):

- **Supported:** Article, Breadcrumb, Carousel (with Recipe, Course list, Restaurant, Movie), Course list, Discussion forum, Education Q&A, Employer aggregate rating, Event (public, bookable, physical location only since Jun 2025), Image metadata, Job posting, Local business, Math solver, Movie, Organization (logo, contact, merchant return policy, loyalty program, merchant shipping policy since Nov 2025), Product (product snippets and merchant listings, incl. `category`, sale-price dates, `hasAdultConsideration` added 2026), Profile page, Q&A, Recipe, Review snippet (new fake/incentivised review guideline Jul 2026), Software app, Speakable (beta), Subscription and paywalled content, Vacation rental, Video. Book actions still powers one feature.
- **Dataset:** used only by Dataset Search, not Google Search (Nov 2025).
- **Removed from Search:** FAQ (stopped showing 7 May 2026; docs removed Jun 2026), HowTo (2023), Sitelinks search box (Nov 2024), Practice problem (Jan 2026), Course info, Claim Review, Estimated salary, Learning video, Special announcement, Vehicle listing (phased out Jun-Sep 2025; blog).
- Structured data is not needed for AI Overviews/AI Mode and there's no special AI schema (AI optimization guide). Keep it for rich results and entity clarity.

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SD-001 | JSON-LD parse errors | Invalid JSON is ignored entirely | Parse every `application/ld+json` block (raw and rendered) | Rich result reports "Unparsable structured data" | F | high if on product/article templates | Trailing commas tolerated by some parsers but not all |
| SD-002 | Required properties missing for a supported feature | Item not eligible for the rich result | Validate per type against Google's required lists (e.g. Product: name + offers/review/aggregateRating; Offer price + priceCurrency) | GSC rich result reports (errors) | H | high on money templates; medium otherwise | schema.org validity ≠ Google eligibility: check both |
| SD-003 | Recommended properties missing (shipping, returns, GTIN, brand, image sizes) | Lower richness and Merchant listing coverage | Validate recommended fields | Rich result warnings | H | low (medium for ecommerce: shippingDetails, hasMerchantReturnPolicy) | Warnings never block eligibility |
| SD-004 | Markup describes content not visible on the page | Violates structured data policies; manual action risk | Compare key values (price, rating, name, FAQ text, dates) with visible text | Manual actions "Structured data issue" | R | high | Values in visible but collapsed sections are fine |
| SD-005 | Self-serving or misleading reviews/ratings | Review snippets for LocalBusiness/Organization about themselves aren't eligible; fake or undisclosed incentivised reviews violate guidelines (Jul 2026) | AggregateRating on Organization/LocalBusiness about the site owner; ratings without visible reviews | Manual actions | H,R | high | Third-party review platforms rating others |
| SD-006 | Deprecated types still deployed (FAQPage for rich results, HowTo, SpecialAnnouncement, ClaimReview, VehicleListing, Course info, PracticeProblem) | No Search feature; maintenance cost and false expectations | Detect @type in the deprecated list | GSC no longer reports them | H | info/low: don't report as "broken"; tell owner no rich result will show. FAQPage markup is harmless and may still help other consumers | Other engines/LLMs may still read FAQPage/HowTo; removing isn't required |
| SD-007 | Organization markup missing or weak on homepage | Logo, legal name, contact, identifiers (sameAs, vatID, iso6523Code) help knowledge panels and entity understanding | Homepage Organization (or subtype) with name, url, logo (≥ 112x112, crawlable), sameAs filled with the real profile URLs linked from the site's footer or About page | n/a | H | low (medium for brands) | One Organization per site, not on every page with conflicting data |
| SD-008 | Entity conflicts: same @id with different names/logos/phones; same org under several @ids | Confuses entity resolution and knowledge panels | Collect @id graph across crawl | n/a | C | low | Subsidiaries/brands legitimately separate |
| SD-009 | Article markup: missing headline/author/dates or dates disagree with visible dates and sitemap | Dates and authorship feed article features and freshness | Validate Article/NewsArticle/BlogPosting; compare datePublished/dateModified with visible dates, URL year, sitemap lastmod | n/a | H | medium (publishers) | Updated date intentionally differs from published |
| SD-010 | Author markup without a real person/profile | Clear bylines and author pages support trust | `author` as plain string "Admin"/"Staff"; no `url` to an author page | n/a | H | low | Editorial teams credited as Organization is acceptable |
| SD-011 | BreadcrumbList invalid or not matching visible breadcrumb | Breadcrumb rich result | Validate itemListElement positions, URLs | Rich result report | H | low | — |
| SD-012 | Product markup on category/listing pages | Product rich results are for a single product page | Product with offers on pages listing many products | Merchant listing report odd items | H | medium | ItemList of products for carousels (supported in some regions) |
| SD-013 | Product offer data stale vs page (price, availability) | Mismatch leads to Merchant Center disapprovals and lost rich results | Compare schema price/availability with visible price/stock text | Merchant Center diagnostics | R | high for ecommerce | Price shown after JS currency switch |
| SD-014 | LocalBusiness markup incomplete/inconsistent with GBP | NAP consistency and local features | Validate name, address, telephone, geo, openingHoursSpecification; compare with GBP | n/a | H,X | medium for local businesses | Service-area businesses without public address |
| SD-015 | Event markup for non-eligible events (online-only, not public) | Since Jun 2025 events must be bookable by the public and at a physical location | eventAttendanceMode online only, no location | Rich result report | H | low | — |
| SD-016 | Video markup issues | See VID-003 | — | — | H | medium | — |
| SD-017 | Paywall markup missing on paywalled content | Without `isAccessibleForFree=false` + `hasPart` cssSelector, showing Googlebot full text can look like cloaking | Detect paywall overlays + markup | n/a | R | high for publishers | Free sites |
| SD-018 | Rich-result markup on noindex pages | Can't show anyway; wasted effort or wrong template | Structured data + noindex | n/a | F | low | — |
| SD-019 | Markup only in rendered DOM / different between raw and rendered | See JS-005 | — | — | R | medium | — |
| SD-020 | Microdata/RDFa and JSON-LD describe the same item differently | Duplicate, conflicting items | Extract all syntaxes; compare | n/a | H | low | — |
| SD-021 | Multiple ways of nesting what is reviewed (review + itemReviewed + parent) | Google asked (Nov 2025) to avoid ambiguous review nesting | Reviews nested and also with itemReviewed pointing elsewhere | n/a | H | low | — |
| SD-022 | Rich result item counts dropping | Signals template regression | n/a | GSC Enhancements reports trends (UI); URL Inspection richResultsResult | API | medium | Google removing a feature (check changelog first) |
| SD-023 | Discussion forum / Q&A markup on forums missing | Helps Google parse threads (properties expanded Mar 2026) | Forum templates without DiscussionForumPosting/QAPage | n/a | H | low (forums only) | — |
| SD-024 | Merchant-level return/shipping policies not defined on Organization | Needed for merchant listing details when not in Merchant Center | Organization `hasMerchantReturnPolicy` / `hasShippingService` | n/a | H | low (ecommerce) | Policies configured in Merchant Center already |
| SD-025 | Image license metadata missing (photo/stock sites) | "Licensable" badge in Google Images | ImageObject license/acquireLicensePage or IPTC | n/a | H | low | — |


## Social and preview metadata (SOC)

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SOC-001 | og:title/og:description/og:image/og:url missing | Link previews in social, chat apps and AI tools; og:image is also a Google thumbnail source (Mar 2026) | Parse OG tags in head | n/a | H | low (medium for og:image on content pages) | Not a ranking factor |
| SOC-002 | og:image broken, relative, too small or wrong ratio | Ugly or missing previews | Fetch og:image: 200, absolute URL, ≥ 1200x630 recommended, < 5 MB | n/a | F | low | — |
| SOC-003 | og:url ≠ canonical | Shares split across URLs | Compare | n/a | H | low | — |
| SOC-004 | Duplicate OG titles/descriptions across pages | Template defaults | Group values | n/a | C | low | — |
| SOC-005 | X/Twitter card missing or invalid | Previews on X | `twitter:card` present; falls back to OG | n/a | H | info | X falls back to OG tags |
| SOC-006 | OG tags outside head or duplicated | Parsers ignore or pick the wrong one | Location and count | n/a | H | low | — |
