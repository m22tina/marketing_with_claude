# AI visibility readiness

How to check whether Google's AI Overviews and AI Mode, ChatGPT, Claude, Perplexity, Copilot and Gemini can reach, read and quote the site. Facts are as of December 2026; vendors change bot names and settings often, so re-check a vendor's bot page when something looks off.

Three numbers stay separate, never blended: **readiness** (what the site controls, scored here), **measured visibility** (is the brand actually mentioned or cited, from prompt tests or Search Console and Bing AI reports) and **agent usability** (optional).

## 0. Key facts the checks rely on

### 0.1 Which control affects which AI surface (Dec 2026)

| Surface | What feeds it | Controls that remove you from **answers/citations** | Controls that only affect **training** |
|---|---|---|---|
| Google AI Overviews and AI Mode | The Googlebot index. A page must be indexed and eligible for a snippet. | robots.txt `Googlebot` disallow; `noindex`; `nosnippet`; `max-snippet` (limits use); `data-nosnippet` (per passage); Search Console > Settings > **Search generative AI = Exclude** (rolled out to all sites since 2026-08-31) | Google-Extended does **not** affect AIO or AI Mode |
| Gemini app (grounding) | Google crawl data | **Google-Extended disallow**. Google: "Websites that specifically allow Google-Extended are eligible to appear in responses and receive clicks via grounding in Gemini Apps." | Google-Extended |
| ChatGPT search | OAI-SearchBot index plus ChatGPT-User live fetches | `OAI-SearchBot` disallow: "will not be shown in ChatGPT search answers, though can still appear as navigational links". Takes about 24h. | `GPTBot` |
| Claude (web search) | Claude-SearchBot index plus Claude-User fetches. Search provider: Brave **[dated: subprocessor list from Mar 2025. Profound measured 86.7% overlap with Brave results]** | `Claude-SearchBot` disallow ("may reduce your site's visibility and accuracy in user search results"); `Claude-User` disallow | `ClaudeBot` |
| Perplexity | PerplexityBot index plus Perplexity-User fetches | `PerplexityBot` disallow. Perplexity-User "generally ignores robots.txt". | none (PerplexityBot "is not used to crawl content for AI foundation models") |
| Copilot / Bing AI answers | The Bingbot index | robots `bingbot` disallow; `noindex`. `NOARCHIVE` keeps the page out of Copilot answers and grounding; `NOCACHE` limits Copilot to URL, title and snippet (Bing Webmaster Guidelines). Bing announced (30 Oct 2026, reported by trade press) separate AI training and AI grounding preferences: grounding is page-level only, Allow (default), DisallowExtended (Microsoft experiences only) or Disallow. Bing says it honours them from 1 Feb 2027 and stops treating NOARCHIVE/NOCACHE as AI controls after 1 Mar 2027. Check Bing's current guidelines for the exact tag syntax before recommending one. | see Bing Webmaster Guidelines for its current training controls |
| Siri, Spotlight, Safari | Applebot (renders JS) | `Applebot` disallow | `Applebot-Extended` ("does not crawl webpages"; it only controls training use) |
| Alexa and Amazon search | Amzn-SearchBot; Amzn-User for user fetches (may not follow robots) | `Amzn-SearchBot` disallow. If robots.txt does not name it, Amazon says it follows your rules for other search bots **[unverified which ones]**. Amazon caches robots.txt for up to 30 days. | `Amazonbot` |
| Meta AI | meta-externalagent (training, honors robots); Meta-ExternalFetcher (user fetches, may bypass robots) | Meta-ExternalFetcher is the only lever, and it is weak | `meta-externalagent` |
| Grok (xAI) | No documented crawler; fetches with browser UAs **[unverified, single source]** | none known | none known |
| Common Crawl (feeds many models) | CCBot; verify by reverse DNS to `*.crawl.commoncrawl.org` | none (training corpus only) | `CCBot` |

User-triggered fetchers generally do not obey robots.txt. This covers ChatGPT-User ("robots.txt rules may not apply"), Perplexity-User, Google-Agent (added 2026-03-20, IPs in `user-triggered-agents.json`), Amzn-User and Meta-ExternalFetcher. Claude-User is the exception: Anthropic says all its bots honor robots.txt. The ChatGPT agent signs its requests with Web Bot Auth, and Cloudflare, Akamai, HUMAN and Vercel verify it.

**Shared training token.** IETF Internet-Draft `draft-kelley-aipref-training-preference-signal-00` (30 Oct 2026, a proposal, not a standard) defines a robots.txt group `User-Agent: __usage_ai-training` that states a preference about AI training. Which crawlers honor it is up to each vendor: check their bot pages before telling the owner it works. A `User-Agent: *` group must NOT match it.
### 0.2 How well bots actually obey robots.txt (measured)

- **Honeypot audit**, arXiv 2612.05667 (120 days, six AI APIs):
 - A block that exists from day one works. Gemini fell from 57.4% to 0.1% of requests, Perplexity from 37.6% to 0.1%, OpenAI from 26.8% to 0.0%, Anthropic from 10.6% to 1.4%. Grok was unaffected (49.8%).
 - A block **added later** barely worked after four weeks (OpenAI still at 34.9%). Gemini was the exception (16.8%).
 - ChatGPT-User never read robots.txt.
 - 40–53% of requests claiming to be OpenAI or Perplexity agents came from unverified IPs, i.e. they were spoofed.
- **"Fetch, Read, Reuse"**, arXiv 2611.30546 (Sep–Nov 2026):
 - Among user fetchers, only Anthropic's reads robots.txt.
 - No service honors Retry-After.
 - **None of ChatGPT-User, Claude-User or the xAI fetcher read JS-rendered content or script-block content, including JSON-LD.**
 - OpenAI rejects `text/markdown`, XML and CSV responses; it accepts HTML, plain text, JSON and PDF.
 - xAI reads only the first 0.5 MB.
 - Failures are cached, so a page that failed once can stay excluded after it is fixed.

**Implication for the audit:** the robots.txt result says what you asked for. Whether you are actually excluded or included also depends on the edge (CDN/WAF), on timing, and on spoofers. Report both layers.

### 0.3 Cloudflare: the biggest silent risk in 2026

- **2025-07-01:** new Cloudflare domains get a signup prompt with AI crawler blocking as the default, and pay-per-crawl launched. 
- **2026-07-01 ("Content Independence Day 2"):**
 - Bots are now grouped as Search, Agent and Training.
 - From 2026-09-15, new domains block Training and Agent bots by default on pages that show ads, while Search bots stay allowed.
 - "Verified" no longer means allowed by default.
 - A content-use signal `use=immediate|reference|full` was added.
- **Mixed-use crawlers:**
 - From Sept 15, the "Block" and "Block on pages with ads" settings also apply to mixed-use crawlers. **That means Googlebot, Bingbot and Applebot can be blocked.**
 - A new "Disallow AI Training" option keeps mixed-use crawlers allowed.
 - "Block AI Bots" is deprecated. Managed robots.txt becomes Bot Preference Sync.
