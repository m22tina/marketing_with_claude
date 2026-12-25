# Worked example: brand vs non-brand

A made-up site: example.com sells project-management software. From `seo-context.md`: brand "Example", product "Example PM"; competitors Competitor A and Competitor B; market United Kingdom. The team ran a podcast ad campaign from September 2026 and asks: "Clicks are up 18% on last year. Is SEO working?"

Run on 8 December 2026. Search Console keeps about 16 months, so the first complete month is September 2025.

## Step 1: the pattern

"Example" is a common word, so matching it alone would count "gantt chart example" and "for example" as brand. The pattern matches the brand next to a product word, plus misspellings and the domain (option 1 in `brand-pattern-guide.md`):

```
(?i)(\bexample\s?(app|pm|login|sign in|pricing|software|reviews?|vs)\b|\bexampel\b|\bexample\.com\b)
```

Test on November 2026 queries:

| Query | Clicks | Match | Right? |
|---|---|---|---|
| example login | 1,950 | Yes | Yes |
| example app | 820 | Yes | Yes |
| example pricing | 410 | Yes | Yes |
| exampel | 95 | Yes | Yes |
| gantt chart example | 140 | No | Yes |
| for example project plan | 35 | No | Yes |
| example gantt chart | 60 | No | Missed brand search: accepted, since adding "example gantt" would also match "gantt chart example" variants. Noted in the data line |

Competitor pattern: `(?i)\b(competitor-a|competitor-b)\b`.

## Step 2: monthly input

Clicks, search type Web. Total = no query filter. Brand and non-brand = query-filtered. Hidden = total − brand − non-brand.

| Month | Total | Brand | Non-brand | Hidden |
|---|---|---|---|---|
| Sep 2025 | 9,800 | 3,100 | 4,350 | 2,350 |
| Oct 2025 | 10,400 | 3,200 | 4,700 | 2,500 |
| Nov 2025 | 10,900 | 3,300 | 4,950 | 2,650 |
| Dec 2025 | 8,700 | 2,900 | 3,800 | 2,000 |
| Jan 2026 | 10,600 | 3,250 | 4,850 | 2,500 |
| Feb 2026 | 10,900 | 3,300 | 5,000 | 2,600 |
| Mar 2026 | 11,600 | 3,450 | 5,300 | 2,850 |
| Apr 2026 | 11,200 | 3,400 | 5,150 | 2,650 |
| May 2026 | 11,500 | 3,500 | 5,250 | 2,750 |
| Jun 2026 | 11,000 | 3,450 | 5,000 | 2,550 |
| Jul 2026 | 10,500 | 3,400 | 4,700 | 2,400 |
| Aug 2026 | 10,100 | 3,500 | 4,400 | 2,200 |
| Sep 2026 | 11,700 | 4,300 | 4,600 | 2,800 |
| Oct 2026 | 12,300 | 4,650 | 4,550 | 3,100 |
| Nov 2026 | 12,850 | 4,800 | 4,650 | 3,400 |

## Step 3: calculations for November 2026

- Total YoY: 12,850 ÷ 10,900 − 1 = +17.9%.
- Brand YoY: 4,800 ÷ 3,300 − 1 = +45.5%.
- Non-brand YoY: 4,650 ÷ 4,950 − 1 = −6.1%.
- Non-brand share, hidden left out: 4,650 ÷ (4,800 + 4,650) = 49.2%.
- Non-brand share, hidden counted as non-brand: (4,650 + 3,400) ÷ 12,850 = 62.6%.
- The two differ by 13.4 points (over 10), so the true share is given as a range.
- Hidden share: 3,400 ÷ 12,850 = 26.5%.
- Non-brand share a year earlier, hidden left out: 4,950 ÷ (3,300 + 4,950) = 60.0%. A fall of 10.8 points.

Cross-check with Google's branded filter for November 2026 (the property is eligible): Branded 4,950 clicks, Non-branded 4,700. Non-brand share 4,700 ÷ 9,650 = 48.7%, against 49.2% with the pattern. A gap of 0.5 points, under 5: the pattern holds. Google's filter has no data before 21 February 2026, so it can't give year-over-year here.

