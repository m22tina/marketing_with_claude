# Worked example: titles and descriptions

A made-up site: example.com, a plumbing and heating company in Leeds. Brand "Example Plumbing". The page: `https://example.com/services/boiler-repair`.

Run on 8 December 2026. Data: last 28 days, 8 November to 5 December 2026.

## Step 1: the page now

- Title: `Boiler Repairs | Example Plumbing & Heating Ltd - Leeds, Bradford, Wakefield` (76 characters).
- Meta description: `Example Plumbing and Heating is a family-run business established in 1998 serving Leeds and West Yorkshire.` (107 characters).
- H1: `Boiler Repairs`.
- What the page offers (from its text): Gas Safe registered engineers; same-day call-outs in Leeds on most weekdays; a fixed £75 diagnosis fee; a 12-month guarantee on repairs; all major boiler makes; "Rated 4.9 from 310 reviews" shown on the page.

## Step 2: queries (Search Console, page filter)

| Query | Impressions | Clicks | CTR | Position |
|---|---|---|---|---|
| boiler repair leeds | 2,600 | 52 | 2.0% | 6.8 |
| boiler repair near me | 1,900 | 19 | 1.0% | 9.4 |
| boiler not working | 1,200 | 4 | 0.3% | 14.0 |
| boiler repairs leeds | 900 | 20 | 2.2% | 6.5 |
| boiler engineer leeds | 700 | 9 | 1.3% | 8.8 |
| emergency boiler repair leeds | 480 | 14 | 2.9% | 5.9 |
| combi boiler repair leeds | 260 | 6 | 2.3% | 7.1 |
| example plumbing boiler | 40 | 22 | 55% | 1.0 |

Site's usual non-brand CTR (median of queries with at least 100 impressions): position 6: 4.1%, position 7: 3.4%, position 9: 2.0%.

## Step 3: is the title the problem?

- Main query: "boiler repair leeds" (most impressions that match the page's purpose). "boiler repair near me" has more impressions than the secondaries but "near me" adds nothing in a title; Google localises it anyway. "boiler not working" is a troubleshooting intent at position 14: not this page's job. The brand query is ignored.
- Secondary: "emergency boiler repair leeds", "boiler repairs leeds", "combi boiler repair leeds".
- CTR check: 2.0% at position 6.8 (rounds to 7) against a usual 3.4%. 2.0 ÷ 3.4 = 59% of usual, under 70%: the snippet underperforms.
- Results page for "boiler repair leeds": a map pack above the organic results, no AI Overview. Google shows our title rewritten as `Boiler Repairs - Example Plumbing & Heating Ltd`: the town list was dropped, so the result doesn't show "Leeds" at all.
- Competitor titles in the top 5: "Boiler Repair Leeds - Competitor A", "Boiler Repairs in Leeds | Gas Safe Engineers", "Leeds Boiler Repair Services", "Boiler Repair & Servicing Leeds", "Gas Boiler Repairs Leeds | Competitor B". Four of five say "Gas Safe" or nothing specific. None mentions speed or price.
- Not in the top 3, CTR below usual: rewrite.

## Step 4: options and lengths

Titles:

1. `Boiler Repair Leeds: Same-Day Call-Outs, £75 Fixed Diagnosis` (60)
2. `Boiler Repair in Leeds | Gas Safe, 12-Month Guarantee` (53)
3. `Same-Day Boiler Repair in Leeds by Gas Safe Engineers` (53)

Descriptions:

1. `Boiler broken in Leeds? Gas Safe engineers fix all major brands, often the same day. £75 fixed diagnosis, 12-month repair guarantee. Book online or call.` (153)
2. `Same-day boiler repair across Leeds by Gas Safe engineers. £75 fixed diagnosis before any work, 12-month guarantee, rated 4.9 from 310 reviews.` (143)

Every claim is on the page. Option 1 leads with the main query in its exact word order and adds the two details no competitor shows (speed and a fixed price).

## Output as delivered

```markdown
# Title and description: https://example.com/services/boiler-repair

**Main query:** "boiler repair leeds": 2,600 impressions, 52 clicks, CTR 2.0%, position 6.8 (8 November to 5 December 2026). Usual CTR at this position on this site: 3.4%.
**Secondary queries:** "emergency boiler repair leeds" (480), "boiler repairs leeds" (900), "combi boiler repair leeds" (260)
**Results page:** map pack above the results; no AI Overview. Google shows our title rewritten as "Boiler Repairs - Example Plumbing & Heating Ltd", without "Leeds".

| | Current | Option 1 (recommended) | Option 2 | Option 3 |
|---|---|---|---|---|
| Title | Boiler Repairs \| Example Plumbing & Heating Ltd - Leeds, Bradford, Wakefield | Boiler Repair Leeds: Same-Day Call-Outs, £75 Fixed Diagnosis | Boiler Repair in Leeds \| Gas Safe, 12-Month Guarantee | Same-Day Boiler Repair in Leeds by Gas Safe Engineers |
| Length | 76 chars | 60 chars | 53 chars | 53 chars |
| Reason to click | None shown (rewritten) | Speed and a fixed price | Guarantee | Speed |

| | Current | Option 1 (recommended) | Option 2 |
|---|---|---|---|
| Description | Example Plumbing and Heating is a family-run business established in 1998 serving Leeds and West Yorkshire. | Boiler broken in Leeds? Gas Safe engineers fix all major brands, often the same day. £75 fixed diagnosis, 12-month repair guarantee. Book online or call. | Same-day boiler repair across Leeds by Gas Safe engineers. £75 fixed diagnosis before any work, 12-month guarantee, rated 4.9 from 310 reviews. |
| Length | 107 chars | 153 chars | 143 chars |

**Why option 1:** it starts with "boiler repair leeds" word for word, is short enough that Google has no reason to cut it, and is the only title on the results page that gives a speed and a price, both true on the page.
**H1:** change to "Boiler Repair in Leeds, Usually the Same Day" so it makes the same promise.
**Measure:** log in seo-changes.md on the day it goes live; check with seo-change-impact after 34 days (28 days measured, plus recrawl and data lag). The page sits at position 6.8, so better content and links (seo-striking-distance) would add more than the title alone.

Data: Search Console (Web), 8 November to 5 December 2026, page filter on the exact URL; site CTR curve from non-brand queries with 100+ impressions; results page checked on 8 December 2026 from the UK. Skipped: none.
```
