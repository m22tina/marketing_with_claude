# Worked example: cannibalization

A made-up plumbing and heating company in Leeds and Bradford at example.com. All names, numbers and results pages are invented.

`seo-context.md`: brand terms "example plumbing", "exampleplumbing"; money pages /boiler-installation/, /boiler-repair/, /emergency-plumber/, /prices/, /contact/, /areas/*; market United Kingdom.

Today is 2026-12-08. Period: 2026-11-08 to 2026-12-05 (28 days), web, country GBR, brand excluded.

CTR by position (site's own at 1 to 5, fallback curve below): 1: 10.6%, 2: 6.2%, 3: 4.6%, 4: 3.5%, 5: 2.6%, 6: 2.2%, 7: 1.8%, 8: 1.5%, 9: 1.2%, 10: 1.1%.

## Input: query × page rows (non-brand, 2+ pages)

| Query | Page | Clicks | Impressions | Position |
|---|---|---|---|---|
| boiler repair leeds | /boiler-repair/ | 31 | 1,870 | 6.1 |
| boiler repair leeds | /areas/leeds/ | 18 | 1,390 | 7.4 |
| boiler repair leeds | /blog/boiler-repair-cost/ | 0 | 140 | 18.0 |
| combi boiler installation cost | /prices/ | 22 | 1,050 | 5.8 |
| combi boiler installation cost | /blog/combi-boiler-cost-guide/ | 18 | 1,000 | 6.3 |
| combi boiler installation cost | /blog/new-boiler-checklist/ | 0 | 50 | 22.0 |
| how to repressurise a boiler | /blog/boiler-pressure/ | 45 | 1,560 | 4.2 |
| how to repressurise a boiler | /blog/repressurise-boiler/ | 28 | 1,040 | 5.0 |
| emergency plumber | /emergency-plumber/ | 6 | 560 | 8.2 |
| emergency plumber | /emergency-plumber/?utm_source=gbp | 4 | 340 | 8.5 |
| underfloor heating installation | /underfloor-heating/ | 5 | 420 | 9.0 |
| underfloor heating installation | /blog/underfloor-heating-cost/ | 1 | 280 | 14.0 |
| bathroom fitters bradford | /bathrooms/ | 8 | 380 | 7.0 |
| bathroom fitters bradford | /areas/bradford/ | 5 | 320 | 8.1 |
| boiler installation leeds | /blog/new-boiler-checklist/ | 4 | 900 | 9.5 |
| boiler installation leeds | /boiler-installation/ | 1 | 200 | 14.0 |
| boiler service leeds | /boiler-service/ | 190 | 1,180 | 1.3 |
| boiler service leeds | /areas/leeds/ | 12 | 420 | 2.0 |

## Step 1 and 2: shares, gates, healthy splits

"boiler repair leeds": total impressions = 1,870 + 1,390 + 140 = 3,400. Shares: /boiler-repair/ 55%, /areas/leeds/ 41%, /blog/boiler-repair-cost/ 4% (under 10%, not counted). Two pages at 10%+: flagged.

"boiler service leeds": /boiler-service/ is at position 1.3 with 190 of 202 clicks (94%). Healthy split: skipped.

All other queries pass both gates.

## Step 3: daily leaders

Leader per day for "boiler repair leeds" (B = /boiler-repair/, L = /areas/leeds/), 28 days:

`B B B L L B B B B L B B B L L B B B B L L B B B B L L L`

Swaps = the number of days on which the leader differs from the day before: **9**. Google keeps switching between the two pages.

Swap counts for the others: combi boiler installation cost 11, how to repressurise a boiler 7, emergency plumber 5, bathroom fitters bradford 6, underfloor heating installation 2, boiler installation leeds 0 (the blog post leads every day).

## Step 4: clicks at stake and severity

"boiler repair leeds": best position of the counted pages = 6.1. Half a place better = 5.6. CTR at 5.6 = 2.6% − 0.6 × (2.6% − 2.2%) = 2.36%. One strong page: 3,400 × 2.36% = 80.2 clicks. Now: 49. At stake = (80.2 − 49) × 30 ÷ 28 = **33** a month.

| Query | Second page share | Swaps | Position gap | At stake/mo | Severity |
|---|---|---|---|---|---|
| boiler repair leeds | 41% | 9 | 1.3 | 33 | High |
| how to repressurise a boiler | 40% | 7 | 0.8 | 28 | High |
| combi boiler installation cost | 48% | 11 | 0.5 | 13 | High |
| boiler installation leeds | 18% | 0 | 4.5 | 9 | Watch |
| emergency plumber | 38% | 5 | 0.3 | 5 | High |
| underfloor heating installation | 40% | 2 | 5.0 | 4 | Watch |
| bathroom fitters bradford | 46% | 6 | 1.1 | 1 | High |

Total at stake: 93 clicks a month.

## Step 5: intent on today's results (checked 2026-12-08, mobile, UK)

- boiler repair leeds: ads, map pack, then local plumbers' service pages. One intent.
- combi boiler installation cost: cost guides with price tables and installers' price pages. One intent (cost).
- how to repressurise a boiler: step-by-step guides and videos. The diagnosis page (/blog/boiler-pressure/) answers "why"; /blog/repressurise-boiler/ answers "how". The how-to matches.
- underfloor heating installation: installers' service pages and cost guides mixed. Two intents: keep both.
- bathroom fitters bradford: local fitters' pages for Bradford. City intent.
- boiler installation leeds: installers' service pages only. The blog checklist is the wrong kind of page.
- emergency plumber: the same page twice (a tracking parameter from the Business Profile link). Technical duplicate.

## Step 6 and 7: owner and fix

| Query | Owner | Why | Fix |
|---|---|---|---|
| boiler repair leeds | /boiler-repair/ | Service page; 9 of the 12 repair enquiries in GA4 last quarter | RELINK: /areas/leeds/ links to /boiler-repair/ with "boiler repair in Leeds"; trim the Leeds page's repair paragraph to two lines |
| how to repressurise a boiler | /blog/repressurise-boiler/ | Matches the how-to intent | RETARGET /blog/boiler-pressure/ to "why is my boiler losing pressure": cut its step list to a summary and link to the how-to |
| combi boiler installation cost | /prices/ | Same intent; /prices/ converts (22 enquiries vs 0 last quarter) | MERGE the guide's "what affects the cost" section into /prices/, 301 /blog/combi-boiler-cost-guide/ → /prices/ |
| emergency plumber | /emergency-plumber/ | Same page | CANONICAL: self-referencing canonical on /emergency-plumber/ |
| bathroom fitters bradford | /areas/bradford/ | Service + city search; city page should own it | RELINK: /bathrooms/ links to /areas/bradford/ with "bathroom fitters in Bradford"; add two recent Bradford bathroom jobs to the city page |
| boiler installation leeds | /boiler-installation/ | Buying search; blog post is the wrong page | Wrong page ranks: link from the checklist to /boiler-installation/ with "boiler installation in Leeds"; add "Leeds" and the price range to its title |
| underfloor heating installation | /underfloor-heating/ | Mixed intent; both pages stay | Note only (4 clicks a month at stake) |

## The finished output

## Cannibalization: example.com

**212 queries checked, 7 split between your pages (5 high, 2 watch). About 93 clicks a month at stake.**

| Query | Impressions (28d) | Pages and their share | Swapping daily? | Clicks/mo at stake | Owner page | Fix |
|---|---|---|---|---|---|---|
| boiler repair leeds | 3,400 | /boiler-repair/ 55% (pos 6.1), /areas/leeds/ 41% (pos 7.4) | Yes, 9 swaps | 33 | /boiler-repair/ | RELINK |
| how to repressurise a boiler | 2,600 | /blog/boiler-pressure/ 60% (pos 4.2), /blog/repressurise-boiler/ 40% (pos 5.0) | Yes, 7 swaps | 28 | /blog/repressurise-boiler/ | RETARGET /blog/boiler-pressure/ to "why is my boiler losing pressure" |
| combi boiler installation cost | 2,100 | /prices/ 50% (pos 5.8), /blog/combi-boiler-cost-guide/ 48% (pos 6.3) | Yes, 11 swaps | 13 | /prices/ | MERGE + 301 |
| boiler installation leeds | 1,100 | /blog/new-boiler-checklist/ 82% (pos 9.5), /boiler-installation/ 18% (pos 14.0) | No: the blog post always leads | 9 | /boiler-installation/ | Wrong page ranks: link and strengthen |
| emergency plumber | 900 | /emergency-plumber/ 62% (pos 8.2), same URL with ?utm_source=gbp 38% (pos 8.5) | Yes, 5 swaps | 5 | /emergency-plumber/ | CANONICAL |
| underfloor heating installation | 700 | /underfloor-heating/ 60% (pos 9.0), /blog/underfloor-heating-cost/ 40% (pos 14.0) | 2 swaps | 4 | /underfloor-heating/ | None now: mixed intent, small stake |
| bathroom fitters bradford | 700 | /bathrooms/ 54% (pos 7.0), /areas/bradford/ 46% (pos 8.1) | Yes, 6 swaps | 1 | /areas/bradford/ | RELINK (quick) |

### To-do by owner page

**/prices/** (owns: "combi boiler installation cost")
1. Add a "What affects the cost" section, using the guide's boiler-size and flue examples. Leave out the guide's 2024 price list.
2. 301 /blog/combi-boiler-cost-guide/ → /prices/.
3. Update the 6 internal links that point at the guide. It has 3 external links (Search Console, Links): the 301 keeps them.

**/blog/repressurise-boiler/** (owns: "how to repressurise a boiler")
1. On /blog/boiler-pressure/, cut the 9-step section to a two-line summary linking here with "how to repressurise a boiler".
2. Rewrite /blog/boiler-pressure/'s title and intro around "why is my boiler losing pressure".

**/boiler-repair/** (owns: "boiler repair leeds")
1. On /areas/leeds/, trim the repair paragraph and link here with "boiler repair in Leeds".

**/boiler-installation/** (owns: "boiler installation leeds")
1. From /blog/new-boiler-checklist/, link here near the top with "boiler installation in Leeds".
2. Title: "Boiler Installation in Leeds: Fixed Prices from £1,850".

**/emergency-plumber/**
1. Add `<link rel="canonical" href="https://example.com/emergency-plumber/">`.

**/areas/bradford/** (owns: "bathroom fitters bradford")
1. From /bathrooms/, link here with "bathroom fitters in Bradford".
2. Add two recent Bradford bathroom jobs with photos.

### Checked and left

| Query | Pages | Why left |
|---|---|---|
| boiler service leeds | /boiler-service/, /areas/leeds/ | Healthy: /boiler-service/ at 1.3 with 94% of clicks |
| boiler repair leeds | /blog/boiler-repair-cost/ | 4% of impressions, under the 10% share |

**Data:** Search Console API, web, United Kingdom, 2026-11-08 to 2026-12-05 (28 days), daily leaders over the same days, brand excluded (2 terms). CTR: site's own at positions 1 to 5, fallback below. Results checked on 2026-12-08, mobile, UK. Enquiries from GA4, organic, last 3 months.
