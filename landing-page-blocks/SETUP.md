# Setup

## 1. Install
- **As a Claude plugin:** install the `.plugin` file you received (Cowork: open it and press Install; Claude Code:
  `claude plugin install <path-or-marketplace>`).
- **As a GitHub template:** click **Use this template** on the repository page to create your own copy, then
  install the plugin from that copy.

## 2. Install the preview tools (once)
```
pip install playwright pillow
python3 -m playwright install chromium
```

## 3. Set up your library and brand
Tell Claude: **"Set up our landing page section library."**
Claude creates your project folder from `starter-kit/`, asks where the shared library lives (Git or Notion), asks for your
colours, font, logo and CTAs (brand.json) and your guidelines (brand.md), and shows you the demo page in your brand.

Prefer doing it by hand? Copy `starter-kit/` to your project, then run `python3 tools/setup.py` inside it.

## 4. Connect your tools (optional)
See CONNECTORS.md: browser + design inspiration (layout research), code repository (master copy),
block catalogue (Notion/Airtable/Sheets), image library.

## 5. Build
- "Build a hero for a Meta campaign selling our spring offer."
- "Add a pricing section with three plans."
- "Assemble a landing page for our webinar from our sections."
- "Save the pricing section from the webinar page to the library."

## Commands (inside your project folder)
```
python3 tools/build.py --block blocks/hero/hero-a          preview one block
python3 tools/build.py --page pages/demo [--inline|--prod]  build a page
python3 tools/shot.py dist/demo.html                        desktop + mobile screenshots
python3 tools/new_block.py hero hero-b "Hero" "B · Social"  start a new section (in work/)
python3 tools/save.py work/hero/hero-b --library            save an approved section (see tools/save.py for all options)
python3 tools/index.py                                      rebuild LIBRARY.md (the library index)
python3 tools/setup.py                                      (re)create brand.json
```
