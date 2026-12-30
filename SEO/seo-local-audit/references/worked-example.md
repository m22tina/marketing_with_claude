# Local SEO audit: worked example

A made-up plumbing and heating company, Example Plumbing, at `example.com`. One office in Riverton; engineers also cover Millbrook, 9 miles away. Main services: boiler repair, boiler installation, emergency plumbing. About 60 jobs a month. The owner has Search Console and can log in to the Business Profile.

## Input

**Map pack, searched 2026-12-08 from Riverton and Millbrook town centres, mobile**

| # | Search | Example Plumbing in 3-pack? | 3-pack (primary category, reviews, rating) |
|---|---|---|---|
| 1 | boiler repair riverton | No | Leader A (Plumber, 212, 4.8); Leader B (Heating contractor, 147, 4.7); Leader C (Plumber, 96, 4.9) |
| 2 | boiler repair near me (Riverton) | No | Leader A; Leader C; Leader B |
| 3 | boiler repair millbrook | No | Leader B; Leader D (Plumber, 61, 4.6); Leader A |
| 4 | boiler repair near me (Millbrook) | No | Leader D; Leader B; Leader A |
| 5 | boiler installation riverton | No | Leader B; Leader A; Leader C |
| 6 | boiler installation near me (Riverton) | No | Leader B; Leader A; a national installer |
| 7 | boiler installation millbrook | No | Leader B; national installer; Leader D |
| 8 | boiler installation near me (Millbrook) | No | Leader B; Leader D; national installer |
| 9 | emergency plumber riverton | Yes, #3 | Leader A; Leader C; Example Plumbing (Plumbing supply store, 23, 4.6) |
| 10 | emergency plumber near me (Riverton) | Yes, #2 | Leader C; Example Plumbing; Leader A |
| 11 | emergency plumber millbrook | No | Leader D; Leader A; Leader C |
| 12 | emergency plumber near me (Millbrook) | No | Leader D; Leader C; Leader A |

**Profile (public view and owner login)**
- Name on profile: "Example Plumbing - Boiler Repair Riverton". Signage and invoices: "Example Plumbing".
- Primary category: Plumbing supply store. Secondary: none.
- Address shown: 14 Mill Lane, Riverton (the office; staffed 8:00 to 17:00).
- Website link: https://example.com/ with no tracking.
- Services listed: none. Photos: 6, newest 14 months old. Latest post: none. Description: empty.
- Reviews: 23, average 4.6; 2 in the last 90 days; owner replies on 0 of the 20 most recent.

**Leaders' recent reviews (last 90 days):** A 18, B 9, C 12.

**Name, address, phone found**

| Where | Name | Address | Phone |
|---|---|---|---|
| Profile | Example Plumbing - Boiler Repair Riverton | 14 Mill Lane, Riverton | 01234 500 600 |
| Website footer | Example Plumbing | 14 Mill Lane, Riverton | 01234 500 600 |
| Contact page | Example Plumbing | Unit 3, Station Road, Riverton | 01234 500 600 |
| National trade directory | Example Plumbing Ltd | Unit 3, Station Road, Riverton | 01234 999 111 |

**Search Console, non-branded local queries, 2026-09-01 to 2026-11-30 (regex `riverton|millbrook|near me`)**

| Page | Clicks | Impressions | Avg position |
|---|---|---|---|
| /boiler-repair | 41 | 3,870 | 9.4 |
| /emergency-plumber | 96 | 2,410 | 4.1 |
| /areas/millbrook | 0 | 310 | 38.0 |
| / | 22 | 1,950 | 12.7 |

`/areas/millbrook` has 140 words, the same text as `/areas/riverton` with the town swapped. There is no boiler installation page; installation searches land on the homepage.

**Business Profile performance (last 3 months, downloaded):** calls 74, website clicks 51, direction requests 9.

## Calculations

- **Review gap**: leaders' review counts 212, 147, 96, so the median is 147. Gap = 147 − 23 = 124. Over 12 months: 124 ÷ 12 = 10.3 a month.
- **Leaders' pace**: 18 ÷ 3 = 6, 9 ÷ 3 = 3, 12 ÷ 3 = 4 a month; median 4.
- **Monthly target**: 10.3 + 4 = 14.3, rounded up to 15. With about 60 jobs a month that's 1 in 4 customers, under the one-third limit, so 12 months stands.
- **Category**: 3 of the 4 leaders use Plumber as primary; the business uses Plumbing supply store, which describes a shop, not a service.
- **Coverage**: in the 3-pack for 2 of 12 searches, both emergency searches in Riverton.

## Output (as delivered)

# Local SEO audit: Example Plumbing
Checked: 2026-12-08. Sources: Google results (12 searches, as if in Riverton and Millbrook, mobile), Business Profile (owner data 2026-09-01 to 2026-11-30), website, Search Console (2026-09-01 to 2026-11-30).

**Summary:** Example Plumbing appears in the map pack for 2 of 12 searches (emergency work in Riverton only); the biggest gap is the wrong primary category and 124 fewer reviews than the typical leader.

## Map pack
| Search | In 3-pack? | Leaders (primary category, reviews, rating) |
|---|---|---|
| boiler repair riverton | No | Leader A (Plumber, 212, 4.8); Leader B (Heating contractor, 147, 4.7); Leader C (Plumber, 96, 4.9) |
| boiler installation riverton | No | Leader B; Leader A; Leader C |
| emergency plumber riverton | Yes, #3 | Leader A; Leader C |
| emergency plumber near me (Riverton) | Yes, #2 | Leader C; Leader A |
| Millbrook searches (6) | No | Leader D (Plumber, 61, 4.6) and Leader B in all six |

