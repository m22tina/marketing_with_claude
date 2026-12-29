# AI search visibility: worked example

A made-up project-management SaaS at `example.com`. Competitors in `seo-context.md`: `example.net` and `example.org`. Data: bot visits from the CDN, GA4, Search Console. Period: 2026-11-08 to 2026-12-05 (28 days) unless stated.

## Input

**robots.txt** (the block of AI tokens was pasted from a template last spring)
```
User-agent: GPTBot
User-agent: CCBot
User-agent: OAI-SearchBot
User-agent: Google-Extended
Disallow: /

User-agent: *
Disallow: /app/
```

**Bot visits (28 days)**

| Bot | Kind | Requests | URLs | Status mix |
|---|---|---|---|---|
| Googlebot | search | 41,200 | 1,980 | 98% 200 |
| Bingbot | search | 6,900 | 1,140 | 97% 200 |
| ClaudeBot | training | 2,310 | 820 | 99% 200 |
| PerplexityBot | ai | 1,420 | 390 | 99% 200 |
| ChatGPT-User | ai | 1,180 | 260 | 100% 200 |
| Claude-SearchBot | ai | 640 | 210 | 99% 200 |
| Perplexity-User | ai | 410 | 150 | 100% 200 |
| OAI-SearchBot | ai | 0 | 0 | |
| GPTBot | training | 0 | 0 | |

**Key pages: fetches by AI answer bots and user fetchers vs visits from AI tools (GA4)**

| Page | AI bot fetches | AI referrals | Google AI impressions (90 days) |
|---|---|---|---|
| /blog/agile-vs-waterfall | 212 | 148 | 18,400 |
| /templates/project-timeline | 96 | 61 | 2,100 |
| /pricing | 188 | 9 | 0 |
| /features/gantt-charts | 140 | 4 | 1,250 |
| /compare/example-net | 12 | 0 | 0 |
| /blog/what-is-a-raci-chart | 174 | 2 | 9,800 |

**AI referrals by tool (GA4, 28 days):** chatgpt.com 286 sessions, 14 key events; perplexity.ai 92 sessions, 6; gemini.google.com 41, 1; claude.ai 33, 3; copilot.microsoft.com 12, 0. Total 464 sessions, 24 key events.

**404s sent by AI tools (90 days):** `/blog/agile-vs-scrum-guide` 37 sessions (ChatGPT, Perplexity); `/pricing/teams` 22 sessions (ChatGPT).

**Quotability reads**

| Page | First 3 sentences | Facts | Headings | Tables or lists | Author and date | Raw HTML | Facts agree with the rest of the site |
|---|---|---|---|---|---|---|---|
| /blog/agile-vs-waterfall | Direct definition and a one-line verdict | Steps, durations | Questions | Comparison table | Named author, updated Oct 2026 | Yes | Yes |
| /pricing | Plan names only | Prices hidden behind a toggle rendered by JavaScript | Plan names | Feature grid as images | None | Prices missing | Yes (plan names match) |
| /features/gantt-charts | Marketing tagline | Few | Slogans | One list | None | Yes | Yes |
| /compare/example-net | Story about switching | Some prices | Slogans | No table | Dated Jan 2025 | Yes | No: quotes 2025 prices that differ from /pricing |
| /blog/what-is-a-raci-chart | Starts with a history of the term | Definitions | Questions | One table | Author, no date | Yes | Yes |

**Prompt check (2026-12-08, US, signed out)**

