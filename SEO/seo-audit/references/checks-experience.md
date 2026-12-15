# Checks: speed, mobile, international, HTTPS and accessibility

Columns: **ID** · **Check** · **Why it matters** · **From outside** (what to fetch and look for with no account access) · **With account data** (Search Console, GA4, PageSpeed/CrUX, Bing) · **Needs**: F plain fetch, R rendered in a browser, C crawl or cross-page comparison, S robots.txt or sitemap parsing, H HTML parse, API account data only, X outside data or manual check · **Severity** (the rule; then apply the scale modifiers in `scoring.md`) · **False alarms** (when it fires but nothing is wrong).

Read only the categories the site needs: skip VID on a site with no video, LOCAL on a SaaS with no premises, NEWS unless it publishes news.


## Performance and Core Web Vitals (CWV)

Thresholds (unchanged in 2026): **LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1, at the 75th percentile of page loads, mobile and desktop separately**; poor is LCP > 4 s, INP > 500 ms, CLS > 0.25. Diagnostic (not Core Web Vitals): TTFB good ≤ 0.8 s, FCP good ≤ 1.8 s (web.dev vitals, Google). Google: CWV are used by ranking systems but good scores don't guarantee top rankings; there is no single page-experience signal (page experience). Lab data (Lighthouse) is for diagnosis only; field data (CrUX) is what counts. CrUX data is public: you can read it for any site with enough Chrome visits through the CrUX or PageSpeed Insights API, with no access to the site's accounts. A page with too few visits shows the site's values (PSI `origin_fallback`); never report those as the page's own result.

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CWV-001 | Origin fails Core Web Vitals (field) | Page experience is part of ranking systems; UX and conversions | Public, no site access needed: CrUX API or PageSpeed Insights origin p75 per form factor (`data-recipes.md` §5) | GSC CWV report; fail if any of LCP > 2.5 s, INP > 200 ms, CLS > 0.1 | API | high if mobile fails; medium if only desktop | Low-traffic origins have no CrUX data: report "no field data", not "fail" |
| CWV-002 | URL groups failing in GSC CWV report | Shows which templates fail | n/a | GSC Core Web Vitals report (UI) groups; CrUX URL-level for top pages | API | high for money templates | Groups mix similar URLs; check example URLs |
| CWV-003 | LCP > 2.5 s (lab, per template) | Slow main content | Lighthouse/PSI mobile lab LCP; record LCP element and phase breakdown (TTFB, load delay, load duration, render delay) | PSI lcp-phases insight; CrUX LCP | R,API | high if field also fails; medium lab-only | Lab throttling exaggerates; trust field |
| CWV-004 | LCP resource discovered late (not in initial HTML, lazy, no preload/fetchpriority) | Biggest fixable LCP cause | LCP image src absent from raw HTML; CSS background; `loading=lazy` | PSI lcp-discovery insight | R | high if LCP fails | — |
| CWV-005 | INP > 200 ms (field) | Responsiveness metric since Mar 2024 (replaced FID) | Can't be measured by a crawler; lab proxy: TBT > 200 ms, long tasks > 50 ms | CrUX INP p75; PSI interaction-to-next-paint insight | API | high if field fails on mobile | TBT is only a proxy |
| CWV-006 | CLS > 0.1 | Visual stability | Lab CLS and layout-shift culprits: unsized images, late ads/embeds, web fonts, injected banners | CrUX CLS; PSI cls-culprits insight | R,API | high if field fails | Shifts after user input within 500 ms don't count |
| CWV-007 | TTFB slow (> 0.8 s p75) | Delays everything; affects crawl rate | Measure server response on cold and warm requests | CrUX TTFB; PSI document-latency insight | F,API | medium; high if > 1.8 s | Redirects count toward TTFB |
| CWV-008 | Render-blocking CSS/JS in head | Delays FCP/LCP | Sync scripts without defer/async, large CSS in head | PSI render-blocking insight | R | medium | Small critical CSS is fine |
| CWV-009 | Text compression missing (gzip/br/zstd) | Larger transfers | Accept-Encoding test on HTML/CSS/JS > 2 KB | PSI document-latency insight | F | medium | Already-compressed formats (images) |
| CWV-010 | Static assets without long cache lifetimes | Repeat visits slower; more crawl | Cache-Control max-age on fingerprinted assets < 1 day | PSI cache insight | F | low | HTML should have short caching |
| CWV-011 | Excessive JavaScript (bytes, unused, long main-thread work) | Hurts INP and LCP | Total JS transfer > 1 MB (warn); coverage of unused JS | PSI unused JS / main-thread / legacy-javascript / duplicated-javascript insights | R | medium | SPAs need more JS; judge by INP |
| CWV-012 | Page weight very large | Slow on mobile networks | Total transfer > 3 MB mobile (warn) | PSI network payload | R | low (medium > 5 MB) | Media-rich pages |
| CWV-013 | Large DOM (> 1,500-3,000 nodes, deep nesting) | Slower style/layout, worse INP | Count nodes and depth in render | PSI DOM size insight | R | low | — |
| CWV-014 | Web fonts block text (no font-display) / layout shifts from fonts | FOIT and CLS | @font-face without font-display; many font files | PSI font-display insight | R | low | — |
| CWV-015 | Third-party scripts dominate main thread | Tags, chat widgets, A/B tools hurt INP | Third-party share of JS time | PSI third-parties insight | R | medium | — |
| CWV-016 | No HTTP/2 or HTTP/3 | Slower multiplexed loading for users | ALPN/alt-svc check | n/a | F | low | No ranking effect (Google crawls over h2 when beneficial) |
| CWV-017 | Back/forward cache blocked | Instant back navigations improve field LCP/CLS | Lighthouse bf-cache audit; `Cache-Control: no-store`, unload handlers | PSI bf-cache | R | low | — |
| CWV-018 | SPA soft navigations slow | CrUX added experimental soft-navigation metrics (Oct 2026); Chrome aims to make them stable in May 2027, subject to feedback | Measure route changes in headless with soft-nav API (Chrome 151+) | CrUX experimental soft-nav metrics | R,API | medium for SPAs (rising in 2027) | Not yet in core CWV assessment |
| CWV-019 | Source maps exposed publicly | Leaks code; not SEO | sourceMappingURL to public .map | n/a | F | low (security note) | — |
| CWV-020 | Preconnect/preload hints missing for critical third-party origins | Faster LCP from CDNs/fonts | Critical origins without preconnect | PSI network dependency tree insight | R | low | Too many preconnects hurt too |