- **Real-world cases:**
 - Verified Googlebot received 403s; one site lost 64% of impressions and its indexed pages fell from 114 to 72.
 - Verified Bingbot received 403 on a sitemap: 
- **Prevalence sample** (Reddit, small, self-reported):
 - 133 hosts that AI answers had cited were fetched as a browser, as OAI-SearchBot and as PerplexityBot.
 - 9 refused even the browser control, which was caused by the datacenter IP.
 - Of the remaining 122, **7 (5.7%) served the browser but returned 403 to both bot UAs**. Six of the seven were on Cloudflare. The rule applied to the whole host. Without the browser control the figure would have read 12%.
- **Crawl-to-referral ratios**, Cloudflare Radar, June 2026 **[secondary summary]**: Anthropic about 4,580:1, OpenAI about 848:1, Perplexity about 186:1, Google about 5:1. 

### 0.4 How to read robots.txt (RFC 9309 plus Google's rules)

1. Fetch `/robots.txt` separately for each scheme, host and port. Check the apex, `www` and any content subdomains.
2. Follow at least 5 redirects.
3. Handle the status code:
 - 2xx: parse the file.
 - 4xx other than 429: treat as allow-all.
 - 5xx or 429: treat as **disallow-all**. Google stops crawling for 12h, then uses the last good copy for up to 30 days, then behaves as allow-all if the site is otherwise up.
 - DNS or timeout failure: treat as disallow-all.
 - Flag every non-200 robots response. A robots.txt that returns a 403 or a challenge only to bots is a red flag: report it as "unknown/blocked".
4. Parse at most 500 KiB; Google ignores anything after that.
5. Field names are case-insensitive. **User-agent values are case-insensitive.** Path values are case-sensitive.
6. Lines before the first `user-agent` line are ignored. Consecutive `user-agent` lines share one group. `sitemap` lines do not end a group.
7. Pick the group for a crawler:
 - Extract the product token. Use the leading run of `[A-Za-z_-]` from each `user-agent` value and ignore `/version`.
 - Compare it to the crawler's token, case-insensitively.
 - **Merge all groups that match.** Use `*` only if no group matches.
 - A specific group **replaces** `*`; it does not inherit from it. This is the most common audit error: `User-agent: GPTBot` with `Allow: /` does not pull in the `*` disallows, and vice versa.
 - Google picks the *most specific* matching token. For example, `googlebot-news` beats `googlebot` for Googlebot-News.
8. Pick the rule:
 - Match each rule against the URL's path plus query.
 - `*` matches any sequence; `$` anchors the end of the URL.
 - The **longest matching pattern wins**. On a tie, Allow wins.
 - An empty `Disallow:` allows everything.
 - Compare paths after percent-encoding normalization.
9. `__usage_ai-training` is never matched by `*`. Report it as a separate training preference.
10. Report non-standard lines as information, not errors: `Content-Signal:` (Cloudflare), `Crawl-delay` (honored by Anthropic and Bing, ignored by Google).


**Tokens to evaluate (search/citation set):** `Googlebot`, `bingbot`, `OAI-SearchBot`, `ChatGPT-User`, `Claude-SearchBot`, `Claude-User`, `PerplexityBot`, `Perplexity-User`, `Applebot`, `Amzn-SearchBot`, `DuckAssistBot`, `Google-Extended` (Gemini app grounding).

**Tokens to evaluate (training set, shown as a policy, not scored as a failure):** `GPTBot`, `ClaudeBot`, `Google-Extended`, `Applebot-Extended`, `CCBot`, `meta-externalagent`, `Amazonbot`, `Bytespider`, `cohere-ai`, `__usage_ai-training`.

**Deprecated tokens.** Report these as "stale rule, no effect": `anthropic-ai`, `Claude-Web`. Note that one vendor speed study still filtered logs for "Claude-Web", which is a data-quality red flag.

### 0.5 User-agent strings for response-path probes (verified from vendor pages)

- OAI-SearchBot: `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36; compatible; OAI-SearchBot/1.4; +
- GPTBot: `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; GPTBot/1.4; +
- ChatGPT-User: `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; ChatGPT-User/1.0; +
- PerplexityBot: `Mozilla/5.0 (compatible; PerplexityBot/1.0; +)`
- Perplexity-User: `Mozilla/5.0 (compatible; Perplexity-User/1.0; +)`
- Amzn-SearchBot: `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Amzn-SearchBot/0.1) Chrome/W.X.Y.Z Safari/537.36`
- Google-Agent (desktop): `Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko; compatible; Google-Agent; +) Chrome/W.X.Y.Z Safari/537.36`
- Googlebot (smartphone) and bingbot: use the strings on Google's and Bing's crawler pages.
- ClaudeBot, Claude-SearchBot and Claude-User: the vendor page names only the tokens. Build the UA as `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; <Token>/1.0; +claudebot@anthropic.com)` **[unverified full string]**. The token is what matters for UA-based WAF rules.

Vendors bump versions (GPTBot 1.x became 1.4 in 2026).

### 0.6 What a UA probe from outside can and cannot prove

Cloudflare, Akamai and similar edges verify bots by IP range and/or Web Bot Auth signature, not by UA string. So a request with a spoofed UA can show three things:

- (a) **A UA-string rule** at the edge or origin blocks the bot. This is real evidence: the real bot will be blocked too.
- (b) **A fake-bot rule** blocks unverified "GPTBot" traffic. This is a false positive: the real bot might be let through.
- (c) **A 200 response** while the real, verified bot is blocked by a category rule. This is a false negative.

Label every probe result as a "response-path test" with confidence medium. Upgrade it to "confirmed" only with first-party data: GSC Crawl stats, Bing Webmaster Tools crawl errors, Cloudflare Security Events or AI Crawl Control, or origin logs showing the verified bot's last successful 200. Note that edge blocks never reach origin logs.

---

## 1. Readiness checks (evidence-ranked)

Each check is scored pass = 1.0, warn = 0.5, fail = 0. A check is N/A when it does not apply (for example, no paywall) or cannot be run (for example, no GSC access). N/A checks are removed and the remaining weights are renormalized. The weights add up to 100. **Gates** (section 2) cap the total.

Columns used below: **Ev.** = evidence strength; **W** = weight.

### Group A: Access (can the engines get the page at all?) Total weight 43

#### AI-001 Googlebot and Bingbot can reach the site at the edge and in robots.txt
- **Ev.:** strong. **W:** 10. **Gate G1.**
- **Why it matters:**
 - AI Overviews and AI Mode use only the Googlebot index.
 - Copilot uses only the Bing index, and ChatGPT also draws on Bing's index **[dated; OpenAI now runs its own OAI-SearchBot index too]**.
 - The 2026 Cloudflare "Block AI bots" settings can return 403 to verified Googlebot and Bingbot.
- **Outside check:**
 1. Parse robots.txt for the `Googlebot` and `bingbot` groups using the rules in 0.4. Check the homepage and 5–10 key template URLs (product, category, article, location).
 2. Fetch each URL with three UAs: a browser, Googlebot smartphone and bingbot.
 3. Record: status code; final URL after redirects; headers `server`, `cf-ray`, `cf-mitigated`, `x-robots-tag`; content length; visible word count.
 4. Detect Cloudflare by `server: cloudflare` or a `cf-ray` header.
 5. Detect a challenge by `cf-mitigated: challenge` (the only defined value), usually with a 403 status, `text/html` and a body containing "Just a moment...".
 6. Detect a block by a 403 with body "Sorry, you have been blocked" or "Access denied", or error codes `1010`/`1020`.
 7. Detect a managed robots.txt by the marker `# BEGIN Cloudflare Managed content` and a `Content-Signal:` line. Then check whether that block lists only training bots or also mixed-use crawlers.