| # | Question | Where | Cited sources / top results | example.com? |
|---|---|---|---|---|
| 1 | best project management software for small teams | AI Overview | review site A, example.net, forum thread, listicle B | No |
| 2 | best project management software for small teams | ChatGPT | review site A, listicle B, example.org | No |
| 3 | example.net alternatives | AI Overview | review site A, example.org/compare, listicle C | No |
| 4 | example.net alternatives | Perplexity | review site A, forum thread, example.org | No |
| 5 | agile vs waterfall | AI Overview | example.com/blog/agile-vs-waterfall, encyclopedia, university page | Yes |
| 6 | how much does project management software cost | AI Overview | listicle B, review site A, example.net/pricing | No |
| 7 | what is a RACI chart | AI Overview | encyclopedia, example.org, consulting blog | No |
| 8 | gantt chart template free | AI Overview | example.com/templates/project-timeline, spreadsheet vendor | Yes |
| 9 | is example.com good for agencies | ChatGPT | review site A, example.com/pricing | Yes |
| 10 | example.com vs example.net | AI Overview | example.net/compare, review site A | No |

## Calculations

- **OAI-SearchBot**: blocked by name in robots.txt; zero visits confirms it. ChatGPT-User still fetches pages (1,180 requests) because users paste links, but ChatGPT search can't index the site.
- **Fetch-to-referral ratio** (fetches ÷ referrals): agile-vs-waterfall 1.4 and the template 1.6 (read and cited). Pricing 21, gantt-charts 35, RACI chart 87: read often, rarely sent visitors.
- **Quotability** (7 checks): agile-vs-waterfall 7; RACI chart 5 (answer not first, no date); gantt-charts 3; compare page 2 (old prices that contradict /pricing); pricing 1 (prices not in raw HTML).
- **Prompt check**: present in 3 of 10, all informational or brand. Review site A appears in 7 of 10 and listicle B in 3 of 10; example.com is in neither.
- **AI-sent 404s**: 59 sessions in 90 days to two URLs that never existed.

## Output (as delivered)

# AI search visibility: example.com
Checked: 2026-12-08. Sources: robots.txt, 10 pages read, bot visits (2026-11-08 to 2026-12-05), GA4 (same dates; 404s over 90 days), Search Console Generative AI (2026-09-06 to 2026-12-05), prompt check (10 questions, 2026-12-08, US).

**Summary:** AI tools can reach most of the site, but robots.txt blocks OAI-SearchBot, so ChatGPT search can't index any page; that's the first fix, and the pricing page needs its prices in plain HTML.

## Access
| Bot | Purpose | Allowed in robots.txt? | Visits seen (last 30 days) |
|---|---|---|---|
| OAI-SearchBot | ChatGPT search index | **No (blocked by name)** | 0 |
| GPTBot | OpenAI training | No (blocked) | 0 |
| CCBot | Common Crawl training | No (blocked) | Not seen |
| Google-Extended | Gemini training and Gemini app grounding token | No (blocked); no effect on AI Overviews or AI Mode, but the Gemini app won't ground answers on the site | n/a (token) |
| ChatGPT-User | Fetch for a ChatGPT user | Yes | 1,180 |
| Claude-SearchBot | Claude search index | Yes | 640 |
| ClaudeBot | Claude training | Yes | 2,310 |
| PerplexityBot | Perplexity index | Yes | 1,420 |
| Perplexity-User | Fetch for a Perplexity user | Yes | 410 |
| Bingbot | Bing, Copilot | Yes | 6,900 |
| Googlebot | Google, AI Overviews, AI Mode | Yes | 41,200 |

## AI referrals
| AI tool | Sessions | Key events | Top landing pages |
|---|---|---|---|
| ChatGPT | 286 | 14 | /blog/agile-vs-waterfall, /templates/project-timeline |
| Perplexity | 92 | 6 | /blog/agile-vs-waterfall |
| Gemini | 41 | 1 | /templates/project-timeline |
| Claude | 33 | 3 | /pricing |
| Copilot | 12 | 0 | /blog/agile-vs-waterfall |

These are a floor: some AI apps don't pass a referrer.

