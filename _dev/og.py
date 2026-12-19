from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist']);g=b.new_context(viewport={'width':1200,'height':630},device_scale_factor=1).new_page();g.goto('http://127.0.0.1:8871/?adult');g.add_style_tag(content='.nav,.hero-foot .row{visibility:hidden}');g.wait_for_timeout(3600);g.screenshot(path='../shots/og.png');b.close()
Image.open('../shots/og.png').convert('RGB').save('../assets/img/og.jpg',quality=86)