## Mobile and page experience (MOB)

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MOB-001 | Mobile version missing content present on desktop | Google indexes the mobile version only (mobile-first indexing is universal) | Fetch/render with smartphone and desktop UAs; diff main text, headings, links, images, structured data | URL Inspection (smartphone crawler) | R | high if primary content missing | Responsive sites with same HTML: skip |
| MOB-002 | Different robots meta/canonical/hreflang on mobile | Mobile directives are the ones that count | Compare directives by UA | n/a | F | high | — |
| MOB-003 | Separate m-dot site misconfigured (rel=alternate/canonical, Vary) | Wrong version indexed | Desktop `rel=alternate media` → m.; m. canonical → desktop; `Vary: User-Agent` on dynamic serving | n/a | F | high for m-dot sites | — |
| MOB-004 | Content wider than viewport (horizontal scroll) | Poor mobile UX | Render at 412 px; scrollWidth > clientWidth | Lighthouse viewport insight | R | medium | Intentional carousels with overflow hidden |
| MOB-005 | Zoom disabled (`user-scalable=no`, maximum-scale < 2) | Accessibility failure (WCAG 1.4.4) | Parse viewport | Lighthouse a11y meta-viewport | H | medium | — |
| MOB-006 | Tap targets too small/close (< 24x24 CSS px WCAG 2.2 AA; 48 px recommended) | Mobile usability and a11y | Measure interactive element boxes and spacing in render | Lighthouse target-size | R | low (medium if nav) | Inline text links in paragraphs are exempt in WCAG 2.5.8 |
| MOB-007 | Font too small to read (< 12 px body text on mobile) | Legibility | Computed font-size of body text | (Lighthouse font-size audit removed in LH13) | R | low | Not a ranking signal |
| MOB-008 | Intrusive interstitials / dialogs covering content | Can hurt how Google and users see content; page experience | Render mobile; detect fixed overlays covering > 30% of viewport on load (excluding cookie/age-verification legally required) | n/a | R | medium (high if full-screen on entry from search) | Legal consent banners and age gates are acceptable when reasonably sized |
| MOB-009 | Back button hijacking | Spam policy since Apr 2026 (malicious practices); manual action or demotion | Render, navigate in, press back via `history.back`: flag if user doesn't return to previous page, or history entries pushed without navigation (`pushState` loops, ad-redirect scripts) | Manual actions | R | critical if detected | App deep-link "open in app" is out of scope; check third-party ad scripts too |
| MOB-010 | Unsupported plugins (Flash, Java applets, Silverlight) | Content not rendered | `<object>/<embed>` with plugin types | n/a | H | high if content relies on it | — |
| MOB-011 | Image maps / hover-only navigation | Unusable on touch | `<map>`/`<area>`, menus requiring hover | n/a | R | low | — |
| MOB-012 | Primary content lazy-loaded on interaction on mobile | Google won't load content that needs swiping/clicking | Mobile render without interaction | n/a | R | high | — |