- **First-party check:**
 - GSC > Settings > Crawl stats: share of 403 and 5xx responses by response type, and host status.
 - GSC URL Inspection live test on key URLs.
 - Bing Webmaster Tools URL Inspection and its crawl-error data.
 - Cloudflare dashboard: Security > Events filtered by "Googlebot" or "Bingbot", and the AI Crawl Control setting (look for "Block" or "Block on pages with ads" when "Disallow AI Training" was intended).
 - Origin logs: last 200 response to a verified Googlebot or Bingbot. Verify by reverse DNS or published IP ranges.
- **Rule:**
 - **Pass:** robots allows the key URLs, and every probe returns 200 with word-count parity of at least 90% of the browser control.
 - **Warn:** a bot UA gets a challenge or 403 while the browser gets 200, but first-party data shows verified bot 200s. Or robots disallows non-key sections that appear to be important.
 - **Fail:** robots disallows key URLs for Googlebot or bingbot. Or GSC Crawl stats show 403s or a host problem. Or Cloudflare is set to Block mixed-use crawlers.
#### AI-002 AI search crawlers are allowed in robots.txt
- **Ev.:** strong. **W:** 8. **Gate G3.**
- **Covers:** OAI-SearchBot, Claude-SearchBot and PerplexityBot. Also Applebot, Amzn-SearchBot and DuckAssistBot, which carry less weight.
- **Why it matters:** these are the documented "be shown in our search answers" switches (see 0.1).
- **Outside check:** evaluate each token with the 0.4 algorithm against the homepage and key URLs. Common traps to flag:
 - A specific group such as `User-agent: PerplexityBot` that disallows `/`, copied from a "block AI" template.
 - A `*` disallow-all where only Googlebot is allowed.
 - Tokens with the wrong case or spelling (matching is case-insensitive, so case alone is harmless, but typos such as `OAI-Searchbot ` with stray characters are not).
 - Cloudflare-managed blocks that list `PerplexityBot` or `OAI-SearchBot`. The default managed list targets training bots, but site owners edit it.
- **First-party check:** server logs per token (count, last seen, status distribution). Confirm IPs against `openai.com/searchbot.json` and `perplexity.ai/perplexitybot.json`.
- **Weighting inside the check:** OAI-SearchBot 3, PerplexityBot 2, Claude-SearchBot 2, Applebot/Amzn-SearchBot/DuckAssistBot 1 (shared). Each fully disallowed bot removes its points. A partial disallow that covers key pages is a warn.
- **Rule:**
 - **Pass:** all three main bots are allowed on key URLs.
 - **Warn:** one is blocked, or key sections are blocked.
 - **Fail:** two or more main bots are blocked site-wide.
 - If the block is deliberate (for example, a publisher policy), still report it as fail, labeled "by choice", and suggest the training-only alternative (block GPTBot and ClaudeBot, keep the search bots).
#### AI-003 The edge and WAF do not refuse AI search and user fetchers
- **Ev.:** strong for the mechanism; medium for outside detection. **W:** 8.
- **Why it matters:** 5.7% of cited hosts in one sample returned 403 to AI bot UAs while serving browsers. Since 2026-09-15, Cloudflare blocks Agent and Training bots by default on new domains with ads. Perplexity notes that Bot Fight Mode cannot be bypassed by WAF rules and may challenge its bots.
- **Outside check:**
 1. For the homepage plus 3 deep URLs, fetch as: browser (control), OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User. Optionally add GPTBot and ClaudeBot to show the training policy.
 2. Make the requests from the same IP, sequentially, 1–2 seconds apart.
 3. Compare status, `cf-mitigated`, a 402 with `crawler-price` (pay-per-crawl; see ), body length, and visible word count.
 4. If the browser control itself is refused (common from datacenter IPs), mark the whole check **"inconclusive"**, not fail.
 5. One probe per host is usually enough, because the 122-host sample found the rule was always host-wide. Still probe at least one deep URL.
- **First-party check:**
 - Cloudflare AI Crawl Control: per-crawler allowed/blocked counts and the configured action per category (Search/Agent/Training). Also check whether pay-per-crawl is on.
 - Origin or CDN logs: per-UA status distribution, using only IP-verified requests.
- **Rule:**
 - **Pass:** every search and user bot gets 200 with word parity of at least 90%.
 - **Warn:** only user fetchers or Agent-class bots are refused, or there is a 402 (pay-per-crawl, which is a choice).
 - **Fail:** any of OAI-SearchBot, Claude-SearchBot or PerplexityBot gets 403 or a challenge while the browser gets 200.
 - Always print the caveat from 0.6.
#### AI-004 Main content is in the raw HTML, not only after JavaScript runs
- **Ev.:** strong. **W:** 8. **Gate G4.**
- **Why it matters:**
 - Vercel/MERJ logs: GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, PerplexityBot, Meta and CCBot do not execute JS. Gemini (via Googlebot) and Applebot do. **[Dec 2024, dated, but reconfirmed]**
 - arXiv 2611.30546 (Nov 2026) confirms that user fetchers read neither JS-rendered content nor JSON-LD. 
- **Outside check:** for each key template:
 1. Fetch the raw HTML (no JS). Extract the visible text from `<main>`, or `<body>` minus nav, footer and scripts.
 2. Render the page in headless Chrome and extract the same text.
 3. Compare the word counts.
 4. Check that the H1, the first answer paragraph, prices, specs, FAQs and review text appear in the raw HTML.
 5. Flag patterns that hide content: content inside `<template>`; content that exists only in a JSON state blob (`__NEXT_DATA__`) but not as visible HTML; text loaded into tabs or accordions by XHR; "Load more" pagination; content inside iframes.
