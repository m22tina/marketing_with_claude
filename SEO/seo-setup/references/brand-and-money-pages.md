# Brand terms and money pages

Two fields in `seo-context.md` change the result of every other skill. This file covers how to get them right.

## Brand terms

### What counts as brand

A search is brand when the person already knows the company and is looking for it. Include:

| Type | Example for "Example Plumbing" | Notes |
|---|---|---|
| Company name | example plumbing | All common word orders |
| Joined or spaced form | exampleplumbing, example-plumbing | People type the domain |
| Domain without ending | example | Only if the word isn't common (see below) |
| Product or service names that are trademarks | ExampleCare boiler cover | Not generic services like "boiler repair" |
| Misspellings | exampel plumbing, examplle | Take them from the query list, don't invent them |
| Abbreviations | eph | Only with a qualifier if short |
| Founder or staff names | only when people search them with the business | |
| Navigational add-ons | example plumbing reviews, example plumbing phone number | Covered by the name itself |

Not brand:
- Generic category words, even if they're in the company name ("plumbing", "heating", "software").
- Competitor names. Searches for a competitor plus "alternative" are non-brand for you.

### Ambiguous brand names

When the brand is also a common word, a bare match marks real demand as brand. Rules:

- **Common English word** ("Atlas", "Notion", "Bloom"): match the word only with a qualifier: the category ("atlas crm"), a navigational word ("atlas login", "atlas pricing"), or the domain form ("atlas.io").
- **Short abbreviation** (three letters or fewer): match only in combination ("eph plumb").
- **Brand that is the product category** ("Example Boilers" selling boilers): match only the full name, never "boilers".

Test: take the top 200 queries by impressions. For each one your regex marks as brand, ask "would a stranger who never heard of the company type this?" If yes, the regex is too wide.

### Writing the regex

Use one case-insensitive regular expression that works in Search Console's "Custom (regex)" query filter, in Data Studio and in spreadsheets. Search Console uses RE2 syntax, so avoid lookaheads.

Patterns:
- Optional space: `example ?plumb` matches "example plumbing", "exampleplumbing", "example plumbers".
- Alternatives: `example ?plumb|eph (plumb|leeds)`.
- Common misspellings: `examp(le|el|lle) ?plumb`.
- Case: Search Console shows queries in lowercase, so case rarely matters there. Start the pattern with `(?i)` anyway, so it works the same in spreadsheets and other tools.

Check it on real data: filter the Queries export with the regex and read the matches and the non-matches near the top. Fix, then save the final pattern in `Brand regex`.

### When Search Console's own brand filter disagrees

Eligible properties have a branded and non-branded query classification in Search Console (also in the API as `brandedClassification`, with data from 21 February 2026). It is Google's own model, so it can differ from your list:

- Google marks more as brand (for example, product names you didn't list): add the real ones to your list.
- Google marks less as brand: keep your list. Your terms are known to be the business.
- Use your regex for anything before February 2026, and for properties without the filter.

## Money pages

A money page is a page where a visit can turn into revenue or a lead in one or two steps. Skills rank work on these pages first when the estimates are close.

### By business type

| Type | Money pages | Usual key events |
|---|---|---|
| SaaS | Pricing, signup, demo, main product and feature pages, comparison and alternatives pages, integrations | sign_up, demo request, trial start |
| Ecommerce | Category and collection templates, product templates, cart | purchase (with revenue), add_to_cart |
| Local service | Service pages, location pages, contact and booking, prices | Form submit, click to call, booking |
| Marketplace | Category and location listings, listing detail pages | Enquiry, booking, signup |
| Lead generation | Service pages, quote forms, calculators | Form submit, call |
| Publisher | Pages with affiliate links or subscription prompts | Affiliate click, subscribe |

### How to find them without asking

1. Read the main navigation and the footer. The commercial pages are almost always linked there.
2. Look for buttons that lead to a form, cart, signup or phone number.
3. With GA4: the landing pages with the most key events from organic search, last 90 days.
4. Record templates as patterns (`/products/*`), not lists of URLs.

### Mistakes to avoid

- Listing only the homepage.
- Listing the thank-you or confirmation page (people don't land there from search).
- Treating every blog post as a money page because it has a signup button. Count it only if GA4 shows it produces key events.
- Forgetting comparison and pricing pages on SaaS sites. They are often the best converters per visit.