## International and multilingual (I18N)

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| I18N-001 | hreflang missing return links (not reciprocal) | Google ignores pairs that don't point to each other | Build the hreflang graph from HTML, headers and sitemaps; check every A→B has B→A | n/a | C | high (the annotation is dropped) | Pages blocked or noindexed by design |
| I18N-002 | Invalid language/region codes | Wrong codes are ignored (e.g. `en-UK`, `jp`, region without language) | Validate ISO 639-1 language + optional ISO 3166-1 alpha-2 region, or script subtags; `x-default` | n/a | F | high | `zh-Hant`, `zh-Hans` script codes are valid |
| I18N-003 | hreflang to non-200, redirecting, noindex or canonicalised URLs | Annotation target must be the indexable canonical | Status/robots/canonical of each hreflang target | n/a | C | high | — |
| I18N-004 | hreflang relative URLs | Must be fully qualified | href without scheme/host | n/a | F | high | — |
| I18N-005 | No self-referencing hreflang | Each page should list itself in the set | Self code missing | n/a | F | medium | — |
| I18N-006 | Conflicting codes (one code → several URLs; one URL → several codes) | Ambiguous sets | Group by code/URL | n/a | C | medium | x-default sharing a URL with a language code is allowed |
| I18N-007 | hreflang via several methods that disagree | Error-prone; pick one | Compare HTML vs header vs sitemap sets | n/a | C,S | medium | Identical sets in two methods: low |
| I18N-008 | x-default missing on language selector/auto-redirect homepages | Fallback for unmatched users | No x-default where a selector or geo-redirect exists | n/a | F | low (optional elsewhere) | Optional; don't flag on every page |
| I18N-009 | Canonical points to another language version | Kills the alternate; Google says canonical within the same language | Canonical target's language ≠ page language | n/a | C | high | — |
| I18N-010 | Automatic IP/Accept-Language redirects without crawlable alternatives | Googlebot crawls mostly from the US; other versions may never be seen | Fetch from different Accept-Language/geo; check forced redirects | URL Inspection | F | high | Suggest-banners (not forced redirects) are fine |
| I18N-011 | Mixed languages on one page / only boilerplate translated | Language detection uses visible content; partial translations show duplicate results | Language-detect main content vs nav; flag translated chrome with untranslated body | n/a | R | medium | UGC in many languages |
| I18N-012 | hreflang language ≠ actual content language | Wrong targeting | Detect language of main content per URL vs its hreflang code | n/a | R | medium | Short pages misdetected |
| I18N-013 | hreflang `lang` attribute mismatch | Consistency (Bing uses lang/content-language) | Compare `<html lang>` with self hreflang | n/a | H | low | Google ignores lang for detection |
| I18N-014 | Localised URLs without local signals (currency, address, phone) for country targeting | Google uses ccTLD, hreflang, local content to geotarget | Inspect country sites for local currency/contacts | Search Analytics by country | R | low | — |
| I18N-015 | Hreflang sitemap entries exceed limits/malformed `xhtml:link` | Same sitemap limits apply; easy to bloat | Validate `xhtml:link` XML, count | GSC sitemaps | S | medium | — |


## HTTPS and security headers (SEC)