- **First-party check:** GSC URL Inspection > View crawled page (HTML) shows what Google sees. AI bots see less than that, because Google renders JS.
- **Rule:**
 - **Pass:** raw HTML has at least 80% of the rendered words, and the key facts are present.
 - **Warn:** 50–80%, or key facts (price, answer, specs) appear only after render.
 - **Fail:** less than 50% (one small sample found 2 of 10 sites with more than twice as many words after rendering: ), or an empty app shell.

#### AI-005 Search Console's generative AI setting and Bing's grounding preferences are not excluding the site
- **Ev.:** strong (documented controls). **W:** 4. **Gate G2** when set to Exclude.
- **Why it matters:** GSC Settings > "Search generative AI" accepts Include (the default), Exclude or Inherit. It covers AI Overviews, AI Mode and Discover generative features. It was introduced under the UK CMA conduct requirements and has been available to all sites since 2026-08-31. Exclusion takes effect in 1–2 days or longer. SEJ, citing NewzDash, says it may also remove Top Stories shown inside AIO **[unconfirmed by Google]**.
- **Outside check:** none. The setting cannot be seen from outside. Mark the check "needs GSC access".
- **First-party check:**
 - In GSC Settings, look at the Search generative AI value per property, including domain properties that Inherit.
 - In Bing Webmaster Tools, look at any AI or Copilot content settings it offers.
 - On pages, check `<meta name="bingbot" ...>`, `<meta name="robots" ...>` and the `X-Robots-Tag` header for `noarchive` and `nocache`. These can be seen from outside, so read them from the page. If you see any other bingbot AI directive, check Bing Webmaster Guidelines for what it does before scoring it.
- **Rule:**
 - **Pass:** Include, and no grounding disallow.
 - **Warn:** Inherit with an unknown parent, or `nocache` (Copilot can show only URL, title and snippet).
 - **Fail:** Exclude, or `noarchive` on key pages (keeps them out of Copilot answers), unless the owner chose it.
#### AI-006 User-triggered fetchers can fetch at the edge
- **Ev.:** medium. **W:** 3.
- **Covers:** ChatGPT-User, Claude-User, Perplexity-User, Google-Agent and the ChatGPT agent.
- **Why it matters:** these fetchers serve "open this link" and live-answer requests. ChatGPT search sometimes fetches live with ChatGPT-User. The 122-host sample found that one provider's search bot and user fetcher can be treated differently by the same CDN rule. Failures are cached by some services (arXiv 2611.30546).
- **Outside check:** the same probe method as AI-003. robots.txt matters only for Claude-User, so report robots and edge results separately.
- **Rule:**
 - **Pass:** all get 200.
 - **Warn:** one or two are refused at the edge.
 - **Fail:** all are refused, or a Cloudflare Agent-category block is confirmed in the dashboard.
 - If the block is deliberate, mark it as a choice.

#### AI-007 The training-bot policy is deliberate, and Google-Extended is set knowingly
- **Ev.:** strong (documented). **W:** 2.
- **Why it matters:**
 - Blocking GPTBot, ClaudeBot, CCBot, Applebot-Extended or meta-externalagent does **not** remove a site from AI search citations; those are separate tokens.
 - It may reduce what models "know" without searching. arXiv 2610.15033 found that 47% of ChatGPT citations come from sites the model names before searching. This is a long-run, weak link with no causal evidence.
 - **Google-Extended is the exception.** Disallowing it removes the site from Gemini-app grounding (Google blog, Oct 2026).
- **Outside check:** produce a policy table showing which tokens are allowed or disallowed, whether `__usage_ai-training` is present, and whether a Content-Signal line is present. This avoids accidental mixes such as "blocked PerplexityBot thinking it was training".
- **Rule:**
 - **Pass:** the table is consistent with a stated policy, and Google-Extended is allowed. If the owner wants Gemini app citations, Google-Extended must be allowed.
 - **Warn:** Google-Extended is disallowed (lose Gemini app grounding), or tokens contradict each other (for example, ClaudeBot blocked but Claude-SearchBot also blocked "by accident").
 - **Fail:** never; this check is about the owner's choice.
### Group B: Eligibility and fetchability. Total weight 15

#### AI-008 Key pages are indexed and eligible for snippets
- **Ev.:** strong. **W:** 8. **Gate G2** when site-wide.
- **Why it matters:** Google: "To be eligible to be shown in generative AI features on Google Search, a page must be indexed and eligible to be shown in Google Search with a snippet." The robots meta controls behave as follows:
 - `nosnippet` prevents the page from being "a direct input for AI Overviews and AI Mode".
 - `max-snippet:N` limits how much text is used.
 - `data-nosnippet` removes individual passages.
 - Glenn Gabe's test showed that `nosnippet` and `data-nosnippet` removed content from AIO within days.
- **Outside check:** for the key URLs, check:
 - the robots meta tag (generic and per-bot: `googlebot`, `bingbot`) and the `X-Robots-Tag` header;
 - `noindex`;
 - a canonical pointing elsewhere;
 - `nosnippet`, `max-snippet:0` or very small values (under about 50);
 - `data-nosnippet` wrapped around the main content (common in cookie or consent wrappers and themes);
 - `noarchive`/`nocache` for Bing (see AI-005).
 - Also run a `site:` sample or check against the sitemap, if available.
- **First-party check:** GSC Page indexing report for key templates, URL Inspection, and the BWT index explorer.
- **Rule:**
 - **Pass:** all key pages are indexable with no snippet restriction.
 - **Warn:** `max-snippet` under about 160, `data-nosnippet` on secondary blocks, or some key pages not indexed.
 - **Fail:** `nosnippet`/`noindex` on key templates, or `data-nosnippet` around the main answer.
#### AI-009 Fast, small, clean responses
- **Ev.:** medium for the mechanism; weak for citation lift. **W:** 5.
- **Why it matters:**
 - Smoot (30 sites, 50 days of logs, vendor, directional) **[weak]**: AI retrieval bots gave up at a median TTFB of 1,850 ms vs 4,200 ms for Googlebot. Perplexity-User began timing out at about 1,200 ms. Above 1,800 ms TTFB, 9–12% of AI-bot requests ended in 499. Pages under 800 ms were cited 34% of the time vs 6% above 1,800 ms. The citation link is confounded. 
 - Oncrawl, via Implicator: up to 5% of ChatGPT-User requests end in 499. 
 - xAI reads only the first 0.5 MB. Googlebot fetches the first 2 MB of HTML for Search. OpenAI rejects `text/markdown` content types.
 - SE Ranking found FCP under 0.4 s associated with 6.7 vs 2.1 citations. This is correlational. 
- **Outside check:**
 - TTFB measured over 3 samples per key URL, using a bot UA and a browser UA. Measure from a region near the main audience and report the region.
 - HTML transfer size and decompressed size, and how far into the HTML the main content starts. Flag main content beyond about 400 KB of inline CSS/JS.
 - `Content-Type: text/html; charset=...`.
 - Redirect chain length.
 - Whether soft-404s or error templates return 200.
