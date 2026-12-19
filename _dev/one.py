import sys
from playwright.sync_api import sync_playwright
w,h,sel,p=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],float(sys.argv[4])
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist']);g=b.new_context(viewport={'width':w,'height':h},is_mobile=w<800,device_scale_factor=2 if w<800 else 1).new_page();g.goto('http://127.0.0.1:8871/?adult');g.wait_for_timeout(700 if p else 6200)
    y=g.evaluate(f"(()=>{{const e=document.querySelector('{sel}');return e.getBoundingClientRect().top+scrollY+(e.offsetHeight-innerHeight)*{p}}})()");g.evaluate(f'scrollTo({{top:{y},behavior:"instant"}})');g.wait_for_timeout(1500);g.screenshot(path=sys.argv[5]);b.close()
