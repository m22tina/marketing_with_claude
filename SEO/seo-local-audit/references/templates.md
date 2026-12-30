# Local SEO audit: copy-ready templates

Fill the brackets with the business's real details. Delete any line you can't fill truthfully.

## Business Profile description (750 characters maximum)

Say what, where, for whom, and why choose you, in that order. No links, no prices that change often, no all-caps, no keyword lists.

```
[Business name] is a [trade] serving [town 1], [town 2] and [area] since [year]. We [main service 1], [main service 2] and [main service 3] for [homes / businesses / landlords]. [One proof point: e.g. "Our engineers are [accreditation] registered" or "Over [number] jobs completed in [area]".] [What makes booking easy: e.g. "Fixed prices quoted before we start" or "Same-day visits on weekdays".] Call [phone] or book online.
```

Count the characters before handing it over. If it's over 750, cut the proof point first.

## Posts (3 ideas, each 150 to 300 words of text plus a real photo)

1. **A recent job**: "[Service] in [street or neighbourhood, town]: what we found, what we did, how long it took." Photo of the work. Button: Call or Book.
2. **A seasonal check**: "[Season] is coming: [3 things to check] before [problem] happens." Button: Learn more, to the matching service page.
3. **A price explainer**: "What does [service] cost in [town]? Typical range [low] to [high], and what changes it." Button: Get a quote.

Post one a fortnight at least. Use real photos of the team and the work, not stock.

## Review request (send to every customer the same way, after every job)

**Text message**
```
Hi [first name], thanks for choosing [business name] for your [service] today. If you have a minute, we'd value an honest review: [short review link]. Thank you, [staff name]
```

**Email**
```
Subject: How did we do on your [service]?

Hi [first name],

Thanks for having [staff name] round on [day]. We'd be grateful for an honest review of the job, good or bad. It helps neighbours in [town] choose, and tells us what to improve.

Leave a review: [short review link]

[staff name]
[business name], [phone]
```

Rules for the business: send it to every customer, not only the happy ones; offer nothing in return; never write reviews for customers or ask staff and family to post them. Get the short review link from the Business Profile ("Ask for reviews").

## Review replies

**Positive**
```
Thanks [first name]. Glad the [service] in [town] went smoothly. [One specific detail from their review.] [Staff name] will be pleased to hear it.
```

**Negative** (reply within 2 working days, calm, no customer details)
```
Hi [first name], I'm sorry the [service] didn't go as it should. That isn't our standard. I'd like to put it right: please call me directly on [phone] or reply to [email]. [Owner name], [business name]
```

Never argue facts in public, offer refunds publicly, or name the customer's address.

## LocalBusiness JSON-LD

Use the most specific schema.org type (Plumber, Electrician, HVACBusiness, Dentist, LegalService, AutoRepair, and so on). Every value must match the Business Profile exactly. Put it on the homepage, or on each location page for multi-location businesses with that location's details.

**Storefront business**
```json
{
  "@context": "https://schema.org",
  "@type": "Plumber",
  "name": "[Business name exactly as on signage]",
  "url": "https://[domain]/",
  "telephone": "+[country code][number]",
  "image": "https://[domain]/[photo of premises or team].jpg",
  "priceRange": "[e.g. ££]",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "[street]",
    "addressLocality": "[town]",
    "postalCode": "[postcode]",
    "addressCountry": "[two-letter code, e.g. GB]"
  },
  "geo": { "@type": "GeoCoordinates", "latitude": [lat], "longitude": [lng] },
  "openingHoursSpecification": [
    { "@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "08:00", "closes": "18:00" }
  ],
  "areaServed": ["[town 1]", "[town 2]"]
}
```

**Service-area business with a hidden address:** keep `address` to `addressLocality`, `addressRegion`, `postalCode` (if public) and `addressCountry`; leave out `streetAddress` and `geo`, and list every town in `areaServed`. Don't publish in markup what the profile hides.

Check the finished block with Google's Rich Results Test. Docs: https://developers.google.com/search/docs/appearance/structured-data/local-business

## Service page outline

```
Title: [Service] in [Town] | [Business name]
H1: [Service] in [Town]

- Two sentences: what you do, where, and how fast.
- Prices: typical range and what changes it.
- What's included, step by step.
- Proof: 3 photos of real jobs in the area, 2 or 3 reviews that mention the service, accreditations.
- Areas covered: the towns, linked to their pages if they have them.
- Call and book buttons near the top and at the end.
```

## Location page: the proof test

Write a town page only if you can fill at least three of these with real material:
- Jobs done in the town (with photos or short write-ups)
- Reviews from customers in the town
- Local prices, rules or conditions (permits, water hardness, building types)
- The team member who covers the town
- Response time to the town
