---
name: brand-setup
description: Sets up a team's landing page section library: project folder, brand (colours, font, logo, guidelines) and where the shared library lives (Git or Notion). Use when the user says "set up landing page blocks", "set up our section library", "change our brand for the landing pages", or uses the starter kit for the first time.
---

# Library and brand setup

Goal: a project folder with the team's brand applied and a shared library everyone's Claude reads from.
Ask questions in question cards (AskUserQuestion), up to 4 at a time.

1. **Project folder.** Ask where the team's project lives (connected folder, or a clone of their repository).
   If none, copy `${CLAUDE_PLUGIN_ROOT}/starter-kit` into a folder they choose (suggest `landing-pages`).
2. **Library storage** (writes `settings.json`):
   - **Git** (GitHub/GitLab/Bitbucket): repository URL, branch, and how saves work: **direct** (save straight to the
     library after approval) or **pull request** (an approval step in the repository). Each team chooses.
   - **Notion only** (no Git): create or link the library database with the fields in the landing-page-blocks
     skill's `references/storage.md`, and store its URL. Explain that they can move to Git later without rebuilding.
   - Approvals: anyone on the team can approve. Variant limit before asking: 2 (adjustable).
3. **Tools.** In the project folder: Python 3.9+, `pip install playwright pillow`,
   `python3 -m playwright install chromium` (skip in cloud sessions where they exist).
4. **Brand values** (brand.json): name, primary colour (main buttons), accent colour, dark text colour, Google font,
   logo file, default primary/secondary CTA, contact details (WhatsApp link, phone, main lead page URL). Offer to read
   colours and font from their website or brand guidelines.
   Run `python3 tools/setup.py --name … --primary … --accent … --ink … --font … --logo …`, then edit `contact` and
   `ctas` in brand.json. Copy the logo into `examples/`.
5. **Brand guidelines** (brand.md): fill the template with their voice and tone, words to use/avoid, visual rules,
   CTA rules, proof and claims rules, do/don't examples. If they have brand guidelines, summarise them into it and
   show the result for approval. Claude checks every section against this file before approval.
6. **Contrast:** button text on the primary colour must reach 4.5:1; suggest a darker shade if not.
7. **Starter library:** the starter kit ships 11 approved starter sections. Ask whether to keep them as the first library
   entries or start empty (move `blocks/` contents out). Run `python3 tools/index.py`.
8. **Preview:** `python3 tools/build.py --page pages/demo` and `python3 tools/shot.py dist/demo.html`; send the
   screenshots for approval.
9. **First save:** commit/push the project (Git) or create the library rows (Notion) so the whole team can sync.

Finish by telling them what they can ask next: "build a hero for our Meta campaign", "assemble a page for the spring
offer from our sections", "save this section to the library".
