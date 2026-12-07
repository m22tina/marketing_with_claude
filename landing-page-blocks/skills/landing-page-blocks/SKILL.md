---
name: landing-page-blocks
description: Keeps a team's library of approved landing page sections and builds new pages from it. Searches the library first, reuses or adapts approved sections, builds new ones only when nothing fits, checks them against the brand, and saves approved sections back to the shared library (Git or Notion). Use when the user asks for "a hero for my Meta campaign", "a landing page for…", "a new section", "reuse our approved hero", "save this section to the library", or to "assemble a page from our sections".
---

# Landing page blocks

The library is the team's memory of approved work. Every signed-off section is saved with the reasons behind its
design, so new pages start from what is already approved instead of being redesigned from scratch.

Principles:
- **Library first.** Reuse or adapt an approved section before building a new one.
- **Only approved sections are saved.** Anything not approved stays in the session and is thrown away.
- **The user decides** how every new or edited section is saved. Claude never adds to the library on its own.

Read `references/block-contract.md` before writing section code and `references/library.md` before saving.

## Step 0 · Setup and sync

1. The project folder must contain `brand.json`, `brand.md` and `settings.json`. If not, run the **brand-setup** skill.
2. Sync the latest library before doing anything else (`references/storage.md`):
   - `settings.library_storage = "git"` → `git pull` in the project folder.
   - `"notion"` → read the library database fresh and download each section's files into `blocks/`.
3. Run `python3 tools/index.py` and read `LIBRARY.md`.

## Step 1 · Brief

Ask only what the request leaves open, in one question card (AskUserQuestion), up to 4 questions: section or page
goal, traffic source (search ads, social ads, brand, email; drives layout and CTAs, `references/cta-guide.md`),
audience and offer, CTA wording if it differs from brand.json `ctas`.

## Step 2 · Search the library

Match the request against `LIBRARY.md` by section type and campaign fit, then read the candidates' block.json
`approval.decisions`. Tell the user what you found and recommend one of:
- **Reuse as is**: the section fits.
- **Adapt**: same layout, new copy, images or CTA. Work on a copy in `work/`.
- **Build new**: nothing fits. Say why in one line, then go to Step 3.

Apply the reasons in existing decisions to anything new (e.g. if heroes for search keep the form above the fold
"because search visitors are ready to act", keep that unless the user says otherwise).

## Step 3 · Build (new sections only)

1. Layout research (`references/layout-research.md`) on ~~design inspiration via ~~browser: 3–5 references,
   links only.
2. `python3 tools/new_block.py <type-slug> <block-id> "<Section type>" "<Variant>"`: scaffolds in `work/`.
   Ids: `<type>-<letter>` (`hero-b`); variants get a number (`hero-a2`, `hero-a3`).
3. Write block.html to the contract: scoped CSS, core-only dependencies, brand variables only, the lead contract
   (`data-lp-lead`), `data-lp-cta` names, `{{img:<slot>}}` for every image, a review note.
4. Copy in the voice from brand.md. Never invent reviews, ratings, logos or statistics; use `<span class="ph">[…]</span>`.
5. Fill block.json: purpose, campaign_fit, ctas, images (`references/images.md`), layout_reference.

## Step 4 · Check

1. `python3 tools/build.py --block work/<type>/<id>` (or the library path), then
   `python3 tools/shot.py dist/preview-<id>.html`. Look at desktop and mobile; fix overlaps, cut-off text, contrast.
   No JS errors allowed. Save the PNGs into the section folder as `preview-desktop.png` / `preview-mobile.png`.
2. **Brand check** against brand.md and brand.json (`references/brand-check.md`). List any breaks and fix them
   before asking for approval.
3. Accessibility basics (`references/block-contract.md`).

## Step 5 · Approve and record the decisions

Send the previews (SendUserFile) with: layout and why, references, CTAs, image slots, brand-check result.
Ask in a question card: approve / change / discard. Discarded work is not saved anywhere.

On approval, fill block.json `approval`: who approved (anyone on the team may approve), date, and the key design
decisions, each with its reason ("Form above the fold: search visitors are ready to act").

## Step 6 · Save (the user's choice, always asked)

Ask in a question card (`references/library.md`):
- **New section:** Save to the library · One-off for this page only
- **Edited library section:** New version · Variant · Rewrite the current one · One-off for this page only

Then run `tools/save.py` with the matching option. It refuses incomplete approval records, stops when a section
family would go past `settings.max_variants_before_asking` (ask the user, then re-run with `--confirmed`), and for a
rewrite lists the pages that use the section (confirm with the user, then `--confirmed`).

Publish the change to the shared library (`references/storage.md`): Git direct commit or pull request per
`settings.git.save_mode`, or Notion row create/update with the files attached. If Git or Notion shows that someone
changed the same section since you synced, save yours as a variant automatically and tell the user:
"Hero A now has two variants (hero-a, hero-a2). Keep both or retire one?"

## Mode · Assemble a page

1. Order the sections (`references/page-recipes.md`), preferring library sections; build or adapt the rest with
   Steps 3–6 (each new section gets the save question when it is done).
2. Write `pages/<page>/page.json`; one-offs are referenced as `pages/<page>/one-offs/<id>`.
3. A page is saved only when every section on it is approved (library or approved one-off).
4. Build: `--page pages/<page>` (review) · `--inline` (one shareable file) · `--prod` (developer, notes stripped).

## Other requests

- "Save the pricing section from the spring offer page to the library": `tools/save.py
  pages/spring-offer/one-offs/<id> --library` (after the approval record is complete).
- "Move our library from Notion to Git": follow the migration in `references/storage.md`.
- Handover to a developer: the `--prod` build, sections used, all image slots, the lead contract (`data-lp-lead`,
  `lp:lead`), dataLayer events (`lp_cta_click`, `generate_lead`), and any open `.ph` placeholders.