- **First-party check:** logs filtered to AI UAs, showing the 499 and 5xx share and TTFB percentiles. In Cloudflare, the "Crawler Status Codes" view.
- **Rule:**
 - **Pass:** median TTFB under 800 ms, HTML under 500 KB, at most 1 redirect.
 - **Warn:** TTFB 800–1,800 ms, or HTML 0.5–2 MB, or main content after more than 400 KB of markup.
 - **Fail:** TTFB over 1,800 ms, HTML over 2 MB, or bot-facing 5xx/499 above 2%.

#### AI-010 Paywalled content is marked up correctly (applies only to paywalled sites)
- **Ev.:** medium. **W:** 2. N/A otherwise.
- **Why it matters:**
 - Google expects paywalled structured data (`isAccessibleForFree: false` with `hasPart` and `cssSelector`). Without it, serving full text to Googlebot can look like cloaking. 
 - More than 96% of NYT citations in AI Overviews pointed to paywalled pages, so a paywall does not prevent citation. 
 - Soft (JS) paywalls leak the full text to non-JS AI bots, and hard paywalls are often skipped. **[medium; vendor sources]** 
- **Outside check:**
 - Detect the paywall type by comparing the raw HTML with the rendered page.
 - Check for paywall JSON-LD.
 - Check whether the article text is in the raw HTML (a leak, for publishers who care).
 - Check `max-snippet`/`data-nosnippet` usage.
- **Rule:**
 - **Pass:** markup is present and the intended teaser is accessible.
 - **Warn:** no markup, or full text leaks unintentionally.
 - **Fail:** no indexable teaser at all.

### Group C: Content that gets retrieved and quoted. Total weight 21

Note: Google says you don't need to "chunk" content or rewrite it for AI. These checks are framed as clarity for people that also happens to be easy to extract. They are not AI tricks.

#### AI-011 Titles, H1s and headings match the questions people ask, and each page answers its main question early
- **Ev.:** medium. **W:** 8.
- **Evidence:**
 - arXiv 2610.15033 (158K answers, 468K citations): **within a site**, what predicts citation is a title and paragraphs that match the questions people ask. FAQ blocks, schema, summary boxes, author boxes and speed only differ *between* sites. Page features explain 2.8% of within-site variance, and retrieval explains 32%. 
 - Kevin Indig (18,012 ChatGPT citations): 44.2% come from the first 30% of the page; definitional text is cited more. 
 - Microsoft: align the title, H1 and meta description, and use descriptive headings. 
 - Counter-evidence: SE Ranking found question-style headings slightly underperformed (3.4 vs 4.3). So test *topical match*, not literal question marks.
- **Outside check:** for each key page:
 - Does the title or H1 name the entity or topic and the user intent?
 - Do the first roughly 150 words state the direct answer or definition, before any preamble?
 - Do the H2s cover the sub-questions? Compare them against PAA, related queries and GSC queries if available.
 - Use an LLM judge on a 1–5 rubric and show the reasoning. Never present this as a measured fact.
- **First-party check:** GSC queries per page, comparing question-type queries with impressions against the page's headings. GSC Insights query groups with low impression share. BWT "grounding queries" per cited page, which are the real AI-side queries.
- **Rule:**
 - **Pass:** at least 80% of key pages answer their main question in the first 150 words, with headings that match the queries.
 - **Warn:** 50–80%.
 - **Fail:** less than 50%.

#### AI-012 Self-contained, extractable passages with specific facts and sources
- **Ev.:** medium (correlational plus one controlled sandbox). **W:** 6.
- **Evidence:**
 - Aggarwal et al., GEO (KDD 2024): adding statistics, quotations and cited sources gave up to about 40% visibility lift in a controlled generative engine. **[sandbox, dated]**
 - C-SEO Bench (2025): most rewriting methods were ineffective or harmful, while traditional SEO worked. 
 - SE Ranking (129K domains, correlation): sections of 120–180 words did best; pages with 19 or more statistics averaged 5.4 citations vs 2.8; expert quotes 4.1 vs 2.4.
 - Microsoft: use lists and tables, and don't hide answers in tabs or PDFs.
- **Outside check:** in the raw HTML:
 - real `<table>` elements for comparisons and specs (not images of tables);
 - lists for steps;
 - numbers that come with units and a source link;
 - each H2 section readable on its own, without "as mentioned above";
 - key facts not only inside images, video, PDFs or click-to-reveal elements that need JS.
- **Rule:**
 - **Pass:** comparisons and specs are in HTML tables or lists, facts are attributed, and sections make sense alone.
 - **Warn:** partially.
 - **Fail:** key facts are only in images, PDFs or JS tabs.

#### AI-013 Freshness is real and signalled consistently
- **Ev.:** medium. **W:** 4.
- **Evidence:**
 - Ahrefs (17M citations): pages cited by AI are on average 25.7% fresher than organic results (1,064 vs 1,432 days). ChatGPT showed the strongest preference for fresh content; AI Overviews were about the same as organic. 
 - SE Ranking: pages updated within 3 months averaged 6.0 citations vs 3.6.
 - Microsoft (2026): grounding favors freshness and consistency, and sitemap `lastmod` is used. 
 - Changing only the date has no supporting evidence, and Google warns against it.
- **Outside check:**
 - A visible "updated" date on content where time matters.
 - `dateModified` in JSON-LD, consistent with the visible date.
 - Sitemap `lastmod` present, varied, and not all set to today.
 - `Last-Modified`/`ETag` headers.
 - For "best X 2026" and pricing pages, the content mentions current-year facts.
 - Use IndexNow for Bing, optionally.
- **Rule:**
 - **Pass:** dates are consistent and key time-sensitive pages were updated within 12 months.
 - **Warn:** no dates on time-sensitive content, or `lastmod` set to the build time for every URL.
 - **Fail:** visible date and JSON-LD date disagree, or time-sensitive pages are more than 24 months old.

#### AI-014 Authorship, expertise and original information
- **Ev.:** weak to medium. **W:** 3.
- **Evidence:**
 - Google's guidance emphasises unique, non-commodity content.
 - arXiv 2610.15033 found author boxes do not help within a site. So score the *substance* (original data, first-hand experience, named experts), not the presence of a widget.
- **Outside check:**
 - A named author with a bio page.
 - Original data, studies or quotes.
 - An About page and contact details.
 - Avoid pure commodity rewrites. As a rough signal, check n-gram overlap with the top 3 SERP pages.
- **Rule:**
 - **Pass:** key content shows first-hand data or expertise.
 - **Warn:** generic.
 - **Fail:** thin, templated content.

### Group D: Entity and third-party presence. Total weight 16

