# The audit report: what goes in, in what order

The report tells one story about this site: **what's wrong, why, what to do first, and what we couldn't see.** The owner reads the first five slides; a developer reads the finding slides and the explorer. Build it with the kit in `report-components.md`. A complete example is `example-report.json`.

## Story rules (read before writing any JSON)

1. **Write the titles first, as a list, before anything else.** Read them top to bottom: they should explain this site's problem to someone who sees nothing else. Every title is a sentence of 4 to 12 words with a fact from this site in it, and titles join with words like "but", "so" and "that's because". Labels such as "Internal links" or "Structured data" are not titles.
2. **One title per slide.** No subtitles, eyebrows, disclaimers or footnotes on slides, except the one-line `explain` under each issue title. Detail goes in the visual, the fix box, or the fine print.
3. **Chapters by cause.** Group findings into 3 to 5 `chapter` slides named after what is going wrong on this site ("Google is being sent to the wrong address"), not after check families. Order chapters by the size of the problem.
4. **One finding, one slide, one picture.** Every finding slide gets a visual made from this site's real material: the page itself in a `browser` frame with numbered markers (from a screenshot you took), the search result as it shows today (`serp`), a `links` map, a `table` of the affected URLs, the field-data scale for speed, the paste-ready code. Text cards, arrow chains and bullet lists are never the main visual.
5. **20 to 80 words a slide.** If a slide needs more, it's two findings or the detail belongs in the explorer.
6. **Numbers as digits, with what they compare to** ("29 of 51 blog posts"), never "1 of 1". No em dashes.
7. **Show the work at the back.** The `explorer` slide holds every crawled URL with its status, indexable state, title, words, links in, clicks if known, and the issues found on it. The `checks` slide holds every check run with Pass, Fail, Partial or Not checked and what you saw. These two slides are why the story slides can stay short.
8. **Tune it to the site.** Use the site's own page names, templates and numbers everywhere. Leave out sections that don't apply instead of filling them with "N/A".

## Slide order

| # | Section (type) | Content | Skip when |
|---|---|---|---|
| 1 | Verdict (`hero`) | Title = the main finding in one sentence, with the site name. Scores: SEO health first, AI visibility readiness second. Cap banner if a gate applied. Coverage lines: URLs crawled, URLs Google inspected (or "Indexing: not checked"), checks run, sources not connected | Never |
| 2 | Fix first (`actions`) | The top 3 (up to 5) fixes from the fix order, each linked to its finding slide (`#iss-<id>`) | Nothing to fix |
| 3 | What we read (`stats`) | 3 or 4 numbers: URLs crawled, URLs Google inspected, clicks in the period, checks run | Never |
| 4 | Chapter 1 (`chapter`) then its findings | One `issues` section per chapter with `"summary": false`, one slide per finding, each with its visual. Put a `browser` slide of the real page before the finding it explains | Never |
| 5 | Chapters 2 to 5 | Same pattern. Speed, markup and search-result findings usually form one chapter about how the site shows in results | Never |
| 6 | AI chapter (`chapter`, `matrix`) | Title from what you found ("AI search can read the site; it can't tell who runs it"). The per-engine access matrix, then any AI-readiness findings | Never |
| 7 | Couldn't check (`locked`) | Every check skipped for missing data, grouped by source (Search Console, GA4, Bing, real-user speed, crawler logs), each with what it would have shown | Every source was connected |
| 8 | Plan (`quadrant`) | Impact vs effort for every finding | Under 4 findings |
| 9 | Every page (`explorer`) | All crawled URLs, issues first | Never |
| 10 | Every check (`checks`) | All checks, grouped by area | Never |
| 11 | What's working (`checklist`) | 4 to 6 things to protect, each with its fact | Optional when the story already shows them |
| 12 | Since last time (`delta`) | Fixed, new, still open and regressed | First run |
| 13 | Fine print (`notes`) | Data used and dates, not scored on purpose, not checked | Never |

`scorecard`, `funnel`, `gauges`, `serp`, `compare` and `roadmap` are still available; use them as the visual of a finding or when the site needs them, not as fixed slides.

Give every section a short `nav` label: it's the label on the slide and in the grid.

## The `locked` slide

Add it whenever any account source was missing. List only checks that were really skipped, each with the source it needs (`needs`). Set `"offer": false` so no offer panel is shown.

## Writing each part

- **Hero title**: the single most important thing, with the site name: "Google can reach example.com, but your feature pages are hidden from it". If nothing serious is wrong, say that: "example.com is in good shape; three small fixes would help".
- **Verdict**: put it in the hero title: what's wrong and what it affects. Slides show no subtitles unless `"ledes": true`. No score talk; the rings show the score.
- **Cap banner**: the gate in plain words, and the score after the fix ("Remove the header and it can rise to 70").
- **Actions**: the `title` states the problem ("Feature pages send a noindex header"); `fix_title` is the fix as an instruction ("Remove the noindex header from feature pages"); `why` says what it costs; `fix` says exactly where.
- **Issue slides**: `title` states the problem, never the fix ("Feature pages send a noindex header"); `explain` is one plain sentence under it that explains the problem further; `fix_title` is the fix as a short instruction ("Remove the noindex header from feature pages"), shown in bold at the start of the fix box, and `fix` follows it; `summary` adds the scale; `evidence` quotes what you saw, never a paraphrase; `verify` is a check the reader can run (a curl command, a Search Console report, a re-crawl).
- **Platform tabs** (`fixes`): only for the platforms that fit this site (the detected one first, then the server or CDN). Don't add tabs for platforms the site doesn't use.
- **Severity words** are fixed: Critical, High, Medium, Low, Tip.
- **Owners**: Developer, Content, Marketing, You.
- **Not checked**: name each check family you couldn't run and what would let you ("Search Console's AI setting: needs access").

## Also save the findings

Next to the HTML, save the same JSON as `seo-audit-<domain>.json`. On the next run, read it first and fill the `delta` section: fixed (in the old file, gone now), new (not in the old file), still open, and regressed (severity went up). Match findings by check id and template, not by wording.

## Chat summary

After the file, post a short summary in the chat (the report is the deliverable; the chat says where it is and what matters):

```markdown
**SEO audit: example.com** · SEO health 40 (held by a blocker) · AI readiness 64

1. Remove the noindex header from /features/ (critical, 15 min, developer)
2. Put feature page text in the HTML (high, 1–2 days, developer)
3. Fix 41 redirected blog links (high, 2 hours, content)

Working: real-user speed passes, one clean URL version, sitemap accurate.
Not checked: Search Console settings, server logs, backlinks.

Folder: seo-audit-example.com/
- Report: seo-audit-example.com.html (start here)
- Spreadsheet: seo-audit-example.com.xlsx (every page, every check, the jobs)
- Audit doc: seo-audit-example.com-doc.html (the findings explained, then the fix prompt)
- Fix prompt: fix-prompt-example.com.txt (paste into Claude Code, Cursor or Codex)
```

If you can't write files, post the report as Markdown with the same order: verdict and scores, fix first, what's working, scorecard table, fix queue (one block per finding with evidence, fix and done-when), AI readiness table, roadmap, fine print.
