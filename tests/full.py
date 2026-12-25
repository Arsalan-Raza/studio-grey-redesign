# Full-length pictures of pages: python tests/full.py width page[?query][#hash] ... -> shots/f-<width>-<page>.png
import sys, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).parent.parent; W=int(sys.argv[1]); H=900 if W>700 else 844; (R/'shots').mkdir(exist_ok=True)
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for a in sys.argv[2:]:
        n=a.split('.')[0]; f=a.split('?')[0].split('#')[0]; p=b.new_page(viewport={'width':W,'height':H})
        p.on('pageerror',lambda e:print(n,W,'ERR',str(e)[:300])); p.on('console',lambda m:m.type=='error' and 'google' not in m.text and print(n,W,'console',m.text[:200]))
        p.goto((R/'site'/f).as_uri()+a[len(f):]); p.wait_for_timeout(900); T=p.evaluate('document.documentElement.scrollHeight'); y=0
        while y<T: p.evaluate(f'scrollTo(0,{y})'); p.wait_for_timeout(110); y+=int(H*.6)
        p.wait_for_timeout(700); p.evaluate('scrollTo(0,0)'); p.wait_for_timeout(400); o=R/f'shots/f-{W}-{n}{"-slab" if a.endswith("#slab") else ""}.png'; p.screenshot(path=str(o),full_page=True)
        im=Image.open(o).convert('RGB'); w=560 if W>700 else 260; im=im.resize((w,im.height*w//im.width)); im.save(o); print(n,W,T,'overflow',p.evaluate('document.documentElement.scrollWidth-innerWidth')); p.close()