#### AI-015 Third-party mentions and earned media
- **Ev.:** medium to strong (large correlational studies agree). **W:** 12.
- **Evidence:**
 - Ahrefs (75K brands): YouTube mentions correlated about 0.737 with AI visibility, branded web mentions 0.66–0.71, Domain Rating only 0.266. 
 - Ahrefs mention types: Reddit 0.75, web 0.70, news 0.67, YouTube 0.64. Ten times more mentions went with about 3.7 times more AI mentions. 
 - Chen et al.: AI search strongly prefers earned, third-party sources. 
 - "Best X" listicles were 43.8% of the page types ChatGPT cited. But self-ranking listicles lost 38% of AIO citations., 
 - Review sites: G2 is the review site ChatGPT cites most. Domains with profiles on several review sites averaged 4.6–6.3 citations vs 1.8. 
 - Google says buying or faking mentions does not help.
- **Outside check** (with plain search and fetches):
 - Count brand mentions in the top results for "best [category]" and "[brand] vs" queries.
 - Presence on the review platforms that matter for the vertical (G2/Capterra/Trustpilot/Yelp/Tripadvisor/Google reviews), with rating and review count.
 - Reddit threads that mention the brand (search `site:reddit.com "brand"`).
 - YouTube videos about or mentioning the brand.
 - Wikipedia or news coverage.
 - This yields a presence matrix, not a precise count. A paid backlink or mentions dataset (Ahrefs Brand Radar, Semrush) improves it.
- **First-party check:** the "cited domains" for the topic in BWT AI Performance and in GSC's AI report where shown. Prompt-test results (section 3) show which third-party pages the engines actually cite for the topic.
- **Rule:**
 - **Pass:** the brand appears on most of the third-party sources the engines cite for its category prompts.
 - **Warn:** some.
 - **Fail:** no presence on any cited third-party source.

#### AI-016 Entity consistency and disambiguation
- **Ev.:** medium for Knowledge Graph and Wikipedia; weak for sameAs affecting AI directly. **W:** 4.
- **Evidence:**
 - Wikipedia is 7.8% of ChatGPT citations (Profound) and a common grounding source. 
 - Google documents Organization markup and `sameAs` for disambiguation in Search. No AI vendor documents using `sameAs` for answers.
 - Bing's Fabrice Canel said schema helps Microsoft's LLMs understand content (SMX Munich, secondary source) **[unverified primary]**.
 - For local businesses: ChatGPT recommended 1.2% of about 350K locations vs 35.9% for the local 3-pack (BrightLocal) **[secondary]**. Consistent NAP and Bing Places/GBP listings matter, because Copilot and Gemini use them.
- **Outside check:**
 - Organization (or LocalBusiness) JSON-LD on the homepage, with name, url, logo and `sameAs` pointing to real profiles (LinkedIn, Wikidata, Wikipedia, Crunchbase, socials). Verify that each link resolves and names the same entity.
 - A Wikidata item exists (via the Wikidata search API).
 - A Wikipedia article exists, where notable.
 - The brand name is consistent across the title, logo alt text, footer and profiles.
 - For local businesses, name, address and phone are identical across the site, GBP, Bing Places, Apple Business Connect and Yelp.
- **Rule:**
 - **Pass:** Organization markup with working `sameAs`, plus a Wikidata entry or Knowledge Panel, and consistent NAP.
 - **Warn:** partial.
 - **Fail:** conflicting names or NAP, or no Organization data at all.

### Group E: Structured data. Total weight 2

#### AI-017 Structured data is valid and matches the visible content
- **Ev.:** weak for AI citations. **W:** 2.
- **Evidence:**
 - The Ahrefs controlled difference-in-differences study (1,885 pages that added schema vs 4,000 controls) found: AI Overviews −4.6% (significant but small), AI Mode +2.4% (not significant), ChatGPT +2.2% (not significant). The raw correlation was 3x, which was confounding. 
 - SE Ranking: pages with FAQ schema averaged 3.6 citations vs 4.2 without.
 - User fetchers do not read JSON-LD (arXiv 2611.30546).
 - Google: "no special schema.org markup" is needed for AI features.
 - It still matters for rich results, product feeds and entity data.
- **Outside check:**
 - JSON-LD parses.
 - The types fit the page.
 - Values (price, rating, dates, author) **match the visible text**. Mismatches are a trust risk.
 - No markup for content that isn't visible.
- **Rule:**
 - **Pass:** valid and consistent.
 - **Warn:** minor errors.
 - **Fail:** contradicts visible content.

### Group F: Measurement. Total weight 3

#### AI-018 AI visibility is measured
- **Ev.:** n/a (process). **W:** 3.
- **What exists:**
 - **GSC Generative AI performance report** (all properties since 2026-08-31; shows clicks, impressions and CTR). It combines AIO and AI Mode, and includes an Insights card with impression share per query group in 20-point bands (groups with more than 100 impressions). It is **not available in the API or BigQuery** yet., 
 - **Bing Webmaster Tools AI Performance** (since 2026-02-10): citations, cited pages and grounding queries; Intents, Topics, Citation Share and Compare added June 2026., 
 - **AI referral tracking:** an analytics channel for referrers such as chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com and claude.ai, plus `utm_source=chatgpt.com`. Note: one report says ChatGPT referral attribution dropped about 46% from 2026-10-09 because of a tracking change **[unverified; single vendor]** 
 - **Log monitoring** per AI user agent.
- **Rule:**
 - **Pass:** GSC and BWT are verified, the AI referral segment exists, and logs or a CDN report are available.
 - **Warn:** only one of these.
 - **Fail:** none.

### Group G: Informational only (weight 0, reported but never scored)

#### AI-019 llms.txt
- **Ev.:** myth for citations. **W:** 0.
- **Evidence:**
 - Google: "You don't need to create new machine readable files, AI text files, markup, or Markdown... Google Search itself doesn't use them." 
 - Ahrefs (137K domains): 97% of llms.txt files got zero requests, and 96% of the fetches that did happen came from bots, mainly GPTBot and coding agents. 
 - SE Ranking (300K domains): about 10% adoption, no correlation with citations. 
 - Limy: citation bots almost never fetch it; IDE and coding agents do. 
 - Chrome Lighthouse 13.3 "Agentic Browsing" checks it. A 404 counts as N/A, and only server errors are flagged. 
- **Report:** whether it is present, its status, and whether it is valid Markdown. Recommend it only for developer-docs sites (coding agents read it). **Flag** a 5xx response for `/llms.txt`.

#### AI-020 Content-use and licensing signals
- **Ev.:** no effect on visibility. **W:** 0.
- **What to report:**
 - Cloudflare `Content-Signal: search=yes, ai-train=no`, plus any `use=` value.
 - The `__usage_ai-training` group.
 - RSL license, `ai.txt`, `noai`/`noimageai` meta tags.
 - Pay-per-crawl (402).
- **Why:** these state a policy. No vendor uses them as a ranking or citation signal. Google and Anthropic say they honor the training signal only.

