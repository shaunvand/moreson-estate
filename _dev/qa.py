# screenshots while scrolling. python qa.py <d|m|t|r> [from] [to] [step] [url]
import sys,time
from playwright.sync_api import sync_playwright
from PIL import Image
mode=sys.argv[1];a=float(sys.argv[2]) if len(sys.argv)>2 else 0;b=float(sys.argv[3]) if len(sys.argv)>3 else 1e9;st=float(sys.argv[4]) if len(sys.argv)>4 else .8
url=sys.argv[5] if len(sys.argv)>5 else 'http://127.0.0.1:8871/'
W,H={'d':(1440,900),'m':(390,844),'t':(820,1180),'r':(1440,900)}[mode]
errs=[]
with sync_playwright() as p:
    br=p.chromium.launch(args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist'])
    c=br.new_context(viewport={'width':W,'height':H},device_scale_factor=1 if mode!='m' else 2,reduced_motion='reduce' if mode=='r' else 'no-preference',is_mobile=mode=='m',has_touch=mode=='m')
    pg=c.new_page();pg.on('console',lambda m:errs.append(m.text) if m.type in('error','warning') else None);pg.on('pageerror',lambda e:errs.append('PE '+str(e)));pg.on('response',lambda r:errs.append(f'{r.status} {r.url}') if r.status>=400 else None)
    pg.goto(url+'?adult',wait_until='load');t0=time.time();shots=[]
    if a==0 and mode!='r': pg.wait_for_timeout(2600);f=f'../shots/{mode}_pour.png';pg.screenshot(path=f);shots.append(('pour',f));pg.wait_for_timeout(3600)
    else: pg.wait_for_timeout(800)
    h=pg.evaluate('document.documentElement.scrollHeight');y=a*H;n=0
    while y<min(h-H,b*H)+1 and time.time()-t0<80:
        pg.evaluate(f'window.scrollTo({{top:{y},behavior:"instant"}})');pg.wait_for_timeout(650)
        f=f'../shots/{mode}_{n:02d}.png';pg.screenshot(path=f);shots.append((f'{y/H:.2f}',f));y+=st*H;n+=1
    print('h',h/H,'overflow',pg.evaluate('document.documentElement.scrollWidth')-W,'gl',pg.evaluate('document.documentElement.className'),'fps',pg.evaluate('new Promise(r=>{let n=0,t=performance.now();(function f(){n++;performance.now()-t>1000?r(n):requestAnimationFrame(f)})()})'))
    print('errors',list(dict.fromkeys(errs))[:8]);br.close()
from PIL import ImageDraw
cw={'d':620,'r':620,'m':250,'t':330}[mode];ch=round(cw*H/W);cols=1860//cw
for s in range(0,len(shots),cols*4):
    L=shots[s:s+cols*4];sh=Image.new('RGB',(cols*cw,((len(L)-1)//cols+1)*(ch+16)),'#444');d=ImageDraw.Draw(sh)
    for k,(t,f) in enumerate(L): sh.paste(Image.open(f).convert('RGB').resize((cw-6,ch)),(k%cols*cw,k//cols*(ch+16)+14));d.text((k%cols*cw+4,k//cols*(ch+16)+1),t,fill='white')
    sh.save(f'../shots/sheet_{mode}{s//(cols*4)}.jpg',quality=86)
print(len(shots))
