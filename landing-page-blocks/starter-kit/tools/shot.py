#!/usr/bin/env python3
"""Screenshot a built page or block preview at desktop (1440) and mobile (390) width.
  python3 tools/shot.py dist/preview-hero-a.html  -> dist/<name>-desktop.png, -mobile.png
Lazy sections are forced visible and the page is scrolled so lazy images load."""
import sys, os
from playwright.sync_api import sync_playwright
src = os.path.abspath(sys.argv[1]); base = os.path.splitext(src)[0]
with sync_playwright() as p:
    b = p.chromium.launch()
    for tag, vp, mob in [('desktop', (1440, 900), False), ('mobile', (390, 844), True)]:
        pg = b.new_page(viewport={'width': vp[0], 'height': vp[1]}, is_mobile=mob, device_scale_factor=1)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + src); pg.add_style_tag(content='.lp-s--lazy{content-visibility:visible!important}')
        h = pg.evaluate('document.body.scrollHeight')
        for y in range(0, h, 600): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(40)
        pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(400)
        pg.screenshot(path=f'{base}-{tag}.png', full_page=True)
        from PIL import Image  # shrink for the repo: desktop to 720 px wide, 256 colours
        im = Image.open(f'{base}-{tag}.png').convert('RGB')
        if im.width > 720: im = im.resize((720, int(im.height * 720 / im.width)))
        im.quantize(256).save(f'{base}-{tag}.png', optimize=True)
        print(f'{base}-{tag}.png', 'JS errors:', errs or 'none')
    b.close()
