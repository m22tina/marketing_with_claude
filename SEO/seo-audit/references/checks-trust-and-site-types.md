# Checks: trust, spam risks, local, ecommerce, publishers, SaaS, migrations, logs, links and measurement

Columns: **ID** · **Check** · **Why it matters** · **From outside** (what to fetch and look for with no account access) · **With account data** (Search Console, GA4, PageSpeed/CrUX, Bing) · **Needs**: F plain fetch, R rendered in a browser, C crawl or cross-page comparison, S robots.txt or sitemap parsing, H HTML parse, API account data only, X outside data or manual check · **Severity** (the rule; then apply the scale modifiers in `scoring.md`) · **False alarms** (when it fires but nothing is wrong).

Read only the categories the site needs: skip VID on a site with no video, LOCAL on a SaaS with no premises, NEWS unless it publishes news.


## Trust, E-E-A-T and site information pages (EEAT)

E-E-A-T is a concept from the Search Quality Rater Guidelines, not a single ranking signal; Google's self-assessment asks who created the content, how, and why (helpful content). Report these as trust gaps with examples, never as an "E-E-A-T score".

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EEAT-001 | No About page / unclear who runs the site | "Who" is central to Google's people-first questions and rater guidelines | Find About link in header/footer; check it names the organisation/people | n/a | C | medium (high for YMYL) | — |
| EEAT-002 | No contact information (only a form) | Trust; raters look for it, especially for shops and YMYL | Contact page with email/phone/address; Organization contactPoint | n/a | C | medium (high for ecommerce/YMYL) | Privacy-sensitive solo creators |
| EEAT-003 | Articles without bylines | "Who created it" | Byline element or author in schema on article templates | n/a | R | medium (high for YMYL) | Corporate news pages credited to company |
| EEAT-004 | Author pages missing or thin (no bio, credentials, other work, sameAs) | Shows experience/expertise | Follow author links; check bio length, credentials, profile links | n/a | C | low (medium for YMYL) | — |
| EEAT-005 | YMYL pages without expert review/disclaimer/sources | Higher bar for health, finance, legal, safety | Classify YMYL topics; check citations to primary sources, reviewer, disclaimer | n/a | R,X | high for YMYL | — |
| EEAT-006 | No visible published/updated dates on time-sensitive content | Freshness and trust; date signals for Google | Visible date near headline; matches schema | n/a | R | low (medium for news/finance) | Evergreen landing pages |
| EEAT-007 | Affiliate/sponsored relationships not disclosed | Trust; FTC/ASA rules; spam policy for paid links | Affiliate link patterns without disclosure text near top | n/a | R | medium | — |
| EEAT-008 | Privacy policy / terms missing | Legal and trust baseline | Footer links to privacy/terms | n/a | C | low (medium where personal data collected) | — |
| EEAT-009 | Ecommerce trust info missing (returns, shipping, payment, company details) | Raters and users check these; merchant listings show return/shipping info | Find returns/shipping pages; Organization policies markup | Merchant Center | C | medium for shops | — |
| EEAT-010 | No editorial / review methodology (publishers, review sites) | Shows how content is made; Google suggests explaining how content was created, incl. AI use | Look for editorial policy, "how we test" pages | n/a | C | low (medium for review sites) | — |
| EEAT-011 | Claims without citations | Factual accuracy matters more in AI answers | Count outbound links to primary sources on informational pages; flag numeric claims without source | n/a | R | low | Original research cites itself |
| EEAT-012 | Reputation problems (reviews, BBB, news, Reddit) | Raters research reputation | Manual search `"brand" reviews -site:brand.com` | n/a | X | medium (high for YMYL) | Small brands with no reputation info is neutral |
| EEAT-013 | Inconsistent organisation identity (names, logos, addresses across site and profiles) | Entity confusion in Search and AI answers | Compare Organization schema, footer, About, GBP, social sameAs | n/a | C,X | low | — |
| EEAT-014 | Stale copyright year / broken footer | Signals neglect to users (cosmetic) | Footer year < current year - 1 | n/a | H | info | Not a ranking factor |


## Spam-policy risks (SPAM)

