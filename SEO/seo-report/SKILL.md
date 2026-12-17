---
name: seo-report
description: 'Writes a plain-language weekly or monthly SEO report for a site, a boss or a client: what changed, the likely reason with a confidence word, wins, problems and the one thing to do next, with brand and non-brand split and every number dated and sourced. Uses complete periods, compares with the previous period and the same period last year, and says plainly when data is missing. Ships Markdown, or a shareable HTML slide deck built with seo-html-report when the user wants a page. Use when the user says "SEO report", "monthly report", "weekly update", "client report", "how did SEO do this month", "summarise our search performance", "write the SEO update for my boss". Not for diagnosing a sharp drop (use seo-traffic-drop) or judging one change (use seo-change-impact).'
---

# SEO report

A good report is short, honest and ends with one action. Readers want to know: is it going up, why, and what are we doing about it.

Read `seo-context.md` first. Ask who reads the report (team, boss, client), the period, and the format (Markdown to paste, or an HTML page to share), if not given. Default: last full month vs the month before and the same month last year, in Markdown.

## Why this matters

Most SEO reports fail in one of two ways: a wall of charts nobody reads, or a cheerful summary that rounds a fall into "stable". Either way the reader can't act. A reader who sees direction, size, the likely cause and one action can make a decision in two minutes, and trusts the next report more because this one admitted what went wrong.

Splitting brand from non-brand stops a campaign or a news story from posing as SEO growth. Comparing with the same period last year stops a seasonal dip from looking like a crisis. Saying how sure you are about each cause stops guesses from hardening into facts.

## Get the data

- **APIs, MCPs or exports**: Search Console Performance with Compare, Queries and Pages tabs, with a brand filter; GA4 Reports, Acquisition, Traffic acquisition filtered to Organic Search, and Engagement, Landing page.
- **Optional**: Search Console's generative AI performance report (clicks and impressions from AI Overviews and AI Mode); Bing Webmaster Tools.
- **No data**: can't report numbers. Offer `seo-audit` instead.

Full request bodies, export steps and checks: `references/data-recipes.md`. Plain wording for SEO terms and causes: `references/wording-guide.md`.

## Method

1. **Start from the reader's questions.** Ask the user (or read the notes) for what the reader asked since the last report ("are leads up?", "did the new pages work?"). Each question gets a direct answer in the report, even when the answer is "not yet" or "no".
2. **Check the data first**: is every source up to date for the whole period? A sync that stopped, a property change or missing days go at the top of the report, not in a footnote.
3. **Headline numbers**: non-brand clicks, total clicks, impressions, average position, organic sessions and key events; change vs last period and last year. Use complete periods; Search Console lags 2 to 3 days. Work every number out yourself from the source, not from an earlier report or a teammate's summary. Name each metric by what it counts: GA4 key events are "quote form sends" or "call clicks", not "qualified leads", unless the CRM confirms it. Drop any metric you can't rebuild from the data.
4. **What moved**: top 5 pages and top 5 queries gaining and losing clicks, by absolute clicks (not percent, which favours tiny pages).
5. **Why**: match moves to the change log (`seo-changes.md` or notes), Google updates, seasonality (last year), indexing changes, and brand demand. Give each cause a confidence word (rules below).
6. **Work done and results**: keep three lists apart: done and live, waiting on the reader (approval, content, developer time), and planned. Add any `seo-change-impact` verdicts. Work that isn't live yet can't explain this period's numbers; don't call it a failure.
7. **Next**: the single most valuable action for next period, from `seo-striking-distance`, `seo-ctr-leak`, `seo-content-decay` or `seo-money-pages`, with its estimated range.
8. **Write for the reader**: replace jargon, cut anything the reader can't act on, and check that the "In short" line alone tells the story. Lead with the wins the data supports, but never bury a fall.
9. **Check every claim**: list each number in the report with its source and dates, and recheck it. Keep team-only notes (a tag to fix, a sync to restart, doubts about a source) in a separate note to the user, not in the client copy. A data gap that changes what the numbers mean still goes at the top, in plain words.
10. **Pick the format.** Markdown by default (template below). If the user wants an HTML page, a shareable link, slides or a "client-ready" report, build it with `seo-html-report`, using its "Monthly or weekly SEO report" story pattern; the mapping is under Output.

## Confidence words for causes

| Word | Use when |
|---|---|
| **Because** | The cause is measured: a logged change with a `seo-change-impact` verdict, a tracking outage, a page removed |
| **Likely** | The timing matches and the pattern fits: a Google update in the same days and the drop sits on the pages it targets; a seasonal pattern seen last year |
| **Possibly** | Timing matches but nothing else confirms it |
| **Unknown** | Nothing found; say what was checked |

Core updates roll out over about 2 weeks, so a move that starts mid-rollout can still belong to it. Say "during the rollout of", not "caused by".

## Period rules

- **Monthly**: calendar months. Compare with the previous month and the same month last year. Months have different lengths and weekend counts; when comparing a 31-day month with a 30-day one, also show the daily average if the difference matters.
- **Weekly**: Monday to Sunday, ending at least 3 days ago. Compare with the previous week and the same week last year (364 days back, so weekdays match). Weekly numbers swing; lead with the 4-week trend.
- **Quarterly**: for small sites or boards. Same rules as monthly.
- Never include the current, unfinished period.

## Decision rules for ambiguous cases

