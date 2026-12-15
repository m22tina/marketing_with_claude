# Don't report these as issues

Many audit tools still flag the items below. Leave them out of the score. If the user asks about one, or it is worth a line, put it in the report's "Not scored on purpose" list or as a `tip` with the reason. The exceptions in the right-hand column say when a version of it does matter.

| # | What tools flag | What to do instead |
|---|---|---|
| M-01 | Missing or "too few" meta keywords | Ignore. Google hasn't used meta keywords since at least 2009. Bing has said stuffed keywords tags can be a spam signal, so if present they should be short or removed. |
| M-02 | Low text-to-HTML ratio | Ignore. Mueller (2023): "makes absolutely no sense at all for SEO... ignore any report that gives you a text:html ratio". |
| M-03 | Word count below X (200, 300, 1,500...) | Don't flag absolute counts. Word count isn't a quality or ranking factor; Google's 2026 AI guide: "There's no ideal page length". Use relative thinness (CONT-001) instead. |
| M-04 | W3C HTML validation errors | Ignore except errors that break parsing of the head (META-018) or structured data. Mueller: valid HTML isn't a ranking factor; Google: "the web in general is not valid HTML, and Google can understand it". |
| M-05 | "Toxic" backlinks / toxicity score → disavow | Don't recommend disavowing from a tool score. Disavow only with a manual action or a large self-built link scheme. Illyes: ignore suspected sabotage links. |
| M-06 | llms.txt missing / malformed (as SEO or ranking issue) | Info only. Google (Jun 2026): not needed for Google Search, no positive or negative effect on visibility or rankings; fine to keep for other services. |
| M-07 | "Content not chunked for AI" / "content too long for AI" | Ignore. Google: no requirement to break content into tiny pieces; no ideal length. |
| M-08 | "Missing AI schema" / "needs FAQ schema for AI Overviews" | Ignore. Structured data isn't required for generative AI search and there's no special markup. FAQ rich results ended May 2026. |
| M-09 | "Low semantic HTML usage" as an SEO error | Low/a11y only. Google: not required to have perfectly semantic HTML; focus on readability. |
| M-10 | Title over 60 characters / 580 px = error | Info only (truncation). Google: no limit on `<title>` length; it's truncated to fit the device. |
| M-11 | Meta description too long/short = error | Info only. No length limit; Google often writes its own snippet. |
| M-12 | Multiple H1 tags | Not an issue for Google (Mueller). Flag only if several equally prominent headings make the main title unclear. |
| M-13 | H1 identical to title | Not an issue; often ideal. |
| M-14 | Heading levels skip (H2 → H4) as SEO issue | Accessibility (low) only; no SEO effect documented. |
| M-15 | Sitemap `priority` / `changefreq` missing or wrong | Ignore: Google and Bing ignore both. |
| M-16 | `crawl-delay` missing (or present) for Google | Google ignores crawl-delay. Bing and Anthropic honour it, so if present, just check the value isn't huge (e.g. > 10 s for Bing). |
| M-17 | rel=next/prev missing or broken | Google hasn't used it since 2019. Info only. |
| M-18 | "Use the URL Parameters tool" | Tool removed from Search Console in April 2022 (still recommended in some older checklists, e.g. Moz). Recommend canonical/robots/linking instead. |
| M-19 | Mobile Usability report / Mobile-Friendly Test failures | Both retired Dec 2023. Use Lighthouse and the MOB checks in `checks-experience.md`. |
| M-20 | Lighthouse SEO or Performance score as a ranking metric | Lab scores aren't used for ranking; field CWV (CrUX) are part of page experience. A 100 SEO score only means ~8 basic checks pass. |
| M-21 | "Font size too small" / legacy Lighthouse audits (offscreen images, preload fonts, uses-rel-preload, document.write) | Removed in Lighthouse 13 (Oct 2025); not SEO signals. Keep only as UX notes. |
| M-22 | FID (First Input Delay) | Replaced by INP in Mar 2024 and removed from Chrome tools Sep 2024. Never report FID. |
| M-23 | Missing FAQPage / HowTo / sitelinks search box / course info / claim review / estimated salary / learning video / special announcement / vehicle listing / practice problem markup | No Google rich result any more. Never flag as missing; flag existing markup only as info. Dataset is for Dataset Search only. |
| M-24 | "Not using AMP" | AMP isn't required for anything (Top Stories dropped the requirement in 2021); since Jul 2026 Google links to the publisher's AMP host directly. |
| M-25 | Domain Authority / Domain Rating / Authority Score / Trust Flow as Google metrics | Third-party estimates. Google: third-party tools don't have access to its ranking data. |
| M-26 | Keyword density / "LSI keywords" / exact keyword in every heading | Not how Google works; AI systems understand synonyms. Flag only real keyword stuffing (CONT-010). |
| M-27 | Readability score too low (Flesch etc.) | UX advisory only; not a ranking factor. |
| M-28 | Spelling/grammar errors as ranking issue | Mueller: typos aren't a ranking factor. Report as UX/trust (low). |
| M-29 | "AI-generated content detected" | Google judges quality, not production method; detectors are unreliable. Report scaled low-value patterns (CONT-004/005) instead. |
| M-30 | Underscores in URLs (high severity) / "rewrite URLs to add keywords or remove stop words" | Hyphens are recommended for new URLs, but changing existing URLs costs more than it gains. Low at most; stop words are a non-issue. |
| M-31 | Image filename not descriptive / image `title` attribute missing / alt over 100 chars | Minor at best; title attribute has no documented search use. Alt text matters (IMG-001). |
| M-32 | Decorative images with `alt=""` flagged as missing alt | Correct practice (WCAG). Don't flag. |
| M-33 | Self-referencing canonical missing = error | Recommended, not required. Low at most. |
| M-34 | x-default missing on every multilingual page | Optional; useful on selector/redirecting pages. |
| M-35 | `<html lang>` / Content-Language / geo meta tags as Google signals | Google uses visible content to determine language and ignores lang attributes; Mueller: Google doesn't use geo meta tags. Keep `lang` for accessibility and Bing. |
| M-36 | Bounce rate > 70% (or 80%) | Not a Google signal; GA4 uses engagement rate; high bounce is normal for answer pages. |
| M-37 | Too many on-page links (the old "100 links" rule) | Not a limit; flag only extreme cases (thousands) as low. |
| M-38 | Nofollow missing on external links | Only paid/sponsored and UGC links need qualifiers. Editorial links don't. |
| M-39 | Security headers (CSP, X-Frame-Options, Permissions-Policy, SRI) as ranking issues | Security hygiene (low), not ranking. HTTPS itself matters. |
| M-40 | HTTP/2 not enabled as SEO issue | No ranking benefit; Googlebot uses h2 only when beneficial. Performance note only. |
| M-41 | Every 404 in Search Console needs fixing | Google (Nov 2026): 404s for removed or never-existing URLs are normal, don't harm indexing or ranking, and don't drain crawl budget. Fix only those with links/traffic. |
| M-42 | Blocking Google-Extended removes you from AI Overviews (or blocking it helps rankings) | Google-Extended doesn't affect Search inclusion or ranking; AI Overviews/AI Mode are controlled by the Search generative AI control and snippet controls. |
| M-43 | Blocking GPTBot removes you from ChatGPT search | GPTBot is training; ChatGPT search uses OAI-SearchBot (independent setting). |
| M-44 | Social share buttons / social profile links / OG tags as ranking factors | Not ranking factors. og:image matters for thumbnails (SOC-001). |
| M-45 | Changing "last updated" dates to look fresh | Don't advise; Google warns against date changes without real updates (CONT-008). |
| M-46 | Seeking mentions/"citations" through paid listicles for AI visibility | Google: inauthentic mentions aren't as helpful as they seem; spam systems apply to AI features. |