Google's spam policies (Dec 2026): cloaking, doorway abuse, expired domain abuse, hacked content, hidden text and link abuse, keyword stuffing, link spam, machine-generated traffic, malicious practices (incl. back button hijacking, Apr 2026), misleading functionality, scaled content abuse, scraping, site reputation abuse, sneaky redirects, thin affiliation, user-generated spam; plus legal/personal-info removals, policy circumvention, scam and fraud. Since May 2026 the policies explicitly cover attempts to manipulate generative AI responses in Search (spam policies). Site reputation abuse manual actions don't apply to searchers inside the EEA since 30 Aug 2026; the section may rank separately instead (Google blog).

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SPAM-001 | Cloaking (different content for Googlebot vs users) | Spam policy | Fetch/render with Googlebot UA vs Chrome UA (and from Google IP if possible via URL Inspection live test); diff text, links, redirects | URL Inspection live test HTML vs browser | R | critical | Paywall with markup; geo/language variations; bot-protection challenge pages |
| SPAM-002 | Sneaky redirects (mobile-only, referrer-based, JS redirects to unrelated domains) | Spam policy | Test with mobile UA and Google referrer; detect redirects to other domains | n/a | R | critical | Login redirects; legitimate app deep links |
| SPAM-003 | Site reputation abuse (third-party content sections exploiting host's ranking) | Manual actions for users outside EEA | Find sections with off-topic third-party content (coupons, casino, CBD, payday loans) with different authorship/templates | Manual actions; Search Analytics query mix in that folder | C,X | high | First-party-supervised content (e.g. newsroom's own reviews) isn't abuse |
| SPAM-004 | Expired domain repurposed | Spam policy | Wayback history topic change vs current content | n/a | X | high | Honest rebrand/redirect of a related business |
| SPAM-005 | Link spam footprint (paid links, link exchanges, PBN links out) | Manual action risk | Outbound commercial anchors in posts, "partners" pages, reciprocal link pages | Manual actions | C,X | high | — |
| SPAM-006 | Misleading functionality (fake tools, fake download buttons) | Spam policy | Pages promising a tool/download that doesn't work | n/a | R | high | — |
| SPAM-007 | Prompt injection / hidden instructions aimed at AI systems | Bing guidelines ("Prompt Injection and AI Manipulation") and Google's spam scope (manipulating generative AI responses) | Hidden text with imperative instructions to "AI", "assistant", "LLM"; white-on-white instructions; `aria-hidden` text blocks with prompts | n/a | R | critical | Security research pages quoting examples visibly |
| SPAM-008 | Fan-out/variant page farms built to catch every query variation | Google's AI guide says creating pages for each fan-out query to manipulate rankings is scaled content abuse | Cluster near-identical pages targeting query variants | n/a | C | high | — |
| SPAM-009 | Inauthentic mention campaigns (paid "listicle" placements, forum seeding) | Google says seeking inauthentic mentions isn't helpful; spam systems may act | Backlink/mention sources with sponsored listicles naming the brand #1 | n/a | X | medium | Genuine PR |
| SPAM-010 | Machine-generated traffic / automated queries | Spam policy | Not from site; check whether owner runs rank-scraping against Google | n/a | X | low | — |
| SPAM-011 | Malicious practices (malware, unwanted software, deceptive downloads, back button hijacking) | Removal and browser warnings | Safe Browsing lookup; scan downloads; see MOB-009 | GSC Security issues | F,R,X | critical | — |
| SPAM-012 | Scam/fraud signals (impersonation, fake support numbers) | Policy added to "other practices" | Brand names of others in titles with phone numbers; impersonation patterns | n/a | R,X | critical | Authorised resellers |
| SPAM-013 | Recovery timeline awareness after core/spam updates | Set expectations: smaller core updates happen continuously; improvements can be seen without a big update | n/a | Search Analytics around the start and end dates of updates on the Google Search Status Dashboard (status.search.google.com) | API | info | Correlation isn't causation |


## Local SEO (LOCAL)

