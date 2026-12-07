#!/usr/bin/env python3
"""Create brand.json for your brand.
  python3 tools/setup.py                 interactive (asks a few questions)
  python3 tools/setup.py --name "Acme" --primary "#e4002b" --accent "#00a36c" --ink "#14213d" --font "Poppins" --logo examples/logo.svg
Derives the darker/lighter shades from your main colours, writes brand.json, and builds the demo page so you can check it."""
import colorsys, json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = sys.argv[1:]
def arg(k, q, d):
    if '--' + k in A: return A[A.index('--' + k) + 1]
    if A: return d
    v = input(f'{q} [{d}]: ').strip(); return v or d
def shade(hex_, f):
    r, g, b = (int(hex_.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4))
    h, l, s = colorsys.rgb_to_hls(r, g, b); l = max(0, min(1, l * f if f < 1 else l + (1 - l) * (f - 1)))
    return '#%02x%02x%02x' % tuple(round(c * 255) for c in colorsys.hls_to_rgb(h, l, s))
B = json.load(open(os.path.join(ROOT, 'brand.json')))
B['name'] = arg('name', 'Brand name', B['name'])
p = arg('primary', 'Primary colour (main buttons)', B['colors']['primary'])
a = arg('accent', 'Accent colour (ticks, highlights)', B['colors']['accent'])
ink = arg('ink', 'Text / dark colour', B['colors']['ink'])
font = arg('font', 'Google font family', B['font']['family'])
logo = arg('logo', 'Logo file path inside the kit (optional)', B['logo'].get('file', ''))
B['colors'].update({'primary': p, 'primary-deep': shade(p, .7), 'primary-tint': shade(p, 1.9), 'accent': a, 'accent-press': shade(a, .85),
                    'accent-tint': shade(a, 1.92), 'ink': ink, 'ink-2': shade(ink, 1.15), 'grad-from': ink, 'grad-to': shade(p, .7)})
B['font'] = {'family': font, 'url': f"https://fonts.googleapis.com/css2?family={font.replace(' ', '+')}:wght@400;500;600;700;800;900&display=swap"}
B['logo'] = {'file': logo, 'alt': f"{B['name']} logo"}
json.dump(B, open(os.path.join(ROOT, 'brand.json'), 'w'), indent=2)
print('brand.json written for', B['name'])
subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'build.py'), '--page', 'pages/demo'], cwd=ROOT)
