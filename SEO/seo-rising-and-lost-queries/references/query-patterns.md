# Query patterns for clustering and noise

Regex here uses RE2 syntax, which Search Console, Data Studio (formerly Looker Studio) and GA4 accept. RE2 has no lookaheads or backreferences. In the Search Console website, put `(?i)` at the start to ignore case. Test every pattern on a sample before trusting the counts.

## Question-style queries

Starts with a question word:

```
^(how|what|why|which|when|where|who|whose|can|could|should|would|is|are|does|do|did|will)\b
```

Six or more words (five spaces or more):

```
^(\S+\s+){5,}\S+$
```

Question words anywhere (catches "best way to ... how"):

```
\b(how to|how do|how much|what is|what are|is it|can i|should i|vs|versus|or)\b
```

## Comparison and alternatives

```
\b(vs|versus|alternative|alternatives|compared|comparison|competitor|competitors|instead of|better than|like)\b
```

Pair with competitor names from `seo-context.md` to separate comparison demand from general use of "like".

## Buying modifiers

```
\b(best|top|price|prices|pricing|cost|costs|cheap|cheapest|free|buy|hire|quote|near me|software|tool|app|platform|service|services|company|agency)\b
```

## Years and dates

To normalise roll-overs, replace years before comparing periods:

```
\b20[0-9]{2}\b
```

Replace with `{year}`. Do the same for month names if the site publishes monthly content:

```
\b(january|february|march|april|may|june|july|august|september|october|november|december)\b
```

## Locations

Local intent:

```
\b(near me|nearby|in my area|local|open now)\b
```

Towns or regions: build an alternation from the service areas in `seo-context.md`, for example `\b(leeds|bradford|wakefield|harrogate)\b`. Keep the list to the areas served; a full country gazetteer matches too many words.

## Templates, examples and tools

```
\b(template|templates|example|examples|sample|checklist|calculator|generator|tool|free download|pdf|spreadsheet|excel|google sheets)\b
```

## Noise to remove

Random strings and URLs pasted into search:

```
^[a-z0-9]{12,}$|https?://|www\.|\.com\b
```

Very short or single-character queries:

```
^.{1,2}$
```

Add the site's own login and support patterns to the brand list, not to noise; they are brand navigational searches.

## Clustering by shared words

When no regex fits, cluster by hand:

1. Remove stop words (a, an, the, for, to, of, in, on, with, and, or, my, your) and the normalised `{year}` token.
2. Reduce plurals to the singular ("templates" → "template").
3. Sort the remaining words alphabetically to make a key ("chart gantt template").
4. Group queries with the same key, then merge groups that share two or more key words and the same ranking page.
5. Name each cluster with its most-searched query.

Check every cluster against the ranking page: two clusters ranking with the same page usually belong together; one cluster split across two pages may be a cannibalization case.