Local ranking in Google is mainly relevance, distance and prominence/popularity (Google Business Profile help). Many checks need the Business Profile (GBP) API or a manual look; the website side can be checked by fetch. Changes to keep in mind: GBP Q&A is being retired (Q&A API retired Nov 2025), GBP chat ended Jul 2024, business.site websites shut down 2024 (seomatic summary, verify before quoting).

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| LOCAL-001 | NAP on site inconsistent (name, address, phone differ across pages/schema) | Confuses Google and users; citation consistency | Extract NAP from footer, contact, location pages, LocalBusiness schema; normalise and compare | n/a | C | medium | Multiple legit locations, tracking numbers on ads |
| LOCAL-002 | Website NAP ≠ Business Profile | Mismatch weakens trust in listing | Compare site NAP with GBP data | GBP API location data | X,API | medium | Suite number formatting |
| LOCAL-003 | No Business Profile / unverified / duplicates | No map-pack visibility | Search brand + city; GBP account | GBP API | X | critical for local businesses | Online-only businesses aren't eligible |
| LOCAL-004 | GBP guideline violations (keyword-stuffed name, virtual office, wrong service area) | Suspension risk | Compare GBP name with legal/signage name; service area ≤ 20 areas | GBP API | X | high | — |
| LOCAL-005 | Primary/secondary categories mismatched to services | Relevance is the first local factor | GBP categories vs site service pages | GBP API | X | medium | — |
| LOCAL-006 | Review gating or incentives | Prohibited (fake engagement); review removal and profile restrictions | Look for "rate us 5 stars to get discount", gated review flows | n/a | R,X | high | Asking all customers equally is fine |
| LOCAL-007 | Low review count/velocity or unanswered reviews vs competitors | Prominence; conversion | n/a | GBP API reviews (count, rating, reply rate, recency) | API | medium | Industries with naturally few reviews |
| LOCAL-008 | No location pages (multi-location) or doorway-like location pages | Each location needs a unique, useful page; swapped-city pages are doorways | One page per location with unique details, hours, map, reviews, photos | Search Analytics by page | C | high (doorway risk) / medium (missing) | Single-location business |
| LOCAL-009 | GBP website link points to homepage/redirect/UTM-less | Attribution and relevance | n/a | GBP API websiteUri status | API | low | — |
| LOCAL-010 | Hours/holiday hours outdated | Wrong info in Maps and AI answers | Compare site hours vs GBP vs schema | GBP API | X | medium | — |
| LOCAL-011 | LocalBusiness schema missing on location pages | Helps Google match page to entity | See SD-014 | — | H | low | — |
| LOCAL-012 | Bing Places / Apple Business Connect not claimed | Feeds Copilot, ChatGPT partners, Apple Maps/Siri | n/a | Manual check | X | medium | — |
| LOCAL-013 | Core citations inconsistent (Yelp, Apple, Facebook, industry directories) | Prominence and consistency | Sample top directories for NAP | n/a | X | low | — |
| LOCAL-014 | Embedded map/driving directions missing on contact page | UX; minor | Detect map iframe or link | n/a | H | low | — |
| LOCAL-015 | Local landing pages not linked from nav/location finder | Discovery of location pages | Crawl depth of location pages | n/a | C | medium | Store finders that render links via JS only (see JS-004) |
| LOCAL-016 | Phone number not clickable (`tel:`) on mobile | Mobile conversions | Phone text without tel: link | n/a | H | low | — |


