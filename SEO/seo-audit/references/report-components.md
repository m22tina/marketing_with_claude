# HTML report kit: data format and components

`assets/report.html` is a complete, self-contained slide deck: light and dark themes, slides that animate as they open, a grid of every slide, a phone layout (the slides stack into one scrolling page) and print styles (one slide per landscape page). It loads nothing from the internet. You never edit its code; you give it one JSON object and it draws the slides.

Each section becomes one slide, or a few when it has a lot to show: long tables and checklists continue on the next slide, and `issues` gives every finding a slide of its own. Readers move with the arrow keys, the buttons at the bottom, a swipe, or the grid (G); F goes full screen. A link to `#3` opens slide 3, and a link to a section's `id` opens its slide.

## Build a report

1. Copy `assets/report.html` to the output file, for example `seo-audit-example-com-2026-12-10.html`.
2. Write the report JSON (shape below). Keep it valid JSON: double quotes, no comments, no trailing commas.
3. In the copy, replace the text `REPORT_DATA_JSON` (inside `<script type="application/json" id="report-data">`) with the JSON. Before inserting, replace every `<` in the JSON with `\u003c` so no string can close the script tag.
4. Open the file in a browser if you can, step through every slide at desktop width, and look at it at phone width. Check the browser console has no errors. A slide with too much on it is shrunk to fit; if text looks small, split the section or cut rows.
5. Give the user the file. In Claude.ai, attach it or offer it as a download; in Claude Code, give the path.

With a shell, step 3 is one command:

```bash
python3 - <<'PY'
import json, pathlib
data = json.loads(pathlib.Path("report.json").read_text())
html = pathlib.Path("seo-audit-example-com.html")
text = html.read_text().replace("REPORT_DATA_JSON", json.dumps(data, ensure_ascii=False).replace("<", "\\u003c"))
html.write_text(text)
PY
```

Without a shell, use a file edit tool to replace `REPORT_DATA_JSON`, escaping each `<` as `\u003c` by hand.

## Top level

```json
{
  "version": 1,
  "meta": {
    "kind": "SEO audit",
    "site": "example.com",
    "date": "10 Dec 2026",
    "preparedFor": "Optional client or team name",
    "sources": ["Crawl of 212 pages", "Search Console, 28 days"],
    "version": "seo-audit 1.0",
    "lang": "en"
  },
  "theme": "light",
  "sections": [ ... ]
}
```

- `meta.kind` and `meta.site` make the cover title ("SEO audit of example.com") and the browser tab. `date`, `preparedFor` and `sources` go on the cover.
- `theme`: `"light"` or `"dark"` to force one; leave it out to follow the reader's system. Readers can switch with the button at the bottom.
- `ledes`: leave it out. Slides show titles without subtitles, and the hero `verdict` and the grey `why` lines on the fix-first slide are hidden too. Set `"ledes": true` only if the user asks for more text on the slides.

Top-level `workbook`: `"seo-audit-example.com.xlsx"` or `{ "href", "label" }`. Each finding slide then links to the spreadsheet next to its severity.

Top-level `files`: a list of `{ "kind": "sheet" | "doc" | "prompt", "href", "label", "text" }`. The cover shows a link for each, and a "Your files" slide (type `files`, added at the end of the deck) shows them as cards. A `sheet` entry also works as `workbook`. Use plain file names (`seo-audit-example.com.xlsx`): relative links work when the folder is opened from disk.

## Text in any field

Plain text. Two inline styles work everywhere a field says *rich*: `` `code` `` and `**bold**`. Nothing else is interpreted: HTML in the data shows as text, which keeps the page safe. Links work only in fields named `link` or `href` (`https://`, `http://`, `mailto:` or `#section-id`).

## Section fields every type accepts

| Field | Use |
|---|---|
| `type` | One of the component names below (required) |
| `id` | Anchor for links (`#issues`) and the top-bar menu |
| `nav` | Short label (one or two words) shown at the top right of the slide and under its thumbnail in the grid |
| `eyebrow` | Used as the slide label when there's no `nav` |
| `title` | The section's headline, written as the finding, not the topic: "Feature pages are hidden from Google", not "Indexing" (rich) |
| `lede` | One or two sentences under the title (rich). Hidden unless the top level sets `"ledes": true`: put the point in the title instead |
| `note` | A short footnote for a needed caveat, under about 8 words ("Lab data only: no real-user data yet") |