Story: brand up 45%, non-brand down 6%. This is "non-brand down, brand up": the campaign lifted total clicks and hid a non-brand decline that started in July.

## Output as delivered

```markdown
# Brand vs non-brand: example.com
Period: September 2025 to November 2026

**In short:** Non-brand clicks were 4,650 in November 2026, 6.1% fewer than November 2025. Non-brand share: 49% (63% if hidden queries are counted as non-brand), down from 60% a year ago.

| Month | Brand clicks | Non-brand clicks | Non-brand share | Brand YoY | Non-brand YoY |
|---|---|---|---|---|---|
| Sep 2025 | 3,100 | 4,350 | 58.4% | | |
| Oct 2025 | 3,200 | 4,700 | 59.5% | | |
| Nov 2025 | 3,300 | 4,950 | 60.0% | | |
| Dec 2025 | 2,900 | 3,800 | 56.7% | | |
| Jan 2026 | 3,250 | 4,850 | 59.9% | | |
| Feb 2026 | 3,300 | 5,000 | 60.2% | | |
| Mar 2026 | 3,450 | 5,300 | 60.6% | | |
| Apr 2026 | 3,400 | 5,150 | 60.2% | | |
| May 2026 | 3,500 | 5,250 | 60.0% | | |
| Jun 2026 | 3,450 | 5,000 | 59.2% | | |
| Jul 2026 | 3,400 | 4,700 | 58.0% | | |
| Aug 2026 | 3,500 | 4,400 | 55.7% | | |
| Sep 2026 | 4,300 | 4,600 | 51.7% | +38.7% | +5.7% |
| Oct 2026 | 4,650 | 4,550 | 49.5% | +45.3% | −3.2% |
| Nov 2026 | 4,800 | 4,650 | 49.2% | +45.5% | −6.1% |

**What it means:** The 18% rise in clicks from Google is brand demand. Searches for "Example" grew 45% since the podcast campaign began in September. Clicks from people who didn't search the name fell 6% on last year and have slipped since July (from 5,000 in June to 4,650 in November). SEO is losing ground, and the brand growth hides it. Next: run seo-traffic-drop or seo-content-decay on non-brand pages from July onwards.

**Brand pattern:** `(?i)(\bexample\s?(app|pm|login|sign in|pricing|software|reviews?|vs)\b|\bexampel\b|\bexample\.com\b)`. Competitor names tracked separately: Competitor A, Competitor B.
**Cross-check:** Google's branded filter, November 2026: non-brand share 48.7% vs 49.2% with our pattern. Consistent.
**Hidden queries:** 26.5% of clicks are anonymised by Google and not in query data.

**Top 10 non-brand queries (November 2026)**
| Query | Clicks | Impressions | Position | Clicks YoY |
|---|---|---|---|---|
| gantt chart template | 310 | 9,800 | 4.1 | −12% |
| project management software | 240 | 41,000 | 9.8 | −21% |
| free project management software | 180 | 12,500 | 6.2 | −8% |
| kanban board | 150 | 15,200 | 7.5 | +4% |
| gantt chart example | 140 | 6,100 | 3.9 | −3% |
| project plan template | 125 | 5,400 | 5.0 | +9% |
| resource planning tool | 95 | 3,900 | 8.7 | −30% |
| sprint retrospective ideas | 90 | 2,700 | 3.2 | +15% |
| project timeline template | 85 | 3,300 | 6.8 | −5% |
| what is a work breakdown structure | 70 | 4,800 | 2.9 | −18% |

**Competitor-name searches:** 210 clicks, 5,400 impressions. Top: "competitor-a alternatives", "competitor-b pricing", "competitor-b review". ("example vs competitor-b" counts as brand: it names us.)

Data: Search Console, Web, United Kingdom, September 2025 to November 2026 (complete months). Brand pattern as above; "example gantt chart" (60 clicks) is a brand search the pattern misses by design. Skipped: Google's branded filter for months before 21 February 2026 (no data).
```