## Ecommerce (ECOM)

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ECOM-001 | Product pages missing Product + Offer markup | Merchant listings and product snippets | See SD-002, SD-013 | Merchant listings report | H | high | — |
| ECOM-002 | Out-of-stock handling wrong | Temporarily OOS should stay 200 with availability OutOfStock and alternatives; permanently gone should 404/410 or 301 to a true replacement; Google may treat long-OOS pages as soft 404 | Find OOS pages: status, schema availability, presence of alternatives | Soft 404 report on product URLs | R,C | medium; high if many OOS pages are noindexed/404ed while restocking soon | Seasonal items |
| ECOM-003 | Product variant URLs duplicate (colour/size params) without canonical/ProductGroup | Duplicates and split signals | Variant URLs with same content; check canonical or `ProductGroup`/`hasVariant` | n/a | C | medium | Variants with unique content can be indexable |
| ECOM-004 | Category pages thin (grid only, no intro/filters context) | Categories are the main ranking pages for commercial queries | Main text outside the product grid; unique heading | Search Analytics category clicks | R | low (advisory) | Don't push long SEO text blocks: helpful filters and products matter more |
| ECOM-005 | Faceted URLs indexable at scale | See CRAWL-012/013 | — | — | C | high | — |
| ECOM-006 | Sort/view parameters crawlable | Duplicate listing pages | `?sort=`, `?view=`, `?limit=` links crawlable and indexable | n/a | C | medium | — |
| ECOM-007 | Products only reachable via search or JS filters | Undiscoverable products | Product URLs in sitemap not found via category crawl | n/a | C,S | high | — |
| ECOM-008 | Duplicate manufacturer descriptions | Low added value versus other retailers | Compare product description with a manufacturer/competitor sample (exact sentence search) | n/a | X | medium | Specs/legal text are necessarily identical |
| ECOM-009 | Missing GTIN/brand/MPN in structured data | Product matching across Shopping/Search | Check gtin/gtin13/mpn/brand | Merchant Center diagnostics | H | medium | Handmade/custom products without GTIN |
| ECOM-010 | Shipping and return info not provided | Shown in merchant listings; trust | Offer shippingDetails/hasMerchantReturnPolicy or Organization-level policies or Merchant Center settings | Merchant Center | H,X | medium | — |
| ECOM-011 | Sale prices without effective dates | Mismatched prices; Jul 2026 docs added `validFrom`/`validThrough`/`priceValidUntil` guidance | Offers with strikethrough price but no validity | n/a | H | low | — |
| ECOM-012 | Merchant Center free listings not set up | Free product listings across Search/Shopping and AI responses | n/a | Merchant Center account check | X | medium | — |
| ECOM-013 | AI-generated product titles/descriptions not labelled in Merchant Center | Merchant Center policy | n/a | Merchant Center feed attributes | X | medium | — |
| ECOM-014 | Pagination of categories broken (see LINK-011, CANON-018, URL-011) | Deep products undiscovered | — | — | C | high | — |
| ECOM-015 | Cart, checkout, account, wishlist URLs crawlable | Crawl waste; Google lists "pages that perform an action" as crawl waste | Links to /cart, /checkout, add-to-cart GET URLs | Crawl stats; logs | C,S | medium | — |
| ECOM-016 | Review content not crawlable (iframe/JS widget only) | Reviews add unique content and power ratings | Reviews visible only in iframe or after interaction | n/a | R | low | — |


## Publishers, news and Discover (NEWS)

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NEWS-001 | No news sitemap or stale entries | Fast discovery of new articles | See SMAP-014 | Sitemaps API | S | medium | Non-news blogs |
| NEWS-002 | Article dates missing/inconsistent (visible vs schema vs sitemap vs URL) | Google uses several date signals; conflicts cause wrong dates | See SD-009 | n/a | H | medium | — |
| NEWS-003 | Bylines/author pages missing | Transparency is a Google News expectation | See EEAT-003/004 | n/a | R | medium | — |
| NEWS-004 | Discover image requirements unmet | ≥ 1,200 px wide images + `max-image-preview:large` | See IMG-014, IDX-008 | GSC Discover report | F | medium | — |
| NEWS-005 | Clickbait/sensational titles | February 2026 Discover update and Discover policies target clickbait | Heuristic: curiosity-gap phrases, ALL CAPS, misleading numbers | Discover performance drop after Feb 2026 | H | medium (advisory) | — |
| NEWS-006 | Paywall without markup | See SD-017 | — | — | R | high | — |
| NEWS-007 | AMP still in use but out of sync with canonical | Since Jul 2026 Google sends users straight to the AMP host page; AMP is optional | Compare AMP vs canonical content/structured data | AMP report | F | low | — |
| NEWS-008 | "Favorites" (formerly preferred sources) button not offered | Lets readers add the site as a favourite in Search, Discover, AI Mode/AI Overviews | Look for `google-favorites-btn` / older `google-add-preferred-source-btn` | n/a | H | low (opportunity) | — |
| NEWS-009 | Syndicated copies outrank original | Syndication partners should canonicalise or noindex | Find copies; check their canonical | Search Analytics drops on syndicated stories | X | medium | — |
| NEWS-010 | Tag/topic archive bloat | Thousands of thin tag pages | Count tag pages with < 3 articles | Impressions on tag pages | C | medium | Curated topic hubs are valuable |
| NEWS-011 | Live blogs without LiveBlogPosting/updates, or URL changing per update | Freshness features | Check live blog structure and stable URL | n/a | H | low | — |
| NEWS-012 | Speakable markup errors (if used) | Beta feature | Validate cssSelector targets exist | n/a | H | low | — |


