# AI search visibility: bot reference

The robots.txt token each operator documents, what the bot is for, and what blocking it changes. Facts as of December 2026; vendors rename bots and change rules often, so re-check the operator's own bot page when something looks off. Match robots.txt groups by token, case-insensitively. A bot follows the most specific group that names it, and falls back to `User-agent: *` only if no group names it.

## Answer and search bots (block these and the site drops out of that tool's answers)

| Token | Operator | Purpose | Blocking it means |
|---|---|---|---|
| OAI-SearchBot | OpenAI | Builds the index ChatGPT search uses | Pages stop appearing as ChatGPT search results and citations |
| Claude-SearchBot | Anthropic | Index for Claude's search answers | Pages stop being used in Claude's search answers (Anthropic: "may reduce your site's visibility") |
| PerplexityBot | Perplexity | Index for Perplexity answers. Perplexity says it isn't used to train models | Pages stop appearing as Perplexity sources |
| Bingbot | Microsoft | Bing's index, used by Copilot and Bing's AI answers, and one of ChatGPT search's sources | Removes the site from Bing, Copilot and its partners |
| Googlebot | Google | Google's index, used by AI Overviews and AI Mode | Removes the site from Google Search and its AI features |
| Applebot | Apple | Index for Siri, Spotlight and Safari suggestions (renders JavaScript) | Pages drop out of Apple's search features |
| Amzn-SearchBot | Amazon | Index for Alexa and Amazon search answers | Pages drop out of those answers |
| DuckDuckBot | DuckDuckGo | Search index | Drops out of DuckDuckGo results |
| YouBot | You.com | Index for AI answers | Drops out of You.com answers |

## Fetchers that act for a person (a user asked about the page)

| Token | Operator | Note |
|---|---|---|
| ChatGPT-User | OpenAI | Fetches a page when a ChatGPT user's request needs it. OpenAI says robots.txt rules may not apply because a user started the request |
| Claude-User | Anthropic | Fetches a page when a Claude user asks. Anthropic says its bots honour robots.txt, so blocking it stops Claude opening the page for users |
| Perplexity-User | Perplexity | Fetches a page when a Perplexity user asks. Perplexity says it generally doesn't follow robots.txt because a user requested it |
| DuckAssistBot | DuckDuckGo | Fetches pages for DuckDuckGo's AI answers |
| Meta-ExternalFetcher | Meta | Fetches links for Meta AI users |
| Google-Agent | Google | Fetches pages for Google-hosted AI agents acting for a user (added March 2026). Google says its user-triggered fetchers generally ignore robots.txt |
| Amzn-User | Amazon | Fetches pages for Alexa users. May not follow robots.txt |
| Google-NotebookLM | Google | Fetches sources a NotebookLM user adds |

To keep these out, a firewall rule is more reliable than robots.txt. Most sites shouldn't: these are people asking about the site. None of these fetchers run JavaScript or read JSON-LD, so what they see is the raw HTML text.

## Training bots and tokens (block these to limit use in model training; answers today are unaffected)

| Token | Operator | Note |
|---|---|---|
| GPTBot | OpenAI | Collects pages for training OpenAI models. Not used for ChatGPT search |
| ClaudeBot | Anthropic | Collects pages for training Claude models |
| Google-Extended | Google | Not a crawler: a robots.txt token. Disallowing it stops Google-crawled content being used to train future Gemini models and to ground answers in Gemini apps. It doesn't affect Google Search, AI Overviews or AI Mode |
| Applebot-Extended | Apple | Not a crawler: a token that stops Applebot-crawled content training Apple's models |
| CCBot | Common Crawl | Open web dataset used by many model makers |
| Meta-ExternalAgent | Meta | Training and indexing for Meta AI |
| Amazonbot | Amazon | Training and Alexa answers |
| Bytespider | ByteDance | Training |
| cohere-ai | Cohere | Training |
| Google-CloudVertexBot | Google | Crawls for Vertex AI agents a site owner sets up |
| `__usage_ai-training` | Shared | A purpose token from an IETF draft (not yet a standard) for opting out of AI training. OpenAI, Google, Microsoft and Anthropic said in October 2026 they will honour it; support is rolling out (Google says early 2027). A group naming a specific bot, such as ClaudeBot, still applies to that bot |
| anthropic-ai, Claude-Web | Anthropic | Old tokens Anthropic no longer uses. Templates still list them; blocking them does nothing |

## Google's controls for AI Overviews and AI Mode

These follow normal Google Search rules:
- `noindex` removes the page from Search and its AI features.
- `nosnippet` (meta robots) stops the page's text being shown as a snippet or used in AI Overviews and AI Mode.
- `data-nosnippet` on an element keeps that part out.
- `max-snippet:[n]` limits how much text can be shown or used.

Using them reduces visibility in AI features and in normal results alike. Separately, the Search Console "Search generative AI" control (in Settings) can be set to exclude the property, which removes it from AI Overviews, AI Mode and AI features in Discover while leaving normal results alone. It doesn't cover the Gemini app or AI training. It can only be seen with the owner's login. Docs: https://developers.google.com/search/docs/appearance/ai-features and https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag

## Bing's controls for Copilot

- Bing announced (October 2026) new page-level AI preferences: one for training, one for grounding (keeps a page out of Copilot and Bing's AI answers), and a limited grounding option that allows Microsoft's own AI products but not its third-party grounding services. Bing honours them from 1 February 2027. Check Bing's Webmaster help for the exact tag before writing one.
- Until March 2027 Bing also reads the older `noarchive` (removes the page from Copilot answers) and `nocache` (limits Copilot to the URL, title and snippet).

These can be read from the page, so check the key pages for them.

## Reading robots.txt for AI bots

1. List every `User-agent` group and the tokens it names.
2. For each token above, find the group that names it; if none, use `User-agent: *`.
3. In that group, the longest matching `Allow` or `Disallow` for `/` and for each key page path wins.
4. Record allowed, blocked, or partly blocked (with the paths).

Common patterns and what they do:

| robots.txt | Effect |
|---|---|
| `User-agent: GPTBot` / `Disallow: /` | Blocks training only. ChatGPT search still works if OAI-SearchBot is allowed |
| `User-agent: *` / `Disallow: /` with a `Googlebot` group that allows | Blocks every AI bot not named, including search bots. Usually a mistake |
| A list of many AI tokens with `Disallow: /`, copied from a template | Check whether OAI-SearchBot, Claude-SearchBot or PerplexityBot are in the list; they often are by accident |
| `User-agent: Google-Extended` / `Disallow: /` | Limits Gemini training and grounding; no effect on Search or AI Overviews |

## Firewalls and bot protection

CDN bot settings can block or challenge AI bots regardless of robots.txt, sometimes by default. Cloudflare is the common case: its AI crawler settings ("Block", "Block on pages with ads", "Disallow" for training) have changed defaults during 2026, and a training block can also catch crawlers used for both search and training, such as Googlebot, Bingbot and Applebot. Signs: robots.txt allows a bot but logs show no visits, or visits returning 403 or 429. Ask the user to check the CDN's bot or AI crawler settings and allow the search bots they want, using the operator's published IP ranges or verified-bot lists where the CDN supports them.