## Fetched vs visited (key pages)
| Page | AI bot fetches | AI referrals | Google AI impressions (90 days) | Reading |
|---|---|---|---|---|
| /blog/agile-vs-waterfall | 212 | 148 | 18,400 | Cited and visited. Keep as is; it's the recipe |
| /templates/project-timeline | 96 | 61 | 2,100 | Cited and visited |
| /pricing | 188 | 9 | 0 | Read, rarely cited: prices aren't in the HTML |
| /blog/what-is-a-raci-chart | 174 | 2 | 9,800 | Shown in AI Overviews, rarely clicked: answer isn't first |
| /features/gantt-charts | 140 | 4 | 1,250 | Read, not cited: no specific facts |
| /compare/example-net | 12 | 0 | 0 | Barely read; out of date |

## Quotability
| Page | Answer first? | Specific facts? | Question headings? | Tables or lists? | Dated and attributed? | In raw HTML? | Facts agree? | Score | Fix |
|---|---|---|---|---|---|---|---|---|---|
| /blog/agile-vs-waterfall | Yes | Yes | Yes | Yes | Yes | Yes | Yes | 7 | None |
| /blog/what-is-a-raci-chart | No | Yes | Yes | Yes | No date | Yes | Yes | 5 | Open with a two-sentence definition; add the updated date |
| /compare/example-net | No | Partly | No | No | Old (Jan 2025) | Yes | No | 2 | Rebuild with a comparison table and "choose them if / choose us if", using today's prices |
| /features/gantt-charts | No | No | No | Yes | No | Yes | Yes | 3 | State limits, plan, export formats and setup time in the first paragraph |
| /pricing | No | No (images, toggle) | No | No | No | No | Yes | 1 | Put each plan's price, users and limits in HTML text and a table |

## Prompt check
| Question | Sources cited / top results | example.com cited? |
|---|---|---|
| best project management software for small teams (AI Overview, ChatGPT) | review site A, listicle B, example.net, example.org | No |
| example.net alternatives (AI Overview, Perplexity) | review site A, example.org/compare, listicle C | No |
| agile vs waterfall (AI Overview) | example.com, encyclopedia, university page | Yes |
| how much does project management software cost (AI Overview) | listicle B, review site A, example.net/pricing | No |
| what is a RACI chart (AI Overview) | encyclopedia, example.org, consulting blog | No |
| gantt chart template free (AI Overview) | example.com/templates/project-timeline, spreadsheet vendor | Yes |
| is example.com good for agencies (ChatGPT) | review site A, example.com/pricing | Yes |
| example.com vs example.net (AI Overview) | example.net/compare, review site A | No |

One run per question on one day; treat it as a sample. All 8 AI Overview searches showed one, so none were left out as "not triggered". Before acting on questions 1 and 3, rerun them on another day.

## Top 5 changes
1. **Unblock OAI-SearchBot**: remove `User-agent: OAI-SearchBot` from the blocked group in robots.txt. Keep GPTBot and CCBot blocked if you don't want training use; that's a separate choice.
2. **Redirect the two URLs AI tools invent**: 301 `/blog/agile-vs-scrum-guide` to `/blog/agile-vs-waterfall` and `/pricing/teams` to `/pricing` (59 sessions in 90 days).
3. **Put pricing in plain HTML**: each plan's price, seats and limits as text and a table, plus "who it's for" in one line each.
4. **Rewrite the openings of the RACI and Gantt pages** in the agile-vs-waterfall pattern: a two-sentence answer, then specifics, a table and a dated byline.
5. **Get onto review site A and listicle B**: they appear in 7 and 3 of the 10 answers. Complete the review-site profile, ask current customers for reviews, and send listicle B's author the updated comparison data.

## Not measured
- AI Mode and AI Overview impressions by query: Search Console's Generative AI report has no query breakdown.
- Search Console's "Search generative AI" setting: needs the owner's login; it's probably on include, since the site gets AI Overview impressions.
- Copilot citations: Bing Webmaster Tools' AI Performance report wasn't available to us; the owner can check it.
