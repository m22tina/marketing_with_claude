# Worked example: example.com

A made-up project management SaaS. The finished report data is `example-report.json`; this file shows how the findings and scores were worked out.

## Intake

- Sells project management and time tracking to small agencies. Money pages: `/pricing` and the 9 pages under `/features/`.
- Recent change: a redesign in 2025 that moved the blog.
- Data: a Search Console Pages export (28 days). No GA4, no logs.
- Tools: a shell with `curl` and a headless browser.

## What was read

- robots.txt, `sitemap.xml` (190 URLs), and a crawl from the homepage: 212 HTML pages, 1,840 internal links.
- Platform: `/_next/static/` and `x-vercel-id` → Next.js on Vercel. Cloudflare in front (`cf-ray`).
- Templates: home (1), features (9), pricing (1), blog posts (164), tag pages (12), other pages (25).
- Rendered: all 9 feature pages, pricing, the homepage, 5 blog posts, 2 tag pages.
- Bot probes: the homepage, `/pricing`, `/features/invoicing` and one blog post, as a browser and 8 bot user agents.

## Findings, worked out

| # | Finding | Evidence | Base | Scaled | Reach | Effort |
|---|---|---|---|---|---|---|
| 1 | Feature pages send `X-Robots-Tag: noindex` | Header on all 9 `/features/*` responses | critical | critical (money template) | 1.0 | 1 |
| 2 | Feature text only after JavaScript | Raw HTML 0 words, rendered 1,140; empty `<div id="root">` | high | high (money template) | 1.0 | 3 |
| 3 | 41 internal links through redirect chains, 6 to 404 | Crawl: 41 of 1,840 links hit a 3xx, 6 end in 404 | medium (2+ hops) | high: 3 of the dead links are on top-20 posts | 0.4 | 2 |
| 4 | Perplexity blocked at the firewall | PerplexityBot: `403`, `cf-mitigated: challenge`; browser: `200` | AI check | — | — | 1 |
| 5 | 12 tag pages, duplicate titles, no text | All titled "Blog \| Example", 0 words of their own | medium | medium | 0.4 | 2 |
| 6 | Pricing has no product markup | No `Product`/`Offer` JSON-LD in raw or rendered HTML | low | low | 0.7 (money page) | 2 |
| 7 | No llms.txt | `/llms.txt` returns 404 | tip | tip | — | — |

Also on pricing: no meta description (low, money page → reach 0.7). The homepage title runs to 76 characters: shown as a SERP preview note only (title length is not scored; see `not-issues.md`).

## SEO health score

Area scores, starting at 100 and subtracting severity points × reach:

| Area | Weight | Findings | Score |
|---|---|---|---|
| Crawling and indexing | 30 | #1: 45 × 1.0 | 55 |
| Rendering | 12 | #2: 22 × 1.0 | 78 |
| Links and redirects | 12 | #3: 22 × 0.4 = 8.8 | 91 |
| Titles and content | 18 | #5: 9 × 0.4 = 3.6; no meta description: 3 × 0.7 = 2.1 | 94 |
| Speed and mobile | 12 | none (field data passes) | 100 |
| Structured data | 6 | #6: 3 × 0.7 = 2.1 | 98 |
| Trust and site type | 10 | none | 100 |

Weighted: (55×30 + 78×12 + 91×12 + 94×18 + 100×12 + 98×6 + 100×10) ÷ 100 = **81.6**.

Gates: a money template can't be indexed (S3, cap 40), and its main content is missing from the raw HTML (S4, cap 70). The lowest cap wins: **SEO health 40, "At risk"**.

After fixing #1 only: crawling and indexing goes to 100, the weighted score to 95.1, but S4 still caps it at **70**. After #2 as well: about **95**. That is the cap banner's "can rise to 70 … about 95".

## AI visibility readiness score

From `ai-readiness.md` (pass 1, warn 0.5, fail 0; checks that couldn't run are dropped):

| Check | Weight | Result | Points |
|---|---|---|---|
| AI-001 Googlebot and bingbot reach the site | 10 | pass | 10 |
| AI-002 AI search bots allowed in robots.txt | 8 | pass | 8 |
| AI-003 Firewall lets AI search bots through | 8 | fail (PerplexityBot 403) | 0 |
| AI-004 Content in raw HTML | 8 | warn (blog yes, features no) | 4 |
| AI-005 Search Console AI setting | 4 | can't check: dropped | — |
| AI-006 User fetchers | 3 | warn (Perplexity-User 403) | 1.5 |
| AI-007 Training policy deliberate | 2 | warn (Google-Extended blocked) | 1 |
| AI-008 Indexed and snippet-eligible | 8 | warn (features noindex) | 4 |
| AI-009 Fast, small responses | 5 | pass | 5 |
| AI-011 Answers early, headings match questions | 8 | pass | 8 |
| AI-012 Extractable facts | 6 | warn (prices only in JavaScript) | 3 |
| AI-013 Freshness | 4 | pass | 4 |
| AI-014 Original expertise | 3 | pass | 3 |
| AI-015 Third-party mentions | 12 | warn (2 of 6 category lists) | 6 |
| AI-016 Entity consistency | 4 | pass | 4 |
| AI-017 Structured data matches page | 2 | pass | 2 |
| AI-018 AI visibility measured | 3 | warn (Search Console only) | 1.5 |

65 of 94 possible points = **69**. No gate applies (AI-004 is a warn, not a fail, because blog posts are complete in raw HTML).

## Fix order

priority = impact × reach ÷ effort (impact doubled on money pages):

| # | Impact | × money | Reach | Effort | Priority |
|---|---|---|---|---|---|
| 1 noindex | 10 | 20 | 1.0 | 1 | 20.0 |
| 4 Perplexity | 3 (medium) | 3 | 1.0 (site-wide) | 1 | 3.0 |
| 2 JavaScript | 6 | 12 | 1.0 | 3 | 4.0 |
| 3 links | 6 | 6 | 0.4 | 2 | 1.2 |
| 5 tag pages | 3 | 3 | 0.4 | 2 | 0.6 |
| 6 markup | 1 | 2 | 0.7 | 2 | 0.7 |

Order: 1, 2, 4, 3, 6, 5 (numbers here are discovery order; the report renumbers findings in fix order). AI readiness findings join the same queue as SEO findings, so the Perplexity block (10 minutes, whole site) is the third fix, ahead of the redirected links.