#### AI-021 Bots and users get the same content (cloaking guard)
- **Ev.:** strong (Google spam policies). **W:** 0, but it **raises a red flag**.
- **Why it matters:** tools that serve "agent-optimised" versions at the edge (for example Scrunch AXP, ), Markdown content negotiation, or a UA switch can show bots different text than people see.
- **Outside check:** compare the main-content text from the AI-003 probes (bot UA vs browser). Report any difference of more than 20% that is not explained by a challenge page.
- **Report:** "content parity: ok / differs (review for cloaking risk)".

#### AI-022 Agent usability
- **Ev.:** medium for agents; none for citations. **W:** 0 in the visibility score; report it as a separate score.
- **What to report:** Lighthouse Agentic Browsing (a pass fraction, not 0–100; it covers WebMCP, accessibility tree, CLS and llms.txt); semantic buttons and links; no invisible overlays; forms that have labels. 
- **Why:** this matters for ChatGPT agent, Google-Agent and Claude computer use completing tasks, not for being cited.

**Weight check:** 10+8+8+8+4+3+2 (A = 43) + 8+5+2 (B = 15) + 8+6+4+3 (C = 21) + 12+4 (D = 16) + 2 (E) + 3 (F) = **100**.

---

## 2. Proposed scoring model

### 2.1 Three separate numbers (never blend them)

1. **AI Readiness (0–100).** What the site controls: access, eligibility, content, entity. Computed from AI-001 to AI-018.
2. **AI Visibility (measured).** Mention rate, citation rate and share of voice from prompt testing (section 3), plus GSC and BWT AI metrics. Report each with intervals. Do not convert it to 0–100 unless it is clearly labeled as a relative index.
3. **Agent usability (optional).** From AI-022. It is a separate concern.

This separation fixes a real flaw in public tools. MarTech notes that one "AI visibility score" hides whether the brand is merely mentioned or actually cited. And a site can be fully "ready" while invisible because it lacks third-party presence, or invisible to one engine because of a single CDN rule.

### 2.2 Formula

```
credit(check) = 1.0 pass | 0.5 warn | 0 fail | excluded if N/A or "inconclusive"
raw = 100 * Σ(weight * credit) / Σ(weight of checks scored)
score = min(raw, cap from gates)
confidence = share of scored weight backed by first-party data (GSC/BWT/logs/CDN)
 A ≥ 70% · B 40–70% · C < 40% (outside-only)
```

**Gates (caps):**
- **G1.** Googlebot or bingbot blocked on key templates (robots, edge, or GSC 403s): cap at 30 for the affected engine family, and print it first.
- **G2.** Site-wide `noindex`/`nosnippet`, or GSC Search generative AI = Exclude: cap at 40, and say "excluded from AIO/AI Mode by setting".
- **G3.** OAI-SearchBot, Claude-SearchBot and PerplexityBot are all blocked in robots or at the edge: cap at 60.
- **G4.** Main content missing from raw HTML on key templates (AI-004 fail): cap at 60.

### 2.3 Per-engine access matrix (shown above the score)

| Engine | robots | edge probe | meta/setting | status |
|---|---|---|---|---|
| Google AIO/AI Mode | Googlebot | Googlebot UA | nosnippet, GSC setting | open / blocked / unknown |
| Gemini app | Google-Extended | n/a | — |
| ChatGPT search | OAI-SearchBot (+ChatGPT-User) | both UAs | — |
| Claude | Claude-SearchBot (+Claude-User) | both UAs | — |
| Perplexity | PerplexityBot (+Perplexity-User) | both UAs | — |
| Copilot/Bing | bingbot | bingbot UA | noarchive/nocache |
| Apple | Applebot | Applebot UA | — |
| Amazon/Alexa | Amzn-SearchBot | UA | — |

This matrix is the most useful single output. It turns a vague score into "you are invisible to Perplexity because of X".

### 2.4 Why these weights

- **Access (43)** is the only area with vendor-documented, binary effects.
- **Content (21)** and **mentions (12)** carry the most explanatory power in the large studies. Retrieval match and earned media dominate (arXiv 2610.15033; Ahrefs 75K).
- **Schema (2)** and **llms.txt (0)** are where public tools over-weight most. The evidence does not support them as citation levers.
- Weights are a judgment call informed by the evidence. Say so in the report, and show the per-check results.

---

## 3. Prompt-testing method (is the brand mentioned or cited?)

### 3.1 Answers vary a lot: say so

- **SparkToro** (2,961 runs): less than a 1-in-100 chance that two runs return the same brand list, and about 1 in 1,000 for the same order. Aggregate appearance rates are still meaningful. 
- **Otterly** (252K answers, 520 prompts, 7 engines):
 - Brand mentions are more stable than citations.
 - Going from 10 to 100 prompts cut the spread of brand coverage by about 73%: the 90% range narrowed from 39–71% to 51–60%.
 - ChatGPT and AI Mode keep only about 25% of the previous day's sources; Perplexity keeps about 75%.
 - 48% of URLs were cited only once.
- **arXiv 2610.15033:**
 - The within-site citation pattern persists only partly. The share still shared after 2 weeks is 40% for ChatGPT, 47% for Gemini and 22% for Perplexity; after 10 weeks it is 14%, 29% and 0%.
 - ChatGPT shows position bias.
- **Location changes the sources cited** (arXiv 2610.24081): 
- **Treat visibility as a distribution, not a single number** (arXiv 2604.07585): 
- **Ranqo** (arXiv 2606.20065): the first run named household brands 73% of the time, mid-market brands 44% and niche brands 11%. A single run says little for smaller brands. 
- **Different AI surfaces cite different sources:**
 - AI Mode and AIO share only 13.7% of cited URLs. 
 - Only 38% of AIO citations rank in the top 10. 
 - ChatGPT cites about 15 sources per answer and Gemini about 3 (Semrush 2026). 

### 3.2 Prompt set

- **Size:** 30 prompts as a minimum for a quick audit; 50–100 for anything that will be tracked over time.
- **Mix:**
 - **Category or discovery, about 40%:** "best [category] for [use case/segment]", "top [service] in [city]".
 - **Problem or how-to, about 30%:** questions the site's content answers, so citation is possible.
 - **Comparison, about 15%:** "[brand] vs [competitor]", "alternatives to [competitor]".
 - **Brand, about 15%:** "what is [brand]", "is [brand] legit", "[brand] pricing", "[brand] reviews". These check how accurately the brand is described, not visibility.
- **Where prompts come from** (not invented):
 - GSC queries of 5+ words or phrased as questions.
 - GSC Insights query groups.
 - BWT AI Performance **grounding queries**. These are real AI queries; use them first when available.
 - People Also Ask.
 - Reddit thread titles in the niche.
 - Sales and support FAQs.
- Write prompts the way people type them. Include no brand name in the category, problem and comparison prompts, except the competitor's name in comparison prompts.
- Freeze the set and give each prompt an id. Never edit a prompt between waves; add new ones as new ids.

