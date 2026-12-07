# Landing Page Blocks

**Your team's approved landing page sections, reusable by Claude. Stop redesigning, start assembling.**

Built for marketing teams without a designer. No Figma and no design handoff: the approved sections are both the
design and the code, and the library keeps the reasons behind every design decision, so your landing pages stay
consistent and on-brand even when nobody on the team is a designer.

Every landing page section your team signs off (hero, form, reviews, FAQ…) is saved to a shared library with the
reasons behind its design. When anyone asks Claude for a new page, it starts from what's already approved: it
reuses or adapts approved sections, and only builds new ones when nothing fits. Each page gets faster, more
consistent and needs fewer feedback rounds, and Claude learns the team's decisions instead of guessing.

## How it works
1. **Library first:** Claude searches your approved sections before building anything.
2. **Build only what's missing:** layout research, on-brand code, desktop and mobile checks, brand check.
3. **Approve and record why:** who approved it, when, and the key design decisions with their reasons.
4. **You decide how it's saved:** to the library, as a new version, a variant, a rewrite, or a one-off for one page.
5. **Shared by the team:** one library in Git (GitHub/GitLab) or Notion; everyone's Claude syncs before working.

## What's inside

| Part | What it does |
| --- | --- |
| **brand-setup** skill | Sets up your project, brand (brand.json + brand.md guidelines) and where the shared library lives (Git or Notion) |
| **landing-page-blocks** skill | Library first → build what's missing → brand check → approve with decisions → save as you choose |
| `starter-kit/` | The engine: core CSS/JS, 11 approved starter sections, a demo page, and tools (build, screenshots, new section, save, library index, setup) |

Starter sections (your library's first entries): header, hero (search intent, with form slot), lead form, trust bar, how it works, features,
reviews, FAQ (with FAQ schema), final CTA, footer, mobile sticky bar.

## Why blocks
- **Independent:** each block has its own scoped CSS and JS; change one without breaking another.
- **On-brand by design:** blocks only use brand variables, so one `brand.json` restyles everything.
- **Built to convert:** one primary CTA per view, a lead contract that pre-fills the form from any button or URL,
  tracking events for Google Tag Manager, accessible and fast (lazy images, no frameworks).
- **Easy handover:** a production build with review notes stripped, plus a full image spec per block.

## Who it's for
- Marketing teams and solo marketers with **no in-house designer** who build landing pages for ads, campaigns and offers.
- Teams that keep re-briefing the same sections and want one place where approved work and the reasons behind it live.
- Have Figma? Optional: approved sections can also be pushed into Figma as components.

## Requirements
- Claude (Cowork or Claude Code) with this plugin installed
- Python 3.9+ with `playwright` and `pillow` for previews and screenshots
- Optional: a browser connection for layout research, a design-inspiration account (e.g. Mobbin),
  a code repository (GitHub/GitLab) and a catalogue (Notion/Airtable/Sheets). See CONNECTORS.md.

Setup steps: **SETUP.md**. Licence: **LICENSE**.
