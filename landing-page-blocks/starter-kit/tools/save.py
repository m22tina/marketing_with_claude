#!/usr/bin/env python3
"""Save an approved section. Run only after the user has chosen how to save it.

  python3 tools/save.py work/hero/hero-b --library               new section into the library
  python3 tools/save.py work/hero/hero-a2 --variant-of hero-a     new variant (id gets the next number: hero-a2, hero-a3…)
  python3 tools/save.py work/hero/hero-a --new-version hero-a "Shorter headline"   replaces hero-a, version +0.1 (+1.0 with --major)
  python3 tools/save.py work/hero/hero-a --rewrite hero-a "Typo fix"              overwrites hero-a, same version
  python3 tools/save.py work/hero/hero-x --one-off spring-offer   keep only on that page (pages/<page>/one-offs/<id>)
  python3 tools/save.py pages/spring-offer/one-offs/hero-x --library               promote a one-off later

Checks before saving: approval record filled in (approved_by, approved_on, at least one decision + why),
variant limit from settings.json (warns; Claude must ask the user before going past it), and for --rewrite
prints the pages that use the section so Claude can confirm with the user first. Rebuilds LIBRARY.md."""
import datetime, glob, json, os, re, shutil, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = sys.argv[1:]
if not A: sys.exit(__doc__)
src = os.path.join(ROOT, A[0].rstrip('/')); meta_p = os.path.join(src, 'block.json')
if not os.path.exists(meta_p): sys.exit(f'No block.json in {A[0]}')
meta = json.load(open(meta_p)); today = datetime.date.today().isoformat()
S = json.load(open(os.path.join(ROOT, 'settings.json'))) if os.path.exists(os.path.join(ROOT, 'settings.json')) else {}
opt = lambda k: A[A.index(k) + 1] if k in A else None
ap = meta.get('approval', {})
if '--one-off' not in A and not (ap.get('approved_by') and ap.get('approved_on') and any(d.get('decision') and d.get('why') for d in ap.get('decisions', []))):
    sys.exit('Approval record incomplete: fill approval.approved_by, approved_on and at least one decision + why in block.json.')
type_slug = os.path.basename(os.path.dirname(src))
def lib_dir(bid): return os.path.join(ROOT, 'blocks', type_slug, bid)
def place(dest, new_id=None):
    if new_id and new_id != meta['block_id']:
        html = open(os.path.join(src, 'block.html')).read().replace(meta['block_id'], new_id)
        meta['block_id'] = new_id
    else:
        html = open(os.path.join(src, 'block.html')).read()
    os.makedirs(dest, exist_ok=True)
    for f in os.listdir(src):
        if f.endswith('.png'): shutil.copy(os.path.join(src, f), dest)
    open(os.path.join(dest, 'block.html'), 'w').write(html)
    json.dump(meta, open(os.path.join(dest, 'block.json'), 'w'), indent=2, ensure_ascii=False)
    if src.startswith(os.path.join(ROOT, 'work')) or '/one-offs/' in src: shutil.rmtree(src)
    print('saved to', os.path.relpath(dest, ROOT))
family = lambda bid: re.sub(r'\d+$', '', bid)
if '--library' in A:
    if os.path.exists(lib_dir(meta['block_id'])): sys.exit(f"{meta['block_id']} already exists in the library: use --new-version, --rewrite or --variant-of.")
    meta['history'] = [dict(version=meta.get('version', '1.0'), date=today, change='First approved version')]
    place(lib_dir(meta['block_id']))
elif opt('--variant-of'):
    base = opt('--variant-of'); fam = family(base)
    existing = [os.path.basename(p) for p in glob.glob(os.path.join(ROOT, 'blocks', type_slug, fam + '*')) if re.fullmatch(re.escape(fam) + r'\d*', os.path.basename(p))]
    limit = S.get('max_variants_before_asking', 2)
    if len(existing) >= limit and '--confirmed' not in A:
        sys.exit(f'{fam} already has {len(existing)} variants ({", ".join(sorted(existing))}). Ask the user: add another, replace one, '
                 f'or save as a new version? Re-run with --confirmed if they want another variant.')
    n = 2
    while os.path.exists(lib_dir(f'{fam}{n}')): n += 1
    meta['variant_of'] = base; meta['version'] = '1.0'; meta['history'] = [dict(version='1.0', date=today, change=f'Variant of {base}')]
    place(lib_dir(f'{fam}{n}'), f'{fam}{n}')
elif opt('--new-version') or opt('--rewrite'):
    target = opt('--new-version') or opt('--rewrite'); dest = lib_dir(target)
    if not os.path.exists(dest): sys.exit(f'{target} is not in the library.')
    cur = json.load(open(os.path.join(dest, 'block.json')))
    change = A[A.index(opt('--new-version') or opt('--rewrite')) + 1] if len(A) > A.index(target) + 1 and not A[A.index(target) + 1].startswith('--') else ''
    if opt('--rewrite'):
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'index.py'), '--used-by', target])
        if '--confirmed' not in A: sys.exit('Rewrite changes every page above the next time it is built. Confirm with the user, then re-run with --confirmed.')
        meta['version'] = cur.get('version', '1.0')
    else:
        major, minor = (cur.get('version', '1.0').split('.') + ['0'])[:2]
        meta['version'] = f'{int(major) + 1}.0' if '--major' in A else f'{major}.{int(minor) + 1}'
    meta['history'] = cur.get('history', []) + [dict(version=meta['version'], date=today, change=change or ('Rewrite' if opt('--rewrite') else 'New version'))]
    shutil.rmtree(dest); place(dest, target)
elif opt('--one-off'):
    page = opt('--one-off'); place(os.path.join(ROOT, 'pages', page, 'one-offs', meta['block_id']))
else:
    sys.exit(__doc__)
subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'index.py')])