### 3.3 Engines and modes

- ChatGPT with search on, Google AI Mode, Google AI Overviews (record whether one was triggered at all), Gemini app, Perplexity, Copilot, and Claude with web search on.
- Optionally add a "no search" run per engine to separate what the model already knows from what it retrieves.
- **Consumer UI vs API:**
 - Engine APIs with search tools return different results from the consumer apps. Label API runs as a "proxy".
 - Automated scraping of consumer UIs may break the terms of service.
 - Runs can be manual (the user asks each engine and pastes answers into a sheet) or through an API; label which.
- **Hold constant:** country or location (use a VPN or location setting and record it), language, logged-out or a fresh account with memory and personalization off, and a new chat for every run.

### 3.4 Runs

- **Screening:** 3 runs per prompt per engine, in a single wave.
- **Baseline you can report:** at least 5 runs per prompt per engine, spread over at least 3 different days within about 2 weeks.
- **Tracking:** repeat the baseline protocol monthly with the same prompt ids, plus a wave after major site changes.
- **Interval example:** 50 prompts × 5 runs = 250 answers per engine. At a 30% mention rate, the Wilson 95% interval is about ±5.7 points if runs were independent. They are not: runs are clustered by prompt. So compute the rate per prompt and **bootstrap over prompts** to get the interval. Expect it to be wider than ±5.7.

### 3.5 Record (one row per answer)

`date, wave, engine, mode (search/no-search/AIO/AI Mode), model label shown, location, language, login state, prompt_id, prompt_type, run_no, aio_triggered (Google), brand_mentioned (Y/N), brand_position (rank in list, or null), brand_cited (own-domain URL linked: Y/N), cited_own_urls, all_cited_domains, competitors_mentioned, sentiment (pos/neutral/neg), factual_errors (free text), answer_text or screenshot path`

### 3.6 Metrics to report

Report each metric per engine, with a 95% interval bootstrapped over prompts:

- **Mention rate:** answers that mention the brand ÷ answers.
- **Citation rate:** answers that link the site ÷ answers. Also report citations that point to third-party pages about the brand.
- **Share of voice:** brand mentions ÷ all tracked-brand mentions.
- **Average position when mentioned.**
- **Top cited domains for the topic.** This feeds AI-015: these are the third-party pages to get onto.
- **Accuracy issues** in brand prompts: wrong prices, outdated facts. These feed AI-013 and AI-016.

**Interpreting changes:** call a change real only if the intervals do not overlap, or a two-proportion test clustered by prompt shows p < 0.05, **and** the change holds for 2 waves. Always print the run count and the date range.

---

## 4. Myths vs evidence

| Claim | Verdict | Evidence |
|---|---|---|
| "llms.txt helps you get cited by AI." | **Myth** for citations; useful for coding agents | Google says it doesn't use it. Ahrefs: 97% of files got zero requests. SE Ranking: no correlation. (Sources in AI-019.) |
| "Blocking GPTBot or ClaudeBot removes you from ChatGPT or Claude answers." | **Myth** | Training and search bots are separate tokens: OAI-SearchBot and Claude-SearchBot control answers. Docs in 0.1. |
| "Blocking Google-Extended removes you from AI Overviews." | **Myth**, but it does remove you from **Gemini-app** grounding | AIO and AI Mode are controlled by Googlebot, snippet controls and the GSC setting. |
| "Google-Extended is a crawler you'll see in logs." | **Myth** | It is a robots.txt token only. Crawling is done by Googlebot. |
| "Schema markup is required, or is the key, for AI citations." | **Myth / weak** | Ahrefs diff-in-diff found no meaningful lift. Google: "no special schema.org markup" is needed. User fetchers don't read JSON-LD. |
| "FAQ schema gets you into AI answers." | **Myth** (weak negative) | SE Ranking: 3.6 citations with it vs 4.2 without. No effect within a site (arXiv 2610.15033). |
| "AI crawlers render JavaScript like Google." | **Myth** | Vercel/MERJ; arXiv 2611.30546. Only Googlebot (for Gemini/AIO) and Applebot render JS. |
| "You must chunk content or rewrite it for AI." | **Mostly myth** | Google says no. C-SEO Bench: rewriting methods mostly fail. What helps is a clear answer early, matched to the question, which is good writing anyway. |
| "Question-format headings boost AI citations." | **Unsupported** | SE Ranking: question headings did slightly worse. Topical match matters more (arXiv 2610.15033). |
| "Changing the date makes content look fresh." | **Myth / risky** | Freshness correlates with *real* updates. Google warns against fake dates. |
| "You need to rank #1 to be cited." | **Partly true for AIO, weaker over time** | 38% of AIO citations rank in the top 10, down from 76%. ChatGPT draws widely beyond the top 10. |
| "robots.txt is fully respected." | **Partly true** | Day-one blocks work for most bots. Late blocks and Grok don't. User fetchers ignore robots. 40–53% of claimed AI traffic is spoofed. arXiv 2612.05667 |
| "If curl with a GPTBot UA works, GPTBot can reach you." | **Myth** | Edges verify IP and signature. A spoofed UA can produce both false positives and false negatives (0.6). |
| "Cloudflare's AI blocking only affects AI bots." | **Myth since 2026-09-15** | The Block settings apply to mixed-use crawlers (Googlebot, Bingbot, Applebot). |
| "Paywalls keep you out of AI answers." | **Myth** | More than 96% of NYT AIO citations point to paywalled pages. Soft paywalls leak to non-JS bots. |
| "A single AI visibility score or one prompt run tells you where you stand." | **Myth** | Under 1% of runs repeat the same brand list (SparkToro). Use many prompts and runs with intervals. |
| "Reddit is always the top AI source." | **Dated** | ChatGPT's Reddit citations fell from about 60% of sampled answers in early Aug 2025 to about 10% by mid-Sept 2025 (Semrush; cause not confirmed). Reddit still leads in Perplexity and AIO per Profound's 2024–25 data **[dated]**. |
| "Domain Authority / DR drives AI visibility." | **Weak** | DR correlated about 0.27, vs about 0.7 for branded mentions (Ahrefs 75K). Note that SE Ranking found referring domains to be its top factor, so links matter, but mentions matter more. |
| "Speed doesn't matter for AI." | **Probably false** | AI fetchers time out sooner than Googlebot (Smoot, directional; Oncrawl 499s). Speed is a fetch-reliability issue more than a ranking factor. |
| "Being cited in an AI Overview means losing clicks." | **Mixed** | Brands cited in an AIO see about 35% higher organic CTR than brands not cited, while CTR overall falls (Seer 2026). |
| "GEO studies prove 40% uplift from adding statistics." | **Overstated** | That result came from a sandbox (Aggarwal et al., KDD 2024). Real-engine benchmarks found most methods ineffective (C-SEO Bench). |

---

