# Joining Search Console and GA4 by URL

Search Console reports full canonical URLs (`https://www.example.com/pricing/`). GA4 reports the landing page path, often with a query string (`/pricing/?utm_source=newsletter`). Join on a normalised key.

## Normalise both sides

Apply in this order:

1. Lowercase the whole URL (paths on most sites are case-insensitive; if the site's paths are case-sensitive, skip this and say so).
2. Remove the scheme and host: `https://www.example.com/pricing/` → `/pricing/`.
3. Remove the fragment: `/guide#step-2` → `/guide`.
4. Remove the query string: `/pricing/?utm_source=x` → `/pricing/`. Keep it only for parameters that create different content the site wants indexed (for example `?page=2` on a paginated list, if those pages are indexable). Write down which parameters you kept.
5. Remove a trailing slash, except for the root: `/pricing/` → `/pricing`; `/` stays `/`.
6. Decode percent-encoding: `/caf%C3%A9` → `/café`.
7. Remove `index.html` or `index.php` at the end.

The result is the join key. Sum GA4 rows that share a key (several query-string variants become one page).

## Things that break the join

| Symptom | Cause | Fix |
|---|---|---|
| GA4 page has sessions, no Search Console row | Search Console assigns clicks to the canonical URL; GA4 records the URL visited | Map the visited URL to its canonical (read the page's canonical tag) |
| Search Console page has clicks, no GA4 row | The page redirects, so GA4 records the target; or the page doesn't fire the GA4 tag | Map redirects; check the tag on that template |
| GA4 landing page is `(not set)` | Sessions that started without a page view (timeouts, server-side events, consent changes) | Report its sessions as unmatched |
| Two hosts (www and non-www, or a blog subdomain) | GA4 strips the host, so `/about` on two hosts merges | Add the host back for subdomains: key = host + path |
| Different languages share paths | `/fr/pricing` vs `/pricing` | Keep the language folder in the key |
| AMP or mobile URLs | `/amp/` or `m.` versions | Map to the main URL |
| Very long URLs cut off | Some exports and tools truncate long URLs | Match on the first 100 characters as a fallback |

## Report what didn't match

After joining, count:

- Search Console pages with no GA4 row, and their clicks.
- GA4 landing pages with no Search Console row, and their sessions.
- The share of organic sessions unmatched.

If more than about 10% of organic sessions are unmatched, show the top 10 unmatched URLs from each side and fix the mapping before building the lists.

## Pooling by template

When pages are too small to judge, group by the first folder (`/blog/`, `/services/`, `/integrations/`) or by a pattern from `seo-context.md`. Sum sessions and key events per group, then compute the group's rate. Report pooled rows with "(template)" after the name.

## Key events checklist

Before trusting a conversion rate, confirm:

- [ ] Which events are marked as key in GA4 (Admin, Data display, Key events), and since when.
- [ ] Each counts something the business values. Remove scroll, file_download and view_item unless the user says they matter.
- [ ] No event fires twice per action (a thank-you page view and a form event both marked as key double-counts leads).
- [ ] Cross-domain tracking is set up if signup, booking or checkout happens on another domain.
- [ ] The value per conversion comes from the user, with the date it was given.
