# Fix playbook for seo-striking-distance

How to do each of the five fixes well, and how to check it worked. Pick one fix per page; this file is for doing it.

## 1. Rewrite the title (and H1)

Use when the title or H1 is missing the main words of the page's top seo-striking-distance query.

1. List the page's top 5 queries by clicks and by impressions. The title must still fit the biggest one.
2. Put the query's main words in the first half of the title. Keep the natural word order people search in.
3. Add one reason to click that the other results don't offer: a number, a format, a year only if the content is dated, the audience ("for agencies"), or a concrete outcome.
4. Keep it to about 50 to 60 characters, main words first (a rule of thumb: Google sets no limit but cuts titles to fit the screen). Google may still rewrite it.
5. The H1 can be longer and plainer. It must say the same thing as the title.
6. Don't add the brand at the start unless the brand is well known in the market; at the end is fine.

Example: "Gantt charts | Example" becomes "Gantt Chart Software: Plan Timelines and Dependencies | Example".

Don't:
- Stuff two queries into one title with a separator ("Gantt Chart Software | Online Gantt Chart Maker").
- Write a title that promises something the page doesn't have.
- Change the URL. A title rewrite never needs one.

Check after 28 days: position and CTR for the top query. A title change usually moves CTR first, position later or not at all. More: the `seo-titles-and-descriptions` skill.

## 2. Add the missing section

Use when the top 3 results answer a question this page skips.

1. Write down the question exactly, from the top results' headings or "People also ask".
2. Use the question (or a plain version of it) as an H2 or H3.
3. Answer it in the first one or two sentences under the heading, in 40 to 60 words. Then give detail: steps, a table, an example.
4. Place it where a reader would expect it, usually after the introduction for definitions and comparisons, and later for edge cases.
5. Add something the top results don't have: your own data, a worked example, a screenshot of the real product, a price range from real jobs.
6. Link from the new section to the page's money page with descriptive text.

Signs you need a new page instead: the top 3 results are whole pages about the sub-topic, and the section would be longer than the rest of the page.

## 3. Refresh a thin or outdated page

Use when the page is much shorter, older or less specific than the top 3.

Checklist:
- [ ] Replace outdated facts, prices, screenshots, product names and years.
- [ ] Cover every subtopic that two or more of the top 3 cover.
- [ ] Add one thing only you can show (data, a case, a template, a photo of real work).
- [ ] Put the main answer in the first 100 words.
- [ ] Remove sections that no longer help (old news, dead tools).
- [ ] Update the visible "updated" date only if the content really changed.
- [ ] Keep the URL.

Length is a symptom, not a goal. Match the depth of the top results, not their word count.

## 4. Add internal links

Use when few pages link to the target, or only menus and tag pages do.

1. Find pages that already mention the topic. With no tools: search `site:example.com "gantt chart"`. With Search Console: Links, Internal links, then the target URL shows how many pages link to it today.
2. Pick 3 to 5 linking pages, strongest first: pages with the most clicks or external links, and on the same topic.
3. In each, add one link in the body text, near the first mention, with the query's words (or a close variant) as link text. "Gantt chart software", not "click here".
4. Don't use the exact same link text on every page; vary it naturally.
5. Don't link from the footer or a sitewide block; body links count for more and read as editorial.

Check: Search Console's Internal links count for the page rises after recrawl. Position change usually takes 2 to 6 weeks.

## 5. Two pages rank: stop

If two of your pages each take 10% or more of the query's impressions, fixing one may hurt the other. Run `seo-cannibalization` first, pick the owner page, then come back.

## Which fix first when two apply

| Both apply | Do first | Why |
|---|---|---|
| Title missing words + few internal links | Title | Fastest, affects CTR immediately |
| Missing section + thin page | Refresh (it includes the section) | One edit, one re-crawl |
| Missing section + few internal links | Section | Links to a page that doesn't answer the query don't help |
| Anything + intent mismatch | Neither: leave it or suggest a new page | Editing can't change the page type |

## Measuring

- Wait 28 days after Google has recrawled the page (URL Inspection shows the last crawl date).
- Compare the 28 days after with the 28 days before, for the same queries, and against how the rest of the site moved. The `seo-change-impact` skill does this.
- Judge on clicks and position together. Position up with clicks flat often means a results-page feature takes the click; check with `seo-ctr-leak`.