One check per search from one spot; results vary by street.

## Profile
| Item | Now | Should be |
|---|---|---|
| Name | Example Plumbing - Boiler Repair Riverton | Example Plumbing |
| Primary category | Plumbing supply store | Plumber |
| Secondary categories | None | Heating contractor, Boiler supplier only if you sell boilers to the public |
| Services | None | Boiler repair, Boiler installation, Emergency plumbing, each with a description and price range |
| Website link | example.com/ | example.com/?utm_source=google&utm_medium=organic&utm_campaign=gbp |
| Photos | 6, newest 14 months old | 10 or more recent job, team and van photos |
| Posts | None | One a fortnight |
| Description | Empty | The text below |

## Reviews
| | Business | Leader median | Gap | Monthly target |
|---|---|---|---|---|
| Count | 23 | 147 | 124 | 15 a month for 12 months |
| Rating | 4.6 | 4.8 | | |
| Owner replies (last 20) | 0 | | | Reply to every review |

Target = (147 − 23) ÷ 12 + 4 (leaders' median monthly pace) = 14.3, rounded up to 15.

## Name, address and phone mismatches
| Where | Shows | Should show |
|---|---|---|
| Business Profile name | Example Plumbing - Boiler Repair Riverton | Example Plumbing |
| Contact page address | Unit 3, Station Road | 14 Mill Lane |
| National trade directory | Example Plumbing Ltd, Unit 3, Station Road, 01234 999 111 | Example Plumbing, 14 Mill Lane, 01234 500 600 |

## Fixes in priority order
| # | Area | Problem | Fix (copy-ready text where possible) | Effort |
|---|---|---|---|---|
| 1 | Profile | Primary category describes a shop | Change primary category to Plumber; add Heating contractor as secondary | 5 min |
| 2 | Profile | Keywords in the business name risk suspension | Rename to "Example Plumbing" | 5 min |
| 3 | Reviews | 124 behind the typical leader, 2 in 90 days, no replies | Send the review request below after every job; reply to all 23 existing reviews this week | 1 hour, then ongoing |
| 4 | Website | No boiler installation page; installation searches land on the homepage | Build /boiler-installation from the service page outline: price range, steps, 3 local jobs, reviews | 1 day |
| 5 | Consistency | Old address on the contact page and the trade directory | Update both to 14 Mill Lane and 01234 500 600 | 30 min |
| 6 | Profile | No services, old photos, no posts, no description | Add the 3 services with price ranges, 10 recent photos, the description and the first post below | 1 hour |
| 7 | Website | /areas/millbrook copies the Riverton page | Rewrite with Millbrook jobs, reviews from Millbrook customers and response time; if you can't, merge it into one "Areas we cover" page | Half a day |
| 8 | Website | /boiler-repair ranks 9.4 for local searches | Add "in Riverton and Millbrook" to the title and H1, a price range and 3 job photos | 1 hour |
| 9 | Structured data | No LocalBusiness markup | Add the JSON-LD below to the homepage | 15 min |

## Ready to use

**Profile description (462 characters)**
Example Plumbing is a plumbing and heating company serving Riverton, Millbrook and the surrounding villages. We repair and install gas boilers and handle emergency plumbing for homes and landlords. Our engineers are on the national gas safety register and carry common parts, so most repairs are finished on the first visit. Prices are fixed and agreed before we start, and we answer emergency calls from 7am to 10pm every day. Call 01234 500 600 or book online.

**Post ideas**
1. "Boiler repair on Elm Road, Riverton: a pressure fault fixed in 90 minutes." Photo of the job. Button: Call.
2. "Winter is here: 3 boiler checks to do before the first cold snap." Button: Learn more, to /boiler-repair.
3. "What does a new boiler cost in Riverton? Typical range and what changes it." Button: Get a quote, to /boiler-installation.

**Review request (text)**
Hi [first name], thanks for choosing Example Plumbing for your [service] today. If you have a minute, we'd value an honest review: [short review link]. Thank you, [engineer's name]

**LocalBusiness JSON-LD**
```json
{
  "@context": "https://schema.org",
  "@type": "Plumber",
  "name": "Example Plumbing",
  "url": "https://example.com/",
  "telephone": "+441234500600",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "14 Mill Lane",
    "addressLocality": "Riverton",
    "addressCountry": "GB"
  },
  "openingHoursSpecification": [
    { "@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "08:00", "closes": "17:00" }
  ],
  "areaServed": ["Riverton", "Millbrook"]
}
```
Add the postcode and map coordinates from the profile before publishing.

## Links to get
| Source | Why it fits | How to get it |
|---|---|---|
| Riverton Chamber of Commerce directory | Leaders A and B are listed | Join and complete the listing |
| National gas safety register entry | Official register, trusted source | Check the listing links to example.com |
| Millbrook community newsletter | Leader D sponsors it | Sponsor or write a winter boiler tips piece |
| Local builders' merchant "find a fitter" page | Supplier relationship | Ask the branch manager |
| Riverton youth football club sponsors page | Local, real relationship | Sponsor a kit or season |

## Not checked
- Duplicate profiles: none found by searching the name and both addresses, but Business Profile support would confirm any old listing at Unit 3, Station Road.
- Profile searches metric for November: it updates at the start of each month and wasn't available yet.
