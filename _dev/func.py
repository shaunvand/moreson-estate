# behaviour tests; never opens the live shop or submits anything
from playwright.sync_api import sync_playwright
import re
U='http://127.0.0.1:8871/';R=[]
def ok(n,v,x=''):R.append(bool(v));print('PASS' if v else 'FAIL',n,x)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':1440,'height':900});ext=[]
    c.on('request',lambda r:ext.append(r.url) if '127.0.0.1' not in r.url and not r.url.startswith(('data:','blob:')) else None)
    g=c.new_page();g.goto(U);g.wait_for_timeout(700)
    ok('gate shown',g.is_visible('#gate'));ok('focus on yes',g.evaluate('document.activeElement.id')=='gate-yes')
    ok('page inert behind gate',g.evaluate("document.querySelector('main').hasAttribute('inert')"))
    g.keyboard.press('Tab');g.keyboard.press('Tab');ok('tab trapped',g.evaluate("document.activeElement.closest('#gate')!==null"))
    g.click('#gate-no');ok('under-18 message','wait for you' in g.inner_text('#gate-msg'));g.screenshot(path='../shots/gate.png')
    g.focus('#gate-yes');g.keyboard.press('Enter');g.wait_for_timeout(1200);ok('gate closes',not g.is_visible('#gate'));ok('inert removed',not g.evaluate("document.querySelector('main').hasAttribute('inert')"))
    g.reload();g.wait_for_timeout(500);ok('remembered',not g.is_visible('#gate'))
    g.evaluate("document.querySelector('[data-add=bubbly]').click();document.querySelector('[data-add=blanc]').click()")
    q=lambda k,d:g.evaluate(f"document.querySelector('.line[data-k={k}] [data-d=\"{d}\"]').click()")
    q('bubbly',1);q('drw',1)
    ok('total',g.inner_text('#sum-r')=='R5,973',g.inner_text('#sum-r'));ok('bottles','42 bottles' in g.inner_text('#sum-n'),g.inner_text('#sum-n'))
    ok('guide dogs R30','R30 ' in g.inner_text('#sum-d'));h=g.get_attribute('#checkout','href');ok('cart link',h=='https://moreson.co.za/cart/37736226095290:2,37989893275834:1,43270433210605:1',h)
    ok('nav count',g.inner_text('#nav-count')=='4')
    for _ in range(3):q('bubbly',-1)
    ok('no negative',g.inner_text('.line[data-k=bubbly] output')=='0')
    bad=g.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].filter(a=>!document.querySelector(a.getAttribute('href'))).map(a=>a.href)");ok('anchors',not bad,bad)
    ok('blank links have noopener',g.evaluate("[...document.querySelectorAll('a[target=_blank]')].every(a=>/noopener/.test(a.rel))"))
    ok('img alt attrs',g.evaluate("[...document.images].every(i=>i.hasAttribute('alt'))"));ok('one h1',g.evaluate("document.querySelectorAll('h1').length")==1)
    g.evaluate("document.querySelector('.nav a[href=\"#farm\"]').click()");g.wait_for_timeout(2300);ok('nav scroll to farm',abs(g.evaluate("document.querySelector('#farm').getBoundingClientRect().top"))<90,g.evaluate("document.querySelector('#farm').getBoundingClientRect().top"))
    ok('no outside requests',not ext,ext[:3])
    n=b.new_context(java_script_enabled=False,viewport={'width':1440,'height':900}).new_page();n.goto(U);ok('no-JS: no gate, content visible',not n.is_visible('#gate') and n.is_visible('#title') and n.is_visible('.w-name h2'));n.screenshot(path='../shots/nojs.png')
    # WebGL off: h1 must stay visible
    w=b.new_context(viewport={'width':1440,'height':900});w.add_init_script("HTMLCanvasElement.prototype.getContext=(o=>function(t,...a){return /webgl/.test(t)?null:o.call(this,t,...a)})(HTMLCanvasElement.prototype.getContext)");w=w.new_page();w.goto(U+'?adult');w.wait_for_timeout(1800);ok('no WebGL: h1 coloured',w.evaluate("getComputedStyle(document.querySelector('#title .word')).color")!='rgba(0, 0, 0, 0)');w.screenshot(path='../shots/nogl.png')
    b.close()
print(sum(R),'/',len(R))
