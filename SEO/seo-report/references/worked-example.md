# Worked example: SEO report

A made-up site: example.com, a plumbing and heating company in Leeds. The reader is the owner. Period: November 2026, written on 8 December 2026. All site figures are invented for this example. The Google update dates are real (Google Search Status Dashboard).

From `seo-context.md`: brand pattern `(?i)\bexample\s?plumbing\b`; conversions are quote requests and call clicks (GA4 key events). From `seo-changes.md`:

```
2026-10-20 | /services/emergency-plumber | Added response times, areas covered and 6 reviews | Position 6, converts well | emergency plumber leeds | /services/(blocked-drains|boiler-repair) | 2026-11-23: WORKED (likely), net clicks +31%
2026-11-03 | /areas/* | Site update broke /areas/headingley (404) until 8 Nov | bug | n/a | n/a |
```

## Step 1: data check

- Search Console: data through 5 December; November complete.
- GA4: observed through 7 December; November complete.
- No property, tracking or consent change in the period.

## Step 2: headline numbers

| Metric | Nov 2026 | Oct 2026 | Nov 2025 |
|---|---|---|---|
| Clicks from Google, non-brand | 3,050 | 3,380 | 2,610 |
| Clicks from Google, all | 5,900 | 6,250 | 5,100 |
| Impressions | 182,000 | 176,000 | 141,000 |
| Organic sessions (GA4) | 5,200 | 5,450 | 4,600 |
| Leads from search (GA4 key events) | 212 | 198 | 160 |

Changes:

- Non-brand: 3,050 ÷ 3,380 − 1 = −9.8% on October; 3,050 ÷ 2,610 − 1 = +16.9% on last year.
- All clicks: −5.6%; +15.7%.
- Impressions: +3.4%; +29.1%.
- Sessions: −4.6%; +13.0%.
- Leads: 212 ÷ 198 − 1 = +7.1%; 212 ÷ 160 − 1 = +32.5%.

## Step 3: movers (non-brand clicks, absolute change on October)

| Page | Nov | Oct | Change |
|---|---|---|---|
| /blog/how-to-bleed-a-radiator | 1,400 | 2,050 | −650 |
| /services/emergency-plumber | 760 | 620 | +140 |
| /services/boiler-repair | 515 | 420 | +95 |
| /blog/water-pressure-low-in-house | 320 | 380 | −60 |
| /services/blocked-drains | 210 | 150 | +60 |
| /areas/headingley | 10 | 45 | −35 |

## Step 4: causes and confidence

- Radiator guide −650: last year it fell from 1,900 to 1,250 between October and November (−34%); this year −32%. Heating goes on in October. **Likely** seasonal.
- Emergency plumber +140: logged change on 20 October, `seo-change-impact` verdict WORKED, net +31%. **Because.**
- Boiler repair +95: no change logged; position steady; demand for boiler repairs rises in November (also seen last year). **Likely** seasonal.
- Water pressure post −60: position 5.6 → 7.9; a new competitor guide ranks above it. **Possibly** competition.
- Headingley −35: page returned 404 from 3 to 8 November. **Because.** Fixed.
- Google updates: the November 2026 core update rolled out 10 to 24 November, inside this period. Each move above has a stronger explanation (last year's pattern, a logged change, a 404 with dates), so the update is not named as a cause. The water pressure post is the one to watch: its slide could also belong to the update, so check it again once the rollout has settled.

## Step 5: next action

From `seo-money-pages`: /services/boiler-repair converts at 7.9% but sits at position 7.8. Reaching position 4 is estimated at 140 more clicks a month, worth £400 to £800 a month at the owner's £72 per lead. Title rewrite drafted (`seo-titles-and-descriptions`) plus content from `seo-striking-distance`.

## Output as delivered

```markdown
# SEO report: example.com, November 2026

**In short:** Leads from Google rose to 212, up 7% on October and 33% on last November. Clicks from people who didn't search our name fell 10% on October, mostly because fewer people looked up how to bleed radiators once the heating season started; they are still 17% up on last year.

| | This month | Last month | Change | Same month last year | Change |
|---|---|---|---|---|---|
| Clicks from Google (not searching our name) | 3,050 | 3,380 | −9.8% | 2,610 | +16.9% |
| Clicks from Google (all) | 5,900 | 6,250 | −5.6% | 5,100 | +15.7% |
| Times shown in Google | 182,000 | 176,000 | +3.4% | 141,000 | +29.1% |
| Visits from search | 5,200 | 5,450 | −4.6% | 4,600 | +13.0% |
| Quote requests and calls from search | 212 | 198 | +7.1% | 160 | +32.5% |

"Times shown in Google" counts how often our pages appeared in Google results, clicked or not.

**What went up:**
- Emergency plumber page: 760 clicks, up from 620, because of the response times, areas and reviews we added on 20 October (measured against similar pages: +31%).
- Boiler repair page: 515 clicks, up from 420. Likely seasonal: boiler searches rise every November.
- Blocked drains page: 210 clicks, up from 150.

**What went down:**
- Radiator bleeding guide: 1,400 clicks, down from 2,050. Likely seasonal: it fell by the same share last November.
- Low water pressure guide: 320 clicks, down from 380. Possibly competition: a new guide now ranks above ours (position 5.6 to 7.9).
- Headingley area page: 10 clicks, down from 45, because it was broken from 3 to 8 November after a site update. Fixed on 8 November.

**What we did:** added response times, areas and reviews to the emergency plumber page (worked: +31% against similar pages). Fixed the Headingley page.

**Next month:** improve the boiler repair page (new title, prices and response times). It turns 7.9% of visitors into leads but sits around position 8 in Google. If it reaches position 4, we estimate 140 more clicks a month, about £400 to £800 a month in leads at £72 each. This is an estimate; we'll measure it against similar pages.

Data: Google Search Console (web search, 1 to 30 November 2026 vs October 2026 and November 2025); Google Analytics 4 (organic search, same dates). "Not searching our name" excludes searches containing "example plumbing". Leads are quote requests and call clicks recorded on the website; calls made straight from the Google Business Profile are not included.
```