HTTPS is a lightweight page-experience element; Chrome 154 (Oct 2026) turned "Always Use Secure Connections" on by default for public sites, so plain-HTTP pages now show a warning before loading (Google security blog, SEJ). Security headers (CSP, X-Frame-Options, etc.) are trust/security hygiene, not ranking factors.

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SEC-001 | Site or pages served over HTTP | Chrome now interstitial-warns on HTTP; HTTPS is part of page experience | Fetch http:// variants; check 301 → https | GSC HTTPS report | F | critical if no HTTPS at all; high if some pages | Internal-only hosts |
| SEC-002 | HTTP doesn't redirect to HTTPS (or uses 302) | Duplicate hosts, insecure entry | http homepage + deep URL → single 301/308 to https | n/a | F | high | — |
| SEC-003 | TLS certificate invalid, expired, expiring < 14 days, or name mismatch | Browser blocks site; crawling fails | TLS handshake; parse cert dates and SANs | n/a | F | critical if invalid/expired; medium if < 14 days | — |
| SEC-004 | Old TLS (1.0/1.1) or weak ciphers | Modern browsers refuse | Probe protocol versions | n/a | F | high if only old TLS | — |
| SEC-005 | Mixed content | Browsers block active mixed content; "not secure" UI | http:// subresources on https pages | n/a | R | medium (high if scripts/CSS blocked) | Links (not subresources) to http are a separate check |
| SEC-006 | HSTS missing or weak | Prevents downgrade; preload needs max-age ≥ 31536000 + includeSubDomains + preload | Parse Strict-Transport-Security | n/a | F | low (medium for login/ecommerce) | Not an SEO factor |
| SEC-007 | Forms posting to HTTP / password fields on HTTP | User data exposure | form action http:, input type=password on http | n/a | H | high | — |
| SEC-008 | Missing X-Content-Type-Options / clickjacking protection (X-Frame-Options or CSP frame-ancestors) | Security hygiene | Header check | n/a | F | low | — |
| SEC-009 | No Content-Security-Policy | XSS defence; also limits injected spam scripts | Header present and not trivially `unsafe-inline *` | n/a | F | low | Report-only CSP counts as partial |
| SEC-010 | Referrer-Policy too strict (`no-referrer`) | Breaks attribution for sites you link to; analytics partners | Header/meta value | n/a | F | low | Privacy-first sites by choice |
| SEC-011 | Server/software version disclosure | Attack surface | `Server`, `X-Powered-By` with versions | n/a | F | low | — |
| SEC-012 | Secrets or API keys in HTML/JS | Account takeover | Regex for key patterns (AWS, Stripe sk_live, Google service keys) | n/a | F | critical if live secret | Publishable keys (pk_, Maps browser keys with referrer limits) are meant to be public |
| SEC-013 | Injected spam / hacked content (pharma, casino, Japanese keyword hack) | Hacked content policy; Security issues | Cloaking test (Googlebot UA vs browser), unknown outbound links, pages not in CMS, spam keywords in titles via sitemap/search | GSC Security issues; Search Analytics spammy queries | F,R | critical | — |
| SEC-014 | Cookies without Secure/HttpOnly/SameSite | Session security | Parse Set-Cookie | n/a | F | low | Analytics cookies set by JS |
| SEC-015 | Protocol-relative resource URLs (`//cdn...`) | Can load over http on http pages | src/href starting `//` | n/a | H | low | — |
| SEC-016 | Login/brand links point to look-alike domains | Phishing/trust | Sign-in links whose host isn't the brand | n/a | H | high | SSO providers (auth0, okta) |


## Accessibility checks that overlap SEO (A11Y)

The EU European Accessibility Act has applied since 28 Jun 2025 (EN 301 549 → WCAG 2.1 AA) for many consumer services; WCAG 2.2 AA is the current W3C target. These are not Google ranking factors, but they overlap with how search engines and AI agents read pages (accessibility tree, alt text, headings, link text) (Google AI guide on agents, EAA).

| ID | Check | Why it matters | From outside | With account data | Needs | Severity | False alarms |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A11Y-001 | Images without text alternative | WCAG 1.1.1; image understanding | See IMG-001 (axe image-alt) | Lighthouse accessibility | R | medium | Decorative `alt=""` |
| A11Y-002 | Links and buttons without accessible names | WCAG 4.1.2/2.4.4; agents use the accessibility tree | axe link-name, button-name | Lighthouse | R | medium | Icon buttons with aria-label are fine |
| A11Y-003 | Heading order skips / no headings | Navigation for screen readers; document outline | axe heading-order, page-has-heading-one | Lighthouse | R | low | Not an SEO factor in itself |
| A11Y-004 | Colour contrast below 4.5:1 (3:1 large text) | WCAG 1.4.3; readability | axe color-contrast in render | Lighthouse | R | low (medium on body text) | Text over images needs manual check |
| A11Y-005 | Form inputs without labels | WCAG 1.3.1/4.1.2; conversions | axe label | Lighthouse | R | medium | Placeholder-only fields |
| A11Y-006 | Missing landmarks (`main`, `nav`) | Helps assistive tech and main-content extraction | Detect `<main>`/role=main count = 1 | n/a | H | low | — |
| A11Y-007 | `aria-hidden` on focusable or body content | Hides content from assistive tech; can hide content from agents | axe aria-hidden-body/aria-hidden-focus | Lighthouse | R | medium | — |
| A11Y-008 | Duplicate IDs referenced by ARIA/labels | Broken relationships | axe duplicate-id-aria | Lighthouse | R | low | — |
| A11Y-009 | iframes without title | WCAG 4.1.2 | axe frame-title | Lighthouse | R | low | — |
| A11Y-010 | Keyboard traps / focus outline removed | WCAG 2.1.1/2.4.7; agent operability | `outline:none` without replacement; tab through key flows | n/a | R | low | — |
| A11Y-011 | No skip link on pages with long nav | WCAG 2.4.1 | First focusable element is a skip link | n/a | H | low | — |
| A11Y-012 | Positive tabindex | Breaks focus order | tabindex > 0 | Lighthouse | H | low | — |
| A11Y-013 | Video/audio without captions or transcripts | WCAG 1.2.x | See VID-006 | — | H | low | — |
| A11Y-014 | Accessibility statement missing (EU consumer services) | EAA compliance trust signal | Look for accessibility statement page | n/a | C | low (medium for EU ecommerce/banking/transport) | Micro-enterprises exempt under EAA for services |