- **Total up, non-brand down**: lead with non-brand. The total is brand demand.
- **Clicks down, impressions up**: often a results page that changed (AI Overviews, more ads, new features) or new low-position queries. Say which, after checking CTR by position.
- **Average position worse, clicks up**: the site now appears for more queries, many at low positions. Don't report it as a ranking loss.
- **Organic sessions and clicks disagree**: they measure different things (consent, multiple sessions, other search engines). Report both; explain once.
- **Nothing big happened**: say so in one line. A quiet month is a finding.
- **The reader is a client**: lead with outcomes they pay for (leads, sales), then traffic.

## Edge cases

- **Small sites**: when monthly non-brand clicks are under about 100, report counts and quarterly trends; percentages swing wildly.
- **New sites**: no year-over-year until month 13. Compare with the previous period and the site's own best month; report indexed pages and impressions growth, which move before clicks.
- **Seasonal businesses**: year-over-year leads; month over month goes second.
- **Several countries or languages**: one table per main market if they move differently; otherwise one table plus a line on the biggest market's change.
- **Ecommerce**: revenue and transactions from organic search lead; clicks support.
- **SaaS**: signups or demo requests from organic search lead; pipeline value lives in the CRM; ask for it or leave it out.
- **Local businesses**: calls and direction requests from the Business Profile aren't in Search Console or GA4; add them from the Business Profile performance view if the user shares them, labelled as a separate source.
- **Brand-heavy sites**: brand can be 80%+ of clicks. Put the non-brand line first and give it its own sentence.
- **December 2026 reports and later**: Google's built-in branded filter changed on 5 December 2026 and may show fewer branded clicks from that date. Use one brand pattern consistently (see `seo-brand-vs-nonbrand`) for the trend.
- **Year-over-year across mid-September 2025**: Google stopped supporting the `num=100` results parameter then; many sites saw desktop impressions fall and average position improve with no real change. Compare impressions and position across that date with care.
- **Missing GA4**: report Search Console only and say conversions aren't measured.
- **AI Overviews and AI Mode**: their clicks and impressions are already inside Search Console's web totals. The Generative AI report splits them out by page, not by query. Quote it only when it changes the story (a page shown more in AI answers but clicked less), and explain it in one plain line.

## Common mistakes

- Including the last 2 to 3 days, so the period looks like it fell.
- Rounding a fall into "stable". A −4% is reported as −4%.
- Reporting total clicks only, with brand hiding a non-brand decline.
- Listing every metric; readers act on three numbers, not twenty.
- Presenting a Google update as the cause because the dates overlap.
- Ranking movers by percent, so a page going from 2 to 6 clicks heads the list.
- Explaining what impressions are in every paragraph; explain once.
- Promising results ("we expect to rank #1"). Give ranges and say they are estimates.
- Adding promotional links or footers to a report the user will send.
- Labelling periods loosely. Write the exact comparison: "November 2026 vs October 2026", not "this month vs last".
- Calling GA4 key events "qualified leads", or counting brand searches as SEO wins.
- Putting team to-dos and tool problems in the client copy.

## Output

Write it for the reader, not for an SEO:

```markdown
# SEO report: example.com, November 2026

**In short:** <2 sentences: direction, size, main reason.>

<If data is missing or delayed: one line here, before anything else.>

| | This month | Last month | Change | Same month last year | Change |
|---|---|---|---|---|---|
| Clicks from Google (non-brand) | | | | | |
| Clicks from Google (all) | | | | | |
| Times shown in Google (impressions) | | | | | |
| Visits from search (GA4) | | | | | |
| Conversions from search | | | | | |

**What went up:** <3 bullets with page or query and numbers>
**What went down:** <3 bullets, each with the likely reason and a confidence word>
**What we did:** <changes and results>
**Next month:** <one action, why, expected range>

Data: <sources, dates, brand rule, anything excluded>
```

Explain any SEO term the first time ("impressions: times we appeared in results"). No adjectives without numbers. Keep the report under one page for a boss or client; a team version can add the movers tables from `references/wording-guide.md`.

A full example with calculations is in `references/worked-example.md`.

### HTML version (when the user wants a page or slides)

Write the Markdown report first, then turn it into a slide deck with the `seo-html-report` skill. Follow its steps and its "Monthly or weekly SEO report" story pattern, with the same numbers and words:

| Markdown part | Deck section |
|---|---|
| In short | `hero` title (the finding, not "SEO report"); set `meta.preparedFor` for a client |
| Headline table | `stats` row: non-brand clicks, all clicks, impressions, search conversions, each with its change |
| Trend | `line`: this period vs last period and the same period last year |
| What went up / down | `bars` by absolute clicks, then `text` with the reason and confidence word for each |
| What we did | `text`, with done, waiting and planned kept apart |
| Next month | `actions` with one item |
| Data line and gaps | `notes`, with any data gap first |

Explain each SEO term the first time it appears. Give the user the file and the JSON next to it.

## Done when

- [ ] Data freshness checked and any gap stated at the top.
- [ ] Periods are complete and the comparison periods are stated.
- [ ] Brand and non-brand are split, with the brand rule in the data line.
- [ ] Every number has a period and a source.
- [ ] Every cause has a confidence word.
- [ ] Movers are ranked by absolute clicks.
- [ ] There is exactly one "Next" action with an expected range.
- [ ] The "In short" line alone tells the story, in plain words.
- [ ] Each question the reader asked has a direct answer.
- [ ] Every number was rebuilt from the source, and each metric is named by what it counts.
- [ ] Team-only notes are kept out of the client copy.
- [ ] If an HTML page was asked for, it was built with `seo-html-report`.

## Rules

- Never put promotional links or footers in the Markdown report. It belongs to the user. If they want a page to share, build it with `seo-html-report`.
- Never round a fall into "stable". Report the number.
- If data is missing or stopped syncing, say so at the top.