## Components

### hero
The opening, drawn as two slides: a cover (the first two scores as rings, the report name, date and sources) and "The short version" (the title, verdict, cap banner, each score's note and the coverage line). Use once, first.
```json
{ "type": "hero", "eyebrow": "SEO audit", "title": "Google can reach example.com, but your feature pages are hidden from it",
  "meta": [{ "label": "Pages", "value": "212 crawled" }],
  "scores": [
    { "label": "SEO health", "value": 40, "grade": "At risk", "note": "Held at 40 by one blocker" },
    { "label": "AI visibility readiness", "value": 64, "grade": "Needs work", "note": "Perplexity can't read you" }
  ],
  "verdict": "One or two sentences, written from the findings.",
  "cap": { "title": "Score held at 40.", "text": "Why.", "fix": "What lifts it." },
  "coverage": [{ "state": "ok", "text": "212 pages crawled" }, { "state": "warn", "text": "4 checks need Search Console" }] }
```
Add `"short": false` to skip "The short version" slide. `value` 0–100, or `null` for "not measured". The first score is the outer violet ring with its number in the middle; the second is the inner ring. With no scores the cover shows the title alone.

### stats
A row of big numbers. `{ "type": "stats", "items": [{ "value": 24, "of": 30, "label": "Questions answered", "sub": "rich", "tone": "ok" }] }`. Numbers count up; `value` can also be text. `tone`: `ok`, `warn`, `bad`, `brand`. `decimals` for decimal numbers, `unit` for a small unit after the number.

### actions
The top fixes as a numbered list on one slide (best with 3, works with 2–5). Items: `title` (the problem), `why`, `fix_title` (the instruction, shown bold), `fix`, `severity`, `impact`, `effort`, `owner`, `reach` (text like "9 pages"), `skill` (the skill to run next), `link`.

### checklist
What's working, or any pass/warn/fail list. Items: `title`, `note`, `state` (`ok` default, `warn`, `bad`, `na`).

### scorecard
Area rows with a bar, next to the hero's score rings. Areas: `name`, `sub`, `score` (0–100 or null), `status` (`ok`, `warn`, `bad`, `na`), `statusText` ("2 issues"), `top` (the area's top issue), `link`.

