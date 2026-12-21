# Worked example: seo-ctr-leak

A made-up plumbing and heating company in Leeds at example.com. All names, numbers, competitor domains and results pages are invented.

`seo-context.md`: brand terms "example plumbing", "exampleplumbing"; money pages /boiler-installation/, /boiler-repair/, /emergency-plumber/, /prices/, /contact/, /areas/*; market United Kingdom.

Today is 2026-12-08. Period: 2026-11-08 to 2026-12-05 (28 days), web, country GBR. Last year: 2025-11-09 to 2025-12-06.

## Step 1: the site's CTR curve

From every non-brand row in the full export, grouped by rounded position:

| Position | Impressions | Clicks | Site CTR | Used |
|---|---|---|---|---|
| 1 | 3,400 | 360 | 10.6% | 10.6% |
| 2 | 2,900 | 180 | 6.2% | 6.2% |
| 3 | 2,100 | 97 | 4.6% | 4.6% |
| 4 | 1,800 | 63 | 3.5% | 3.5% |
| 5 | 1,200 | 31 | 2.6% | 2.6% |
| 6 | 900 | | under 1,000 | 2.2% (fallback) |
| 7 | 700 | | under 1,000 | 1.8% (fallback) |
| 8 | 600 | | under 1,000 | 1.5% (fallback) |
| 9 | 400 | | under 1,000 | 1.2% (fallback) |
| 10 | 300 | | under 1,000 | 1.1% (fallback) |

The curve never rises going down, so no adjustment is needed.

## Step 2: input rows and gates

| Query | Page | Clicks | Impr. | Position | Usual CTR | CTR | Gap | 2 SD test | Flag |
|---|---|---|---|---|---|---|---|---|---|
| how much does a boiler service cost | /boiler-service/ | 14 | 1,900 | 1.8 | 7.08% | 0.74% | −90% | 14 < 111.3 | Yes |
| boiler service cost leeds | /boiler-service/ | 41 | 820 | 2.4 | 5.56% | 5.00% | −10% | | No |
| combi boiler repair | /boiler-repair/ | 11 | 1,300 | 3.2 | 4.38% | 0.85% | −81% | 11 < 41.8 | Yes |
| emergency plumber leeds | /emergency-plumber/ | 38 | 2,600 | 3.9 | 3.61% | 1.46% | −60% | 38 < 74.5 | Yes |
| boiler installation cost | /prices/ | 22 | 1,450 | 4.4 | 3.14% | 1.52% | −52% | 22 < 32.0 | Yes |
| how to bleed a radiator | /blog/bleed-radiator/ | 9 | 3,100 | 2.0 | 6.20% | 0.29% | −95% | 9 < 164.5 | Yes |
| why is my boiler losing pressure | /blog/boiler-pressure/ | 30 | 1,100 | 2.9 | 4.76% | 2.73% | −43% | 30 < 37.9 | Yes |
| gas safe plumber near me | /areas/leeds/ | 6 | 900 | 6.8 | 1.88% | 0.67% | −65% | 6 < 8.7 | Yes |
| boiler repair | /areas/bradford/ | 4 | 600 | 5.5 | 2.40% | 0.67% | −72% | 4 < 6.8 | Yes |
| rivalplumbers leeds | /blog/choosing-a-plumber/ | 2 | 700 | 4.0 | 3.50% | 0.29% | −92% | 2 < 14.6 | Yes |
| underfloor heating cost | /blog/underfloor-heating-cost/ | 25 | 1,000 | 3.6 | 3.94% | 2.50% | −37% | 25 < 26.8 | Yes |
| bathroom fitters leeds | /bathrooms/ | 48 | 1,200 | 4.8 | 2.78% | 4.00% | +44% | | No |
| power flush cost | /blog/power-flush/ | 3 | 240 | 3.0 | | | | | No (under 250) |

How the first row was worked out:
- Usual CTR at 1.8 = 10.6% − 0.8 × (10.6% − 6.2%) = 7.08%. Expected clicks = 1,900 × 7.08% = 134.5.
- Two standard deviations: 134.5 − 2 × √134.5 = 134.5 − 23.2 = 111.3. Actual 14 is far below.
- Clicks to win back = (7.08% − 0.74%) × 1,900 × 30 ÷ 28 = **129** a month.

Brand query "example plumbing reviews" was excluded before building the curve.

## Step 3 and 4: results pages (checked 2026-12-08, mobile, UK)

| Query | What sits above or around the page | Cause |
|---|---|---|
| how to bleed a radiator | AI Overview with 6 steps, cites this page; video carousel | Results page takes the click |
| how much does a boiler service cost | AI Overview with a price range, cites this page; "People also ask" | Results page takes the click |
| emergency plumber leeds | 3 ads, then a map pack of 3 businesses (this business not in it) | Results page takes the click |
| combi boiler repair | 3 ads, map pack | Results page takes the click |
| boiler installation cost | No AI Overview. Other results show prices in the title ("from £1,850"). This page's title is "Prices \| Example Plumbing & Heating" | Title mismatch |
| why is my boiler losing pressure | Featured snippet from another site (rivalplumbers.example), "People also ask" | Results page takes the click |
| gas safe plumber near me | Map pack first | Results page takes the click |
| boiler repair | /areas/bradford/ ranks; /boiler-repair/ is the right page | Wrong page ranks |
| rivalplumbers leeds | A competitor's name | Navigational, leave |
| underfloor heating cost | Last year the page had an FAQ rich result (search appearance file); FAQ rich results are no longer shown for any site | Rich result lost, nothing to restore |

Last year check: "how much does a boiler service cost" sat at position 2.0 with a 5.9% CTR. Today an AI Overview cites the page and CTR is 0.74%.

## Step 5: the AI report (same 28 days, by page)

| Page | AI-feature impressions | AI-feature clicks | Web impressions (all queries) | AI share |
|---|---|---|---|---|
| /blog/bleed-radiator/ | 2,700 | 6 | 3,900 | 69% |
| /boiler-service/ | 1,700 | 5 | 3,100 | 55% |
| /blog/boiler-pressure/ | 240 | 1 | 1,500 | 16% |

/emergency-plumber/ and /boiler-repair/ don't appear in the AI report: their leak is ads and the map pack.

## The finished output

## CTR leak: example.com

**139 queries checked, 10 leaks on 10 pages; 8 are worth acting on. About 250–510 clicks a month to win back.** 93% of that sits under AI Overviews, ads, map packs or another site's featured snippet, which a title can't fix.

| # | Page | Query | Position | CTR | Usual CTR at that position | Clicks/mo to win back | Cause | Fix |
|---|---|---|---|---|---|---|---|---|
| 1 | /blog/bleed-radiator/ | how to bleed a radiator | 2.0 | 0.29% | 6.20% | 196 | Results page takes the click (AI Overview cites the page; video carousel) | Keep the 6 steps accurate and first under "How to bleed a radiator"; add a 60-second video of the job. Judge by AI-feature clicks |
| 2 | /boiler-service/ | how much does a boiler service cost | 1.8 | 0.74% | 7.08% | 129 | Results page takes the click (AI Overview cites the page) | Put a dated Leeds price range from real jobs in the first 50 words under "How much does a boiler service cost?" |
| 3 | /emergency-plumber/ | emergency plumber leeds | 3.9 | 1.46% | 3.61% | 60 | Results page takes the click (ads and map pack; not in the pack) | Business Profile work: run `seo-local-audit` |
| 4 | /boiler-repair/ | combi boiler repair | 3.2 | 0.85% | 4.38% | 49 | Results page takes the click (ads and map pack) | Business Profile work: run `seo-local-audit` |
| 5 | /prices/ | boiler installation cost | 4.4 | 1.52% | 3.14% | 25 | Title mismatch | Title: "Boiler Installation Cost in Leeds: Prices from £1,850" |
| 6 | /blog/boiler-pressure/ | why is my boiler losing pressure | 2.9 | 2.73% | 4.76% | 24 | Results page takes the click (another site's featured snippet) | A 40–60 word answer directly under "Why is my boiler losing pressure?", then the causes as a list |
| 7 | /areas/leeds/ | gas safe plumber near me | 6.8 | 0.67% | 1.88% | 12 | Results page takes the click (map pack) | Business Profile work: run `seo-local-audit` |
| 8 | /areas/bradford/ | boiler repair | 5.5 | 0.67% | 2.40% | 11 | Wrong page ranks (/boiler-repair/ should) | Run `seo-cannibalization` |

### Results-page features vs titles

About 470 of the 506 clicks a month are lost to features above or around the page: AI Overviews on two how-to and cost questions, ads and map packs on three local service searches, and a competitor's featured snippet on one. Rewriting those titles won't help. The AI report backs this up: 69% of /blog/bleed-radiator/'s impressions and 55% of /boiler-service/'s come from AI features, with almost no clicks. Only about 36 clicks a month are fixable on the page itself: one title and one wrong-page ranking. The three local searches depend on the Business Profile, not the website.

Note: the biggest leak (/blog/bleed-radiator/) is a how-to page with no key events in GA4. The /prices/ title fix is smaller but sits on a money page; do it first.

### Checked and left

| Page | Query | Why left |
|---|---|---|
| /blog/choosing-a-plumber/ | rivalplumbers leeds | A search for a competitor by name |
| /blog/underfloor-heating-cost/ | underfloor heating cost | Lost its FAQ rich result; Google no longer shows these for any site. Title is already specific |
| /bathrooms/ | bathroom fitters leeds | Beats the usual CTR (4.0% vs 2.78%); don't touch |
| /boiler-service/ | boiler service cost leeds | 10% below the usual CTR, within normal variation |

**Data:** Search Console API, web, United Kingdom, 2026-11-08 to 2026-12-05 (28 days), brand excluded (2 terms). CTR curve: site's own at positions 1 to 5, fallback at 6 to 10. Last year: 2025-11-09 to 2025-12-06. AI report: Generative AI performance report (Search), same dates, by page. Results pages checked on 2026-12-08, mobile, UK.
