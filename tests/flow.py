# Interaction test for every page. python tests/flow.py [a|b]  (no argument runs both halves)
import pathlib, sys
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).parent.parent; u=lambda f,q='':(R/'site'/f).as_uri()+q; part=sys.argv[1] if len(sys.argv)>1 else 'ab'
def ok(n,c,x=''): print('PASS' if c else 'FAIL',n,x)
LIVE={'index':'hero intro process categories best_sellers warmth making banners reviews','shop':'banner products seo','collections':'banner tables lighting','product':'main trust details related','stock':'banner stock','custom-furniture':'hero process making enquiry','preserve-your-memories':'banner intro keepsakes how video form','about':'hero story video numbers workshop faq cta','contact':'banner form map','cart':'cart product_list','search':'search main','news':'main','privacy-policy':'main','404':'main product_list'}
with sync_playwright() as pw:
    b=pw.chromium.launch(); c=b.new_context(viewport={'width':1440,'height':900}); p=c.new_page(); p.on('pageerror',lambda e:print('ERR',p.url[-30:],e)); p.on('requestfailed',lambda r:'google' in r.url or print('REQ FAIL',r.url[-60:]))
    if 'a' in part:
        for f,want in LIVE.items():
            p.goto(u(f+'.html')); p.wait_for_timeout(350); S=p.evaluate("[...document.querySelectorAll('[data-sec]')].map(e=>e.dataset.sec)"); miss=[x for x in (want+' newsletter').split() if x not in S]
            shell=p.evaluate("['.an','.hd','footer','.wf','#cart'].every(s=>document.querySelector(s))"); bad=p.evaluate("[...document.images].filter(i=>i.complete&&!i.naturalWidth&&i.getAttribute('src')).map(i=>i.src)")
            L=p.evaluate("[...new Set([...document.querySelectorAll('a[href]')].map(a=>a.href).filter(h=>h.startsWith('file:')))].map(h=>decodeURIComponent(new URL(h).pathname).slice(1))"); dead=p.evaluate("[...document.querySelectorAll('a[href=\"#\"]')].length")
            ok(f'{f}: {len(S)} sections, images, links',not miss and shell and not bad and not dead and all(pathlib.Path(x).exists() for x in L),f'missing {miss} bad {bad} dead {dead}' if miss or bad or dead else '')
    if 'b' in part:
        p.goto(u('index.html')); p.wait_for_timeout(1300); n0=p.inner_text('#hn'); p.click('#nx'); p.wait_for_timeout(2900); ok('hero changes',p.inner_text('#hn')!=n0)
        p.hover('.hs>a'); p.wait_for_timeout(400); ok('shop menu opens',p.is_visible('.dd .dp')); p.mouse.move(700,600)
        p.click('#wn'); p.wait_for_timeout(1700); ok('warmth slide',p.get_attribute('#wl','href')=='shop.html#Coffee'); p.click('[data-add="live-edge-walnut-side-table|0"]'); p.click('#cb [data-q="1"]'); ok('cart drawer total','76,000' in p.inner_text('#cb .tot .d')); p.keyboard.press('Escape')
        p.hover('.rw[data-i="2"]'); p.wait_for_timeout(1300); ok('best seller photo follows the row','ocean-blue' in p.get_attribute('.sg2','href') and 'on' in p.get_attribute('.rw[data-i="2"]','class'))
        p.goto(u('cart.html')); ok('cart page total','76,000' in p.inner_text('#cp .tot .d') and '38,000' in p.inner_text('#cp .tot p')); p.click('#cp [data-q="-1"]'); ok('cart page change','38,000' in p.inner_text('#cp .tot .d'))
        p.goto(u('product.html','?id=ocean-resin-dining-table')); p.wait_for_timeout(1200); p.click('.pi [data-v="1"]'); p.click('[data-n="1"]'); ok('size price','420,000' in p.inner_text('.prc')); p.click('#bn'); p.wait_for_url('**/cart.html'); ok('buy now goes to cart','878,000' in p.inner_text('#cp .tot .d'),p.inner_text('#cp .tot .d'))
        p.goto(u('product.html','?id=oak-tripod-floor-lamp')); ok('sold out product',not p.query_selector('#ad') and 'back' in p.inner_text('#ask'))
        N=lambda:len(p.query_selector_all('.gd .cd')); p.goto(u('shop.html','#Lamps')); p.wait_for_timeout(900); ok('collection link',N()==3 and 'LAMPS' in p.inner_text('h1').upper(),p.inner_text('h1')); ok('painted title follows the collection',p.evaluate('wl_t()')=='Lamps'); p.click('[data-f="All"]'); p.select_option('[name=r]','Ocean blue'); ok('resin filter',N()==2); p.click('#fb [type=reset]'); p.wait_for_timeout(100); p.fill('[name=hi]','40000'); ok('price filter',N()==4); p.select_option('[name=s]','lo'); ok('sort','Emerald Crescent' in p.eval_on_selector('.gd h2','e=>e.textContent')); p.select_option('[name=w]','Acacia'); ok('empty result message',N()==0 and 'Nothing matches' in p.inner_text('.gd'))
        p.goto(u('stock.html')); p.click('#rf [data-v="Lamps"]'); ok('ready filter',len(p.query_selector_all('#rg .cd'))==1); p.click('.tabs [data-t=slabs]'); p.wait_for_timeout(900); p.click('#wf [data-v="Kikar"]'); ok('slab wood filter',len(p.query_selector_all('.sg article'))==2); p.click('[data-pick="8"]'); p.click('#or [data-v="Emerald"]'); h=p.get_attribute('#sw','href'); ok('slab message','Kikar' in h and 'emerald' in h and '08' in h)
        p.goto(u('search.html')); p.fill('.sq input','walnut tables'); p.click('.sq button'); p.wait_for_timeout(500); ok('search',len(p.query_selector_all('#sr .cd'))==5,p.inner_text('.sn'))
        for f,q,s in (('custom-furniture.html','?type=Office%20table','[data-form]'),('preserve-your-memories.html','','[data-form]')):
            p.goto(u(f,q)); p.evaluate('window.open=x=>window.__u=x'); p.fill(s+' [name=n]','Test'); p.fill(s+' [name=t]','0300'); p.fill(s+' [name=m]','Hello'); p.click(s+' button'); m=p.evaluate('window.__u') or ''; ok(f+' form','Test' in m and ('Office' in m if q else 'Flowers' in m))
        p.goto(u('contact.html')); p.evaluate('window.open=x=>window.__u=x'); p.fill('[name=n]','Test'); p.fill('[name=t]','0300'); p.fill('[name=m]','a lamp'); p.click('#cf button'); ok('contact form','lamp' in (p.evaluate('window.__u') or ''))
        r=b.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce'); q=r.new_page(); q.on('pageerror',lambda e:print('RM ERR',e))
        for f in LIVE: q.goto(u(f+'.html')); q.wait_for_timeout(150)
        q.goto(u('index.html')); q.click('#nx'); ok('reduced motion','Amber' in q.inner_text('#hn'))
    b.close()
