# Scoring, severity and fix order

Two scores, never blended: **SEO health** (can search engines reach, index and understand the site, and do visitors get a good page) and **AI visibility readiness** (can answer engines reach, read and quote it; the model is in `ai-readiness.md` section 2). A score is a summary for triage. The fix queue is what people act on.

## 1. Severity of one finding

Set the base severity from the check's rule (the **Severity** column in the check files), using these meanings:

| Severity | Meaning | Examples |
|---|---|---|
| **critical** | Stops search engines crawling or indexing the site, the homepage or a whole money template; a manual action, hacked content or malware; the site is unreachable | `noindex` on `/pricing`; robots.txt `Disallow: /`; Googlebot gets 403; Japanese keyword hack |
| **high** | Removes or seriously weakens indexing, ranking or rich results for a template or for important pages; field Core Web Vitals fail on main templates | Feature pages only render with JavaScript; canonicals to a staging host; product pages missing from the sitemap and links |
| **medium** | A mixed or weak signal, wasted crawling, or lower click-through on a set of pages; worth fixing, not urgent | Redirect chains in internal links; duplicate titles across a template; thin tag pages indexed |
| **low** | Polish; goes in the appendix | Missing alt text on a few images; a self-canonical missing |
| **tip** | Not an issue; optional idea or a common myth explained | No llms.txt; title over 60 characters |

**Scale it** after setting the base:
- Raise one level when it affects at least 20% of indexable URLs, the homepage, a money page, or any of the top 20 pages by clicks.
- Lower one level when it affects under 1% of indexable URLs and none of those pages.
- Never above critical or below low. A template problem counts once, with the URL count shown.

**Confirm intent** instead of guessing when something may be deliberate: a `noindex` on a thank-you page, a blocked `/cart/`, staging behind `noindex`, a blocked training bot. Mark it "check this is intended" with medium at most, unless it hits a money page.

## 2. SEO health score (0–100)

### Areas and weights

| Area | Weight | What's in it (check categories) |
|---|---|---|
| Crawling and indexing | 30 | CRAWL, IDX, CANON, SMAP, staging copies |
| Rendering | 12 | JS |
| Links and redirects | 12 | REDIR, LINK, URL |
| Titles and content | 18 | META, CONT, IMG, VID, SOC |
| Speed and mobile | 12 | CWV, MOB, SEC (HTTPS only) |
| Structured data | 6 | SD |
| Trust and site type | 10 | EEAT, SPAM, LOCAL, ECOM, NEWS, SAAS, I18N, MIGR |

A11Y, security headers, logs and backlinks are reported but not scored in SEO health (put accessibility under its own note). AI checks go in the AI readiness score.

### Area score

Start each area at 100 and subtract for each finding in it:

| Severity | Points off |
|---|---|
| critical | 45 |
| high | 22 |
| medium | 9 |
| low | 3 |
| tip | 0 |

Multiply the points by the finding's **reach**:

| Reach | Factor |
|---|---|
| Half or more of the pages it applies to, the homepage, or a money template | 1.0 |
| 10–50% of those pages, or any money page | 0.7 |
| Under 10% | 0.4 |
| One page that isn't a money page | 0.25 |

An area can't go below 0. If none of an area's checks could be run, the area is **not measured**: leave it out and share its weight across the others. Never count "not measured" as 0.

**Overall** = the weighted average of the measured areas, rounded to a whole number.

### Caps (gates)

Some problems make a high score a lie. Apply the lowest cap that fits and say why in the report's cap banner, with the fix that lifts it:

| Gate | Condition | Cap |
|---|---|---|
| S1 | The whole site can't be indexed: robots.txt `Disallow: /` for Googlebot, site-wide `noindex`, Googlebot blocked at the firewall, or the site is down | 10 |
| S2 | A manual action, hacked pages or malware | 30 |
| S3 | The homepage or a money template can't be indexed (noindex, robots block, 4xx/5xx, canonical to another site, firewall block for Googlebot) | 40 |
| S4 | Main content of a money template is missing from the raw HTML and Google's rendered view isn't confirmed | 70 |

### Grade words

| Score | Word |
|---|---|
| 90–100 | Strong |
| 75–89 | Good |
| 50–74 | Needs work |
| 0–49 | At risk |

Under the score, always show: pages read, whether pages were rendered, which data was used, how many checks ran vs couldn't, and any cap. Scores from other tools use different rules; don't compare them.

### Estimated score after fixes

For the cap banner and the top fixes, recompute the score with the finding removed ("Remove the header and the score can rise to about 78"). Round to the nearest whole number and say "about".

## 3. Fix order

Rank every finding (not tips) by:

**priority = impact × reach ÷ effort**

- **Impact**: critical 10, high 6, medium 3, low 1. Double it when the finding touches a money page. With Search Console data, use the clicks or impressions at stake instead where you can: the affected pages' impressions in the last 28 days, banded (under 100 = 1, 100–1,000 = 3, 1,000–10,000 = 6, over 10,000 = 10).
- **Reach**: the factor from the table above.
- **Effort**: 15 minutes or a setting = 1; an hour or two = 2; a day or two of development = 3; a rebuild, migration or content project = 5.

Ties: the higher severity first, then the earlier stage (reach → render → index → understand → experience).

**Group by cause.** One template or setting that causes 300 broken pages is one finding with "affects 300 pages", not 300 findings. Fixes that depend on each other say so ("after server rendering").

For the impact × effort chart, map impact to 0–10 (the impact number above, capped at 10) and effort to 0–10 (effort × 2).

## 4. Owners

Give every finding an owner so the reader can hand it off: **Developer** (server, templates, headers, rendering, redirects), **Content** (titles, copy, internal links in posts, alt text), **Marketing** (listings, reviews, mentions, Business Profile), **You** (settings in Search Console, Bing, Cloudflare and the CMS that the site owner can change without a developer).

## 5. What not to score

Leave out everything in `not-issues.md`. Leave out checks you couldn't run. Leave out findings with no evidence. All three go in the report's fine print, so the reader knows what was skipped and why.