## SaaS and product-led sites (SAAS)

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SAAS-001 | App/dashboard/login pages indexable | Thin, private or duplicate URLs in index | Crawl app subdomain/paths: /login, /signup, /app, /dashboard; check noindex/robots/auth | Search Analytics impressions on app URLs | C | medium | Public signup page can be indexable |
| SAAS-002 | Docs/help centre on separate platform with poor linking, duplicate versions | Docs drive long-tail and AI citations; versioned docs create duplicates | Check docs subdomain robots, sitemaps, canonical to latest version, links from main site | GSC property for docs host | C | medium | Intentional version archives with noindex |
| SAAS-003 | Marketing site is a client-rendered SPA | AI crawlers and slower Google rendering miss content | See JS-001 | — | R | high | Frameworks with SSR/SSG output |
| SAAS-004 | Programmatic pages (integrations, "X alternatives", templates) with thin data | Scaled content abuse risk | See CONT-004 | — | C | high | Pages backed by unique integration docs |
| SAAS-005 | Pricing page not crawlable (JS-only, geo-gated) | Pricing is a top AI and buyer query | Raw HTML contains plan names/prices | n/a | R | medium | — |
| SAAS-006 | Comparison pages making unverifiable claims about competitors | Trust and accuracy in AI answers; legal risk | Claims without dates/sources | n/a | X | low | — |
| SAAS-007 | Changelog/status/legal subpages indexable but empty | Thin pages | Thin check on these templates | n/a | C | low | — |
| SAAS-008 | Preview/branch deploy hosts indexable | Duplicate site copies | See CRAWL-029 | — | F | high | — |


## Site migrations and replatforming (MIGR)

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MIGR-001 | Old URLs not 1:1 redirected (to home or 404) | Lost rankings and links | Fetch old URL list (from old sitemaps, GSC, Wayback, backlinks); expect one 301/308 to an equivalent page | Search Analytics old URLs; Page indexing "Page with redirect" | C,X | critical during migrations | Retired content with no equivalent → 404/410 is fine |
| MIGR-002 | Redirects removed too early | Google says keep at least 1 year | Re-test old URLs periodically | Old URLs reappear | C | high | — |
| MIGR-003 | Change of Address not submitted (domain moves) for all variants | Since Jun 2026 docs advise using it for all subdomain variants incl. www and non-www | n/a | GSC Change of Address status on old properties | API | high for domain moves | Not needed for http→https or path moves |
| MIGR-004 | Staging robots.txt/noindex shipped to production | Most common launch disaster | Check robots.txt `Disallow: /`, sitewide noindex, password protection on launch day | Indexed count crash | F,S | critical | — |
| MIGR-005 | Internal links still point to old URLs | Redirect hops everywhere | Crawl new site for links to old host/paths | n/a | C | medium | — |
| MIGR-006 | Canonicals/hreflang/sitemaps still reference old URLs | Conflicting signals | Parse annotations for old host/paths | n/a | C,S | high | — |
| MIGR-007 | Content/metadata parity lost (titles, H1, body, structured data, internal links) | Rankings drop when templates change | Diff pre- vs post-migration crawls by mapped URL | Search Analytics by mapped page | C | high | Intentional rewrites |
| MIGR-008 | Old domain's robots.txt blocks crawling | Google can't see redirects | Fetch old robots.txt | n/a | S | critical | — |
| MIGR-009 | Analytics/tag continuity broken | Can't measure impact | Same GA4 property/tags on new templates; consent mode present | GA4 session drop at launch | H,API | medium | — |
| MIGR-010 | Performance regression after replatform | CWV drop | Compare lab metrics pre/post on same templates | CrUX trend | R,API | medium | — |
| MIGR-011 | Backlinked URLs not redirected | Lost authority | Join backlink targets with status | n/a | X,C | high | — |
| MIGR-012 | Benchmarks not captured before launch | No baseline for recovery | Store crawl, rankings, GSC export pre-launch | GSC export | API | medium | — |


