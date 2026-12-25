import pathlib
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).parent.parent
with sync_playwright() as pw:
    b=pw.chromium.launch(); p=b.new_page(viewport={'width':1440,'height':900}); p.on('pageerror',lambda e:print('ERR',e)); p.goto((R/'site/index.html').as_uri()); p.wait_for_timeout(1500)
    for i,(a,z,t) in enumerate([(0,1,.2),(0,1,.45),(1,2,.65),(2,3,.5)]): p.evaluate(f"busy=true;document.querySelector('.hb').style.opacity=0;hp.draw({a},{z},{t})"); p.screenshot(path=str(R/f'shots/z-{i}.png'))
    p.evaluate("scrollTo(0,document.querySelector('.mk').offsetTop+300)"); p.wait_for_timeout(900)
    for i,(a,t) in enumerate([(1,.2),(1,.5),(3,.35),(3,.7)]): p.evaluate(f"mp.draw({a},{a+1},{t})"); p.screenshot(path=str(R/f'shots/z-{i+4}.png'))
    print('ms per hero frame',p.evaluate("(()=>{const t=performance.now();for(let i=0;i<60;i++)hp.draw(0,1,i/60);hp.x.getImageData(0,0,1,1);return ((performance.now()-t)/60).toFixed(1)})()") if 0 else '')