### issues
The fix queue: one summary slide listing every issue (severity, area, owner, time; a row opens that issue's slide), then one slide per issue with the evidence. Set `"summary": false` to skip the summary slide, which is what you want when findings are split into one `issues` section per chapter. Items:

| Field | Use |
|---|---|
| `id` | Number or short id; the card's anchor becomes `#iss-<id>` |
| `job` | Job number shared with the spreadsheet and summary (`J01`), shown before the severity |
| `steps` | Numbered steps for the developer; go into the ticket and the spreadsheet |
| `severity` | `critical`, `high`, `medium`, `low` or `tip` |
| `title`, `summary` | The problem in plain words; one line under it |
| `area`, `owner`, `effort` | Shown as tags; `owner` drives the filter |
| `reach` | `{ "n": 9, "total": 9, "unit": "feature pages", "note": "optional" }` draws a bar |
| `why` | Why it matters (rich) |
| `evidence` | List of `{ "label", "url", "code" }` (a raw header, HTML line or command output, shown monospaced) or `{ "label", "text" }` |
| `urls`, `moreUrls` | Up to 12 example URLs are shown; `moreUrls` adds "and N more" |
| `explain` | One plain sentence shown under the title that explains the problem further, for a reader who has never done SEO ("A full copy of the website on staging.example.com is open to the public and tells Google to index it.") |
| `fix_title` | The fix as a short instruction ("Shut the staging copy out of Google"). Shown in bold at the start of the fix box |
| `fix` | What to do, after `fix_title` (rich) |
| `fixes` | Platform tabs: `{ "Shopify": "...", "WordPress": "...", "Nginx": "..." }` |
| `code`, `codeLabel` | A ready-to-paste snippet (redirect rule, meta tag, JSON-LD), shown as a light "Add this" card; `codeLabel` renames it |
| `verify` | "Done when": how to confirm the fix worked (rich) |
| `skill` | The skill that goes deeper |
| `side` | Optional. One or more visuals for the right column, each `{ "type", "label", ... }`: `table`, `bars`, `compare` or `scale`. When set, `evidence` isn't drawn on the slide but still goes into the prompt |
| `visual` | Optional. Draws a picture of the problem on the issue's slide instead of the evidence blocks: any `table`, `matrix`, `links`, `bars`, `compare`, `serp` or `browser` object (same fields as the component, without `title`). Use it when the problem is easiest to see: a table of the affected pages with their status, the links pointing at a page, before and after |

An issue slide shows only the title, the `explain` line under it, a meta row (severity, owner, time), the big reach number, the fix and two buttons. `summary`, `why`, `verify` and `urls` stay in the data and go into the copied prompt and ticket, so still fill them. "Pages affected" shows only when there's no evidence or `side` visual. Keep titles under about 60 characters.

The `scale` visual is a good / needs work / poor bar with a marker, for CLS, LCP and similar: `{ "type": "scale", "name": "CLS", "value": 0.31, "display": "0.31", "good": 0.1, "poor": 0.25, "max": 0.5, "events": [{ "value": 0.31, "label": "Now", "at": "Dec" }] }`.

Each issue slide has two buttons, both built from these fields: "Copy as a ticket" copies a plain-text ticket, and "Copy prompt to fix" copies a ready-to-paste prompt for an AI coding agent (Claude Code, Cursor, Codex) with the site, issue, why it matters, evidence, pages, fix, code, steps and how to verify. Items with `severity: "tip"` don't get a slide each: they render together with the section's optional `checked` cards (`{ title, text, state, note }`, with `checkedTitle` and `checkedLede`) on one "Checked, and nothing to fix" slide. The slide's link is `#iss-<id>`.

### quadrant
Impact against effort, with quick wins top left. Points: `n` (the number shown), `label`, `impact` 0–10, `effort` 0–10, `severity`, `link`. Optional `labels` to rename the four zones.

### matrix
A grid of states, such as which bots can read the site. `columns` (headers), `rowHeader`, `rows`: `{ "label", "sub", "cells": [{ "state": "ok", "text": "200" }] }`. A cell can be plain text. `note` below. Nine rows per slide.

### table
A plain table. `columns`, `rows` (arrays of cells: text, a number, or `{ "state", "text", "sub" }`; or `{ "cells": [...], "highlight": true }` to tint a row violet), `numeric` (indexes of right-aligned number columns), `widths` (CSS column widths, e.g. `"1.6fr 1fr 1fr"`), `perSlide` (rows per slide, default 10), `note`.

### compare
Two or three columns of label/value pairs side by side, such as raw HTML vs rendered, before vs after, you vs a competitor. `columns`: `{ "title", "sub", "state", "stateText", "items": [{ "label", "value", "state" }] }`.

### gauges
Core Web Vitals style meters with good/needs-work/poor bands. `metrics`: `{ "label", "value", "unit", "good", "poor", "max", "note" }`. Lower is better unless `"lowerIsBetter": false`. `value: null` shows "No data".

### serp
Search result previews. Items: `url`, `title`, `description`, `titleCut` and `descriptionCut` (character position where results will likely cut it; the rest is highlighted), `note`.

### outline
A heading tree. Items: `{ "level": 1, "text": "...", "flag": "Missing", "state": "warn" }`.

### funnel
Steps from found to indexed (or any narrowing count). Steps: `label`, `value`, `note`.

### bars
Horizontal bars. Items: `label`, `value`, `display` (text to show instead of the number), `tone` (`ok`, `warn`, `bad`, `brand`, `fg`), `highlight` (the user's own row, drawn in violet). `max`, `unit`, `note`.

### line
A line chart that draws itself. `labels` (x-axis text), `series`: `{ "name", "values": [..], "color", "dashed" }`, `markers`: `{ "at": index, "label": "Core update" }`, `min`, `max`, `area` (`false` to drop the fill under the first line), `note`.

### donut
Parts of a whole. Items: `label`, `value`, `display`, `tone`, `highlight` (the user's own slice, drawn violet; the rest are greys). `center`: `{ "value": "212", "label": "pages" }`; left out, it shows the highlighted slice's share.

### links
Which pages link where, with the one that's missing highlighted. `source`: `{ "label": "Links to other pages on the site", "sub": "From the homepage" }`; `targets` (up to 8): `{ "label": "/features", "value": 5, "unit": "links", "display": "optional text", "highlight": true }`; `note`.

### delta
Changes since the last run. Items: `{ "value": "5", "label": "Fixed since 3 Nov", "tone": "ok" }`.

### roadmap
Phases left to right. Phases: `label` ("Days 1–30"), `title`, `items`: `{ "title", "owner", "effort", "after" }`.

### text
Paragraphs and an optional callout. `paragraphs` (list, rich), `callout`: `{ "tone": "warn", "text": "..." }` (tones: default violet, `ok`, `warn`, `bad`).

### notes
Cards of bullet lists, for the fine print. `groups`: `{ "title", "items": [..] }`.

### browser
The real page in a browser frame, with numbered markers on it and their notes beside it. Use it for the homepage or a money page, before the findings it explains. Fields: `url` (shown in the address bar), `image` (a screenshot as a `data:image/jpeg;base64,...`, `png` or `webp` URI; anything else is ignored), `alt`, `markers`: `[{ "x": 62, "y": 8, "label": "The menu links only to sign-up" }]` with `x` and `y` in % of the screenshot. Take the screenshot at 1280×800 with Playwright, crop to the first screen, and save as JPEG around quality 70 so the file stays under about 100 KB. Also works as an issue's `visual`. No screenshot tool: skip the slide rather than draw a fake page.

### explorer
Every crawled URL in one searchable table, with filters (All, With issues, Not indexable, Errors). Fields: `pages`: `[{ "url", "status", "indexable": false, "why": "Canonical elsewhere", "title", "words", "inlinks", "clicks", "issues": [{ "text": "Empty meta description", "bad": false }] }]`, `"clicks": true` to show the clicks column (only with Search Console data). Sort issues first, then by clicks or links in. In an audit, build it straight from `crawl/pages.jsonl`; keep every URL, the table scrolls.

### checks
Every check run, with tallies and filters. `groups`: `[{ "area": "Indexing", "items": [{ "id": "IDX-001", "title": "Important page has noindex", "state": "pass", "note": "No noindex on any of 67 pages" }] }]`. States: `pass`, `fail`, `partial`, `not_checked`. `note` is what you saw, in a few words.

### locked
What the audit couldn't check. `items`: `[{ "title": "Which AI bots actually read the site", "text": "What it would show", "needs": "crawler logs" }]`. `needs` names the missing source; the slide adds "Needs" in front of it.

### chapter
A dark divider slide that starts a new part. `label` ("Part 2"), `title`, `lede`, `id`, `nav`.

The header shows the site name, not a logo; set top-level `brand` to change it. The look is neutral: white slides, one orange accent (#FF4F30), no company logos.

## Writing rules for any report

- **Lead with the answer.** The hero title says what's wrong and what it costs, in the reader's words, from this site's data.
- **Put the point in the title.** Slides don't show subtitles by default.
- **Every title is a finding.** "Feature pages are hidden from Google", not "Indexing".
- **Numbers come from the data.** No traffic or money estimates unless they come from the user's own numbers, and say so when they do.
- **Say what you didn't check.** Every report ends with a notes section for not checked, not scored and how it was checked.
- **One idea per slide.** Long lists of pages and checks belong in `explorer` and `checks`, not on the story slides.
- **Plain words.** No jargon without a short explanation the first time.


### Site logo

Top-level `meta.logo`: a `data:image/...;base64,` URI from `scripts/get_logo.py`. It shows in every slide's header and on the cover. Anything else is ignored, so a broken image never shows.