## Log-file checks (LOG)

All need server/CDN access logs (30-90 days). Verify Googlebot by reverse DNS or Google's published IP ranges; user agents are often spoofed (Googlebot).

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| LOG-001 | Share of Googlebot hits on non-indexable URLs (params, facets, redirects, 404s) | Crawl waste on large sites | Classify verified Googlebot hits by status/indexability/template | Crawl stats by response/purpose | X | high if > 30% on sites > 10k URLs | Small sites: info only |
| LOG-002 | Important templates rarely crawled | Updates not picked up | Days since last Googlebot hit per money URL; flag > 30 days | URL Inspection lastCrawlTime | X,API | medium | Static evergreen pages may be crawled less |
| LOG-003 | 5xx/429 served to Googlebot | Reduces crawl capacity | Status codes for verified bot hits | Crawl stats | X | high | — |
| LOG-004 | Fake Googlebot traffic | Spoofed UAs distort analysis and load | Reverse DNS fails for "Googlebot" UA | n/a | X | low | — |
| LOG-005 | Sitemap URLs never crawled | Discovery or quality problem | Sitemap URLs with zero bot hits in 30 days | Page indexing "Discovered - currently not indexed" | X,S | medium | New URLs |
| LOG-006 | Smartphone vs desktop Googlebot share | Confirms mobile-first crawling | Ratio of Googlebot Smartphone to Desktop | n/a | X | info | — |
| LOG-007 | AI crawler activity and access (GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended is a token not a bot, Bingbot) | Shows whether AI systems can reach content and what they request | Count hits, status codes and blocked responses per AI agent; check WAF blocks | Bing AI Performance report | X | medium if search/user agents are blocked unintentionally | Blocking training-only bots (GPTBot, ClaudeBot, CCBot) is a business choice |
| LOG-008 | AI bots hitting non-indexable/404 URLs (incl. hallucinated URLs) | Fix or redirect URLs AI assistants invent | 404s with AI referrers or AI user agents | GA4 referrals from chatgpt.com/perplexity.ai landing on 404 | X,API | low | — |
| LOG-009 | Render resource fetches by Googlebot failing | Rendering problems | Googlebot hits on JS/CSS returning 4xx/5xx | n/a | X | medium | — |
| LOG-010 | Crawl spikes after deploys (new parameter spaces) | Early warning of traps | Daily unique URLs crawled by pattern | Crawl stats total requests | X | medium | — |
| LOG-011 | Response time to bots by template | Slow templates cut crawl rate | Average time-taken per template for bot hits | Crawl stats avg response time | X | medium | — |
| LOG-012 | Overcrawling emergencies handled wrongly | 503/429 for > 2 days drops URLs | Look for long 503/429 runs to Googlebot | Crawl stats | X | high | — |


## Backlink profile (BACK)

