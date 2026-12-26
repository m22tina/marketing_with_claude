# Worked example: money pages

A made-up site: example.com, a plumbing and heating company in Leeds. From `seo-context.md`: money pages `/services/*`, `/areas/*`, `/pricing`, `/contact`; brand "Example Plumbing". GA4 key events: `generate_lead` (quote form) and `click_to_call`. Both count. The owner says about 40% of leads become jobs and an average job is worth £180, so a lead is worth about £72 (given by the user).

Run on 8 December 2026. Dates: 7 September to 5 December 2026 (90 days). GA4 filtered to Organic Search, source google.

## Input

Site totals (organic, google): 6,400 sessions, 256 key events. Site organic conversion rate: 256 ÷ 6,400 = 4.0%.

The site's own non-brand click-through rate by position (median of queries with at least 100 impressions, from Search Console): position 3: 9%, position 4: 6%, position 5: 5%.

Joined by normalised URL:

| Page | Clicks | Impressions | Position | Sessions | Key events |
|---|---|---|---|---|---|
| / | 2,100 | 9,500 | 1.6 | 1,850 | 120 |
| /blog/how-to-bleed-a-radiator | 1,300 | 48,000 | 3.1 | 1,150 | 6 |
| /tools/boiler-pressure-calculator | 900 | 26,000 | 2.8 | 820 | 2 |
| /services/emergency-plumber | 610 | 14,800 | 6.2 | 560 | 41 |
| /blog/why-is-my-boiler-losing-pressure | 520 | 17,500 | 4.4 | 470 | 14 |
| /services/boiler-repair | 420 | 21,000 | 7.8 | 380 | 30 |
| /blog/water-pressure-low-in-house | 380 | 12,000 | 5.6 | 330 | 2 |
| /services/blocked-drains | 150 | 9,200 | 11.4 | 140 | 9 |
| /areas/headingley | 45 | 1,900 | 9.0 | 40 | 4 |
| /areas/* (all 6 area pages) | 290 | 8,100 | 9.6 | 260 | 15 |
| /pricing | 35 | 120 | 8.0 | 30 | 5 |
| /services/bathroom-installation | 25 | 600 | 18.5 | 22 | 2 |
| /services/landlord-gas-safety-certificate | 12 | 105 | 24.0 | 10 | 1 |

Unmatched: GA4 `(not set)` 140 sessions; `/old-site/boilers.html` (redirects to /services/boiler-repair) 25 sessions. 165 ÷ 6,400 = 2.6% unmatched: under 10%, so the lists can be built.

## Calculations

Conversion rates (key events ÷ sessions), with the sample check (at least 100 sessions and 5 key events):

| Page | Rate | Sample OK? |
|---|---|---|
| / | 6.5% | Yes, but brand page: handled apart |
| /blog/how-to-bleed-a-radiator | 0.5% | Yes |
| /tools/boiler-pressure-calculator | 0.2% | Sessions yes, key events 2: rate is "under 1%" at best |
| /services/emergency-plumber | 7.3% | Yes |
| /blog/why-is-my-boiler-losing-pressure | 3.0% | Yes |
| /services/boiler-repair | 7.9% | Yes |
| /blog/water-pressure-low-in-house | 0.6% | No (2 key events) |
| /services/blocked-drains | 6.4% | Yes |
| /areas/headingley | 10% | No (40 sessions): pooled into /areas/* |
| /areas/* (template) | 5.8% | Yes |
| /pricing | 16.7% | No (30 sessions) |
| /services/bathroom-installation | 9.1% | No |
| /services/landlord-gas-safety-certificate | 10% | No |

Top 20% by clicks (13 rows → the top 3): /, /blog/how-to-bleed-a-radiator, /tools/boiler-pressure-calculator. A quarter of the average rate is 1.0%.

Value of a gain, emergency plumber page: its top 3 queries had 9,000 impressions in 90 days (3,000 a month) and 140 clicks a month. At position 3 (9% CTR): 270 a month. Extra: 130 clicks a month. Low: 130 × 4.0% × £72 = £374. High: 130 × 7.3% × £72 = £683.

Boiler repair: top queries 12,000 impressions in 90 days (4,000 a month), 100 clicks a month now. Target position 4 (6%): 240. Extra 140. Low 140 × 4.0% × £72 = £403. High 140 × 7.9% × £72 = £796.

Blocked drains: top queries 6,000 in 90 days (2,000 a month), 33 clicks a month now. Target position 5 (5%): 100. Extra 67. Low 67 × 4.0% × £72 = £193. High 67 × 6.4% × £72 = £309.

Lead value from search in the period: 256 × £72 = £18,432 (about £6,100 a month).

## Output as delivered

```markdown
# Money pages: example.com
Period: 7 September to 5 December 2026. Conversions: quote form (generate_lead) and call clicks (click_to_call). Organic Search from Google only.

**In short:** Search brought 6,400 sessions and 256 leads in 90 days, worth about £18,400 at £72 a lead. The homepage, emergency plumber and boiler repair pages carry 75% of the leads; the homepage's share comes mostly from people searching the company name.

Site organic conversion rate: 4.0% (256 ÷ 6,400).

## Converters that barely rank
| Page | Clicks | Position | Sessions | Key events | Conv. rate | Revenue | Value of a gain (range) | Action |
|---|---|---|---|---|---|---|---|---|
| /services/boiler-repair | 420 | 7.8 | 380 | 30 | 7.9% | n/a (leads) | £400 to £800 a month at position 4 | seo-striking-distance on "boiler repair leeds"; rewrite title with seo-titles-and-descriptions |
| /services/emergency-plumber | 610 | 6.2 | 560 | 41 | 7.3% | n/a | £370 to £680 a month at position 3 | seo-striking-distance; add response times and areas covered |
| /services/blocked-drains | 150 | 11.4 | 140 | 9 | 6.4% | n/a | £190 to £310 a month at position 5 | seo-striking-distance; page is thin compared with the top results |
| /areas/* (template) | 290 | 9.6 | 260 | 15 | 5.8% | n/a | Not estimated (pooled) | Improve the area template: local jobs, reviews, response times per area |

## Traffic that doesn't convert
| Page | Clicks | Position | Sessions | Key events | Conv. rate | Revenue | Action |
|---|---|---|---|---|---|---|---|
| /tools/boiler-pressure-calculator | 900 | 2.8 | 820 | 2 | 0.2% | n/a | Add "Pressure still dropping? Book a boiler check" with a link to /services/boiler-repair under the result |

## Blog posts that assist
| Page | Clicks | Position | Sessions | Key events | Conv. rate | Revenue | Action |
|---|---|---|---|---|---|---|---|
| /blog/why-is-my-boiler-losing-pressure | 520 | 4.4 | 470 | 14 | 3.0% | n/a | Protect; link to /services/boiler-repair in the first screen |
| /blog/how-to-bleed-a-radiator | 1,300 | 3.1 | 1,150 | 6 | 0.5% | n/a | Keep (top 3 by clicks, still brings leads); add a "radiators still cold?" call-out linking to /services/boiler-repair |
| /blog/water-pressure-low-in-house | 380 | 5.6 | 330 | 2 | too few | n/a | Keep; link to /services/emergency-plumber |

## Money pages with no search demand
| Page | Impressions a month | Clicks | Sessions | Key events | Action |
|---|---|---|---|---|---|
| /pricing | 40 | 35 | 30 | 5 | Retarget title and H1 to "plumber prices leeds" and "boiler repair cost" (seo-titles-and-descriptions); link from the boiler posts |
| /services/landlord-gas-safety-certificate | 35 | 12 | 10 | 1 | Retarget to "landlord gas safety certificate leeds" (seo-titles-and-descriptions); link from /services/boiler-repair |

## Too few sessions to judge
/pricing (30 sessions, 5 leads), /services/bathroom-installation (22, 2), /services/landlord-gas-safety-certificate (10, 1). /areas/headingley is judged with the /areas/* template.

The homepage (1,850 sessions, 120 leads, 6.5%) is left out of the lists: most of its visits come from searches for the company name.

Unmatched URLs: 2 entries, 165 sessions (2.6% of organic sessions). Reasons: GA4 "(not set)" sessions, and an old URL that redirects to /services/boiler-repair.

Data: Search Console (Web) and GA4 (Example Plumbing property), 7 September to 5 December 2026, key events generate_lead and click_to_call, channel Organic Search, source google, £72 per lead (from the owner). Value of a gain uses this site's own click-through rates by position. Skipped: calls from the Business Profile listing (not in GA4).
```
