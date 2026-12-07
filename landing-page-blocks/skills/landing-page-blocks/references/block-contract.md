# Block contract

## Files
```
blocks/<type>/<block-id>/      (library) · work/… (in progress) · pages/<page>/one-offs/… (one-offs)
  block.html          header comment + <style> + markup + optional <script>
  block.json          metadata (schema below)
  preview-desktop.png / preview-mobile.png
```

## block.html
1. **Header comment** first: block id + version, Section type + Variant, Purpose, Depends on, Emits, Listens for, Rules
   (`tools/new_block.py` writes it).
2. **Root**: `<section class="lp-s lp-s--<block-id>" data-lp-section="<block-id>" data-lp-id="<block-id>"
   data-lp-version="<x.y>" aria-labelledby="<block-id>-h">`. Components (forms) use
   `<div data-lp-component="<block-id>">` and are mounted in a page slot.
3. **CSS**: every selector starts with the root (`.lp-s--<block-id> .grid{…}`); no bare element selectors, no `:root`,
   no `body`. `tools/scope.py` prefixes CSS written with `&` for the root. Breakpoints 1024 / 860 / 520.
4. **Shared classes** (core only): `.wrap .eyebrow .lead .center .stars .ph .note .sr-only` and buttons
   `.lp-btn` + `--primary --secondary --ink --accent --ghost --wa --sm --block`, `.lp-arrow`.
5. **Brand**: CSS variables only: `--primary --primary-deep --primary-tint --accent --accent-press --accent-tint --ink
   --ink-2 --muted --line --bg --bg-soft --star --grad-from --grad-to --font --r-sm --r --r-lg --shadow --wrap`.
6. **JS**: one IIFE over `document.querySelectorAll('[data-lp-section="<block-id>"]')`; query inside the root only;
   no globals; custom events via `LP.track(event, data)`.
7. **CTAs**: conversion buttons `<a href="#lead" data-lp-lead [data-option="…"] [data-mode="…"] data-lp-cta="<name>">`.
   WhatsApp `data-lp-wa`, phone `data-lp-tel` (filled from brand.json `contact`, hidden when empty).
   Every link/button that matters has `data-lp-cta="<block>_<action>"` → tracked as `lp_cta_click`.
8. **Images**: `src="{{img:<slot>}}"` with width/height, `loading="lazy"` (hero image: `fetchpriority="high"`
   instead), `decoding="async"`, real alt text.
9. **Slots**: `<div data-lp-slot="<name>"><!--SLOT:<name>--></div>`, filled by page.json; the block must still work
   with the slot empty (show fallback CTAs).
10. **Notes**: `<div class="note"><b><block-id>.</b> …</div>` for review notes (removed by `--prod`);
    `<span class="ph">[…]</span>` for text that still needs a real value.
11. Below-the-fold blocks add `lp-s--lazy` to the root.

## block.json
```json
{
  "block_id": "hero-b",
  "name": "Hero B · Social: full-bleed photo",
  "section_type": "Hero",
  "variant": "B · Social: full-bleed photo",
  "version": "1.0",
  "status": "Approved | Live | Retired",
  "campaign_fit": ["Social ads"],
  "purpose": "one line",
  "depends_on": "core only",
  "slots": [],
  "ctas": [{"id": "hero_primary", "label": "See prices"}],
  "images": [{"slot": "hero-b-main", "ratio": "16:9", "min_size": "1600×900", "format": "WebP, < 200 KB",
              "subject": "…", "alt": "…", "example_repo": "examples/….webp", "example_source": "…"}],
  "layout_reference": [{"source": "…", "site": "…", "url": "…", "borrowed": "…", "avoid": "…"}],
  "catalogue_page": null,
  "variant_of": null,
  "approval": {"approved_by": "…", "approved_on": "YYYY-MM-DD",
               "decisions": [{"decision": "…", "why": "…"}]},
  "history": [{"version": "1.0", "date": "YYYY-MM-DD", "change": "First approved version"}]
}
```

## Accessibility basics
- One `<h1>` per page (hero only); each section heading id matches `aria-labelledby`.
- Alt text on every image; decorative SVG `aria-hidden="true"`.
- Every field has a `<label for>`; errors shown in text.
- Visible focus; tap targets ≥ 40 px.
- Contrast ≥ 4.5:1 (use an overlay for text on photos).
- Motion pauses on hover/focus and stops for `prefers-reduced-motion`.