Google: in most cases it can assess which links to trust; disavow only if you have many spammy/artificial links AND they caused or likely will cause a manual action (disavow help). Mueller (Sep 2026): disavow "does have effects" but "has its place & time" (SER). Illyes: ignore links you suspect are sabotage (summary). Bing removed its disavow tool in Oct 2023 (Bing).

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BACK-001 | Manual action for unnatural links | The only case where disavow is clearly indicated | n/a | GSC Manual actions | API | critical | — |
| BACK-002 | Evidence of self-built link schemes (paid guest posts, PBNs, exchanges, exact-match anchor spikes) | Risk of manual action | Backlink export: anchor distribution (exact-match commercial > 30%), sudden link spikes, sitewide footer links | GSC Links report top linking text | X,API | high if owner-built | Negative SEO spam the owner didn't build: ignore |
| BACK-003 | Existing disavow file overly broad (disavowing good links based on "toxic score") | Can remove helpful links; Mueller notes disavow has effects | Ask for the file; check good domains in it | GSC disavow tool (URL-prefix properties only) | X | medium | — |
| BACK-004 | Lost or broken backlinks to 404 pages | Reclaim equity with redirects | Join referring URLs' targets with current status | GSC Links report target pages | X,C | medium | — |
| BACK-005 | Unlinked brand mentions / missing citations in AI-cited sources | Mentions on trusted pages feed both search and AI answers | Mention search vs link data | n/a | X | low (opportunity) | Seeking inauthentic mentions isn't helpful (Google) |
| BACK-006 | Referring domain trend falling | Authority decline | n/a | Backlink tool history; GSC Links (snapshot only) | X | low | Tool index changes |
| BACK-007 | Links pointing to non-canonical/redirecting variants | Signals flow through redirects but cleaner to consolidate | Top linked URLs' status/canonical | GSC Links top linked pages | X,C | low | — |
| BACK-008 | Anchor text over-optimisation to money pages | Link spam pattern | Anchor distribution per target | GSC Links top linking text | X,API | medium if owner-built | — |


## Search Console, analytics and measurement (DATA)

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DATA-001 | Search Console not verified (domain property) for all hosts | No access to indexing, manual actions, security, AI reports | DNS TXT `google-site-verification` / meta tag present | GSC sites list | F,API | high (blocks half the audit) | — |
| DATA-002 | Bing Webmaster Tools not set up | No Bing index, AI Performance or IndexNow reporting | `msvalidate.01` meta or BingSiteAuth.xml | BWT | F | medium | Can import from GSC |
| DATA-003 | Analytics tag missing on some templates / duplicated (two GA4 IDs, two GTM containers) | Broken measurement | Collect `G-`/`GTM-` IDs per page | GA4 landing pages vs crawl | H | medium | Separate GA4 property for a subsite on purpose |
| DATA-004 | Consent mode missing with Google tags in consent regions | Data loss and compliance in EEA/UK | gtag consent default/update calls present | GA4 consent diagnostics | R | medium (EEA/UK) | — |
| DATA-005 | Organic traffic misattributed (Google referrals as direct/referral) | Wrong decisions | Check referrer-stripping redirects and Referrer-Policy | GA4 channel report; compare with GSC clicks trend | F,API | medium | Some gap is normal (privacy, consent) |
| DATA-006 | High-impression, low-CTR pages | Snippet/title opportunities | n/a | Search Analytics: CTR far below site's CTR-by-position curve with ≥ 1,000 impressions | API | medium (opportunity) | AI Overviews and SERP features lower CTR everywhere |
| DATA-007 | Striking-distance queries (positions 8-20 with demand) | Quick wins | n/a | Search Analytics query × page | API | info (opportunity) | — |
| DATA-008 | Non-indexable URLs receiving traffic (noindex, canonicalised, redirected, 4xx) | Misconfig on pages that matter | Crawl state joined with traffic | Search Analytics / GA4 landing pages | C,API | high | Pages recently changed |
| DATA-009 | Sudden traffic drop not explained by updates/seasonality | Needs a root cause | n/a | Search Analytics daily clicks vs Search Status Dashboard dates; compare by page type, country, device | API | high if > 20% drop | Tracking breaks (check GSC vs GA4 both) |
| DATA-010 | Branded vs non-branded split unknown | Separates brand demand from SEO performance | n/a | Search Analytics with brand regex (or GSC branded filter) | API | info | — |
| DATA-011 | Rich result / enhancement errors in GSC | Lost features | n/a | GSC Enhancements (UI), URL Inspection richResultsResult | API | medium | Deprecated features vanish from reports by design |
| DATA-012 | Field CWV unavailable (low traffic) | Can't assess page experience from CrUX | n/a | CrUX API 404 for origin/URL | API | info | Use lab + RUM instead |
