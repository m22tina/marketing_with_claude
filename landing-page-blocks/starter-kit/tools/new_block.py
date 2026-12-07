#!/usr/bin/env python3
"""Scaffold a new section in the working area (work/), outside the library.
  python3 tools/new_block.py <section-type-slug> <block-id> "<Section type>" "<Variant>"
  e.g. python3 tools/new_block.py hero hero-b-meta "Hero" "B · Meta: full-bleed photo, 1-step form"
Creates work/<section-type-slug>/<block-id>/. Nothing reaches the library until tools/save.py moves it there
after approval. Block ids: <type>-<letter> (hero-a); variants add a number (hero-a2, hero-a3)."""
import json, os, sys
if len(sys.argv) < 5: sys.exit(__doc__)
slug, bid, stype, variant = sys.argv[1:5]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = os.path.join(ROOT, 'work', slug, bid)
if os.path.exists(d): sys.exit(f'{d} already exists')
os.makedirs(d)
root = f'.lp-s--{bid}'
open(os.path.join(d, 'block.html'), 'w').write(f"""<!--
  ================================================================
  LP LANDING PAGE MODULE · {bid} · v1.0
  Block library  : Section type = {stype} · Variant = {variant}
  Purpose        : <one line: what this section does for the visitor>
  Depends on     : core v2 only
  Emits          : via core: lp:lead from data-lp-lead buttons
  Listens for    : nothing
  Rules          : styles scoped to {root}; script only touches its own root; no globals.
  ================================================================
-->
<style>
{root}{{background:var(--bg)}}
{root} .grid{{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center}}
{root} .photo img{{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:var(--r-lg)}}
@media (max-width:860px){{{root} .grid{{grid-template-columns:1fr}}}}
</style>
<section class="lp-s lp-s--{bid}" data-lp-section="{bid}" data-lp-id="{bid}" data-lp-version="1.0" aria-labelledby="{bid}-h">
  <div class="wrap grid">
    <div>
      <p class="eyebrow">Eyebrow</p>
      <h2 id="{bid}-h">Headline that matches the ad</h2>
      <p class="lead">One supporting sentence.</p>
      <a class="lp-btn lp-btn--primary" href="#lead" data-lp-lead data-lp-cta="{bid}_primary">Primary CTA</a>
      <a class="lp-btn lp-btn--secondary" href="#lead" data-lp-lead data-mode="quote" data-lp-cta="{bid}_secondary">Secondary CTA</a>
      <div class="note"><b>{bid}.</b> Review note: why this layout, Mobbin references, open questions.</div>
    </div>
    <div class="photo"><img src="{{{{img:{bid}-main}}}}" width="1200" height="675" loading="lazy" decoding="async" alt="Describe the photo"></div>
  </div>
</section>
""")
json.dump(dict(block_id=bid, name=f'{stype} {variant}', section_type=stype, variant=variant, version='1.0', status='Approved',
    campaign_fit=[], purpose='', depends_on='core v2 only', slots=[], ctas=[],
    images=[dict(slot=f'{bid}-main', ratio='16:9', min_size='1200×675', format='WebP, < 150 KB', subject='', alt='Describe the photo',
                 example_repo=None, example_source='')],
    layout_reference=[], catalogue_page=None, variant_of=None,
    approval=dict(approved_by='', approved_on='', decisions=[dict(decision='', why='')]), history=[dict(version='1.0', date='', change='First approved version')]), open(os.path.join(d, 'block.json'), 'w'), indent=2, ensure_ascii=False)
print('created', d)
