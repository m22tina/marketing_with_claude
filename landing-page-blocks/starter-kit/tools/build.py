#!/usr/bin/env python3
"""Assemble LP landing page blocks into pages or single-block previews.

  python3 tools/build.py --page pages/demo      review build (notes on)  -> dist/<page>.html
  python3 tools/build.py --page pages/<page> --prod                notes removed, for the developer
  python3 tools/build.py --page pages/<page> --inline              one self-contained file to share
  python3 tools/build.py --block blocks/hero/hero-a        core + ONE block (proves independence)
  add --placeholders to show grey image placeholders instead of the example images

Run from landing-pages/. Image tokens {{img:<slot>}} are filled from each block's block.json:
example_repo if the file exists, otherwise a labelled grey placeholder."""
import base64, json, mimetypes, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = sys.argv[1:]
opt = lambda k: A[A.index(k) + 1] if k in A else None
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
CORE_CSS, CORE_JS = rd('core/lp-core.css'), rd('core/lp-core.js')
BRAND = json.load(open(os.path.join(ROOT, 'brand.json'))) if os.path.exists(os.path.join(ROOT, 'brand.json')) else {}

def brand_css():
    c = BRAND.get('colors', {}); f = BRAND.get('font', {})
    v = [f'--{k}:{val}' for k, val in c.items()]
    if f.get('family'): v.append(f"--font:'{f['family']}',Arial,sans-serif")
    for k, val in BRAND.get('shape', {}).items(): v.append(f'--{k}:{val}')
    return ':root{' + ';'.join(v) + '}' if v else ''

def font_link():
    url = BRAND.get('font', {}).get('url') or 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap'
    return ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            f'<link href="{url}" rel="stylesheet">')

def placeholder(slot, ratio):
    w, h = (1200, 675) if '16:9' in ratio else (800, 600) if '4:3' in ratio else (300, 96)
    svg = f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}'><rect width='100%' height='100%' fill='#d5d9e2'/><text x='50%' y='50%' font-family='Arial' font-size='{max(14, w // 30)}' fill='#545c70' text-anchor='middle' dominant-baseline='middle'>{slot} · {ratio}</text></svg>"
    return 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()

def load_block(path, use_ph, inline):
    meta = json.load(open(os.path.join(ROOT, path, 'block.json')))
    html = rd(os.path.join(path, 'block.html'))
    for img in meta.get('images', []):
        if img['slot'] == 'brand-logo' and BRAND.get('logo', {}).get('file'): img = {**img, 'example_repo': BRAND['logo']['file']}
        ex = img.get('example_repo') or ''
        exf = os.path.join(ROOT, ex) if ex else ''
        if not use_ph and ex and os.path.exists(exf):
            val = ('data:%s;base64,%s' % ('image/svg+xml' if ex.endswith('.svg') else mimetypes.guess_type(exf)[0] or 'image/webp',
                   base64.b64encode(open(exf, 'rb').read()).decode())) if inline else '../' + ex
        elif not use_ph and (img.get('example_source') or '').startswith('http'):
            val = img['example_source']
        else:
            val = placeholder(img['slot'], img.get('ratio', '4:3'))
        html = html.replace('{{img:%s}}' % img['slot'], val)
    left = re.findall(r'\{\{img:([\w-]+)\}\}', html)
    if left: sys.exit(f'{path}: image slots missing from block.json: {left}')
    html = re.sub(r'^\s*<!--.*?-->\s*', '', html, count=1, flags=re.S)
    css = ''.join(re.findall(r'<style>(.*?)</style>', html, re.S)); html = re.sub(r'<style>.*?</style>', '', html, flags=re.S)
    js = ''.join(re.findall(r'<script>(.*?)</script>', html, re.S)); html = re.sub(r'<script>.*?</script>', '', html, flags=re.S)
    return meta, css.strip(), html.strip(), js.strip()

def build(paths, slots, prod, use_ph, inline, title, desc, config):
    css, body, js = [], [], []
    for p in paths:
        _, c, h, j = load_block(p, use_ph, inline)
        def fill(m):
            s = slots.get(m.group(1))
            if not s: return ''
            _, c2, h2, j2 = load_block(s, use_ph, inline); css.append(c2); js.append(j2); return h2
        h = re.sub(r'<!--SLOT:([\w-]+)-->', fill, h)
        css.append(c); body.append(f'\n<!-- {p} -->\n{h}'); js.append(j)
    b = '\n'.join(body)
    toggle = ''
    if prod:
        b = re.sub(r'<div class="note">.*?</div>', '', b, flags=re.S); b = re.sub(r'<div class="wrap">\s*</div>', '', b)
    else:
        toggle = ('<button class="lp-notes-toggle" type="button" onclick="document.body.classList.toggle(\'show-notes\');'
                  'this.textContent=document.body.classList.contains(\'show-notes\')?\'Hide review notes\':\'Show review notes\'">Hide review notes</button>')
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
{font_link()}
<style>
{CORE_CSS}
{brand_css()}
{chr(10).join(x for x in css if x)}
</style>
<script>window.LP=window.LP||{{}};LP.config={json.dumps({**BRAND.get('contact', {}), 'brandName': BRAND.get('name', ''), **config})};
{CORE_JS}</script></head>
<body class="{'' if prod else 'show-notes'}">{toggle}
{b}
<script>
{chr(10).join(x for x in js if x)}
</script></body></html>
"""

os.makedirs(os.path.join(ROOT, 'dist'), exist_ok=True)
prod, ph, inline = '--prod' in A, '--placeholders' in A, '--inline' in A
if opt('--page'):
    pdir = opt('--page').rstrip('/'); M = json.load(open(os.path.join(ROOT, pdir, 'page.json')))
    doc = build(M['blocks'], M.get('slots', {}), prod, ph, inline, M['title'], M['description'], M.get('config', {}))
    name = os.path.basename(pdir) + ('-prod' if prod else '') + ('-inline' if inline else '') + '.html'
elif opt('--block'):
    b = opt('--block').rstrip('/'); meta = json.load(open(os.path.join(ROOT, b, 'block.json')))
    doc = build([b], {}, False, ph, inline, 'Preview · ' + meta['name'], meta.get('purpose', ''), {})
    name = 'preview-' + meta['block_id'] + ('-inline' if inline else '') + '.html'
else:
    sys.exit(__doc__)
open(os.path.join(ROOT, 'dist', name), 'w').write(doc)
print('dist/' + name, round(len(doc) / 1024), 'KB')
