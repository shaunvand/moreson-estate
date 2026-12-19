from playwright.sync_api import sync_playwright
U='https://shaunvand.github.io/moreson-estate/'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist'])
    for w,h in((1440,900),(390,844)):
        E=[];S=[0];H=set();g=b.new_context(viewport={'width':w,'height':h},is_mobile=w<800,has_touch=w<800).new_page()
        g.on('console',lambda m:E.append(m.text) if m.type in('error','warning') else None);g.on('pageerror',lambda e:E.append(str(e)))
        def r(x):
            H.add(x.url.split('/')[2]) if x.url.startswith('http') else 0
            if x.status>=400:E.append(f'{x.status} {x.url}')
            try:S[0]+=len(x.body())
            except Exception:pass
        g.on('response',r);g.goto(U,wait_until='load');first=S[0];g.click('#gate-yes');g.wait_for_timeout(1500)
        n=g.evaluate('document.documentElement.scrollHeight');y=0
        while y<n:g.evaluate(f'scrollTo({{top:{y},behavior:"instant"}})');g.wait_for_timeout(140);y+=h*.9
        g.wait_for_timeout(600);print(w,'errors',E,'hosts',H,'first load KB',first//1024,'total KB',S[0]//1024,'broken',g.evaluate('[...document.images].filter(i=>!i.naturalWidth).map(i=>i.currentSrc||i.src)'),g.evaluate("document.querySelector('meta[name=robots]').content"),g.evaluate('document.documentElement.className'))
    b.close()
