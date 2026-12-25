# Quick look at chosen pages: python shoot.py name url width height [scroll,scroll...] -> shots/name-N.png
import sys, pathlib
from playwright.sync_api import sync_playwright
site = pathlib.Path(__file__).parent.parent / 'site'; out = pathlib.Path(__file__).parent.parent / 'shots'; out.mkdir(exist_ok=True)
n, u, w, h, ys = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), (sys.argv[5] if len(sys.argv) > 5 else '0').split(',')
f, _, q = u.partition('?')
with sync_playwright() as pw:
    b = pw.chromium.launch(); p = b.new_page(viewport={'width': w, 'height': h})
    p.on('console', lambda m: m.type == 'error' and print(n, m.type, m.text[:300])); p.on('pageerror', lambda e: print(n, 'ERR', e))
    p.goto((site / f).as_uri() + ('?' + q if q else '')); p.wait_for_timeout(1700)
    for i, y in enumerate(ys):
        if not y.isdigit(): p.evaluate(f"scrollTo(0,document.querySelector('{y}').getBoundingClientRect().top+scrollY-70)")
        else: p.evaluate(f'scrollTo(0,{y})')
        p.wait_for_timeout(1500 if i else 200); p.screenshot(path=str(out / f'{n}-{i}.png'))
    b.close()
