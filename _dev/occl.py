# text must not be covered or cut at any size: python occl.py <a|b>
import sys
from playwright.sync_api import sync_playwright
V=[(320,568),(360,640),(375,667),(390,844),(412,915),(430,932),(768,1024),(820,1180),(1024,768),(1180,820),(1280,720),(1366,768),(1440,900),(1920,1080),(2560,1300)]
V=V[::2] if sys.argv[1]=='a' else V[1::2]
JS='''()=>{const H=innerHeight,W=innerWidth,o=[],vis=e=>{let x=e;while(x&&x!==document.body){const s=getComputedStyle(x);if(s.visibility==='hidden'||+s.opacity<.6||s.display==='none')return false;x=x.parentElement}return true};
const rg=e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect(),s=getComputedStyle(e),f=parseFloat(s.fontSize);if(!/Bodoni|Title/.test(s.fontFamily))return q;const d=/[gjpqy,]/.test(e.textContent);return{left:q.left,right:q.right,width:q.width,top:q.top+f*.2,bottom:q.bottom-f*(d?.06:.27)}};
const T=[...document.querySelectorAll('h1 .word,h2,h3,p:not(.months):not(.sum-t),dd,dt,.leave li,.btn,.months span,.months em,.big')].filter(e=>e.offsetParent&&!e.closest('#gate')&&vis(e)).map(e=>({e,r:e.matches('.btn')?e.getBoundingClientRect():rg(e),t:e.textContent.trim().slice(0,22)})).filter(x=>x.r.width&&x.r.bottom>0&&x.r.top<H);
const hit=(a,b,p=3)=>a.left+p<b.right&&b.left+p<a.right&&a.top+p<b.bottom&&b.top+p<a.bottom;
for(const x of T){if(x.r.left<-1||x.r.right>W+1)o.push('CUTX '+x.t);if(x.e.closest('.stage')&&PIN&&(x.r.top<-2||x.r.bottom>H+2))o.push('CUTY '+x.t+' '+Math.round(x.r.top)+'-'+Math.round(x.r.bottom));
 for(const b of document.querySelectorAll('.w-bottle'))if(vis(b)){const q=b.getBoundingClientRect(),bb={left:q.left+q.width*.06,right:q.right-q.width*.06,top:q.top+4,bottom:q.bottom-4};if(hit(x.r,bb)&&!x.e.matches('h1 .word'))o.push('BOTTLE over '+x.t)}
 {const m=document.querySelector('.molly-photo');if(x.e.closest('.molly-copy')&&vis(m)){const q=m.getBoundingClientRect(),nw=m.naturalWidth,nh=m.naturalHeight,k=Math.max(q.width/nw,q.height/nh),op=getComputedStyle(m).objectPosition.split(' ').map(parseFloat),ox=q.left+(q.width-nw*k)*op[0]/100,oy=q.top+(q.height-nh*k)*op[1]/100,sq=nw===nh,L=sq?.255:.52,B=sq?.83:.81;if(hit(x.r,{left:ox+L*nw*k,right:ox+nw*k,top:oy+.3*nh*k,bottom:Math.min(q.bottom,oy+B*nh*k)}))o.push('PHOTO under '+x.t)}}for(const y of T)if(x!==y&&!x.e.contains(y.e)&&!y.e.contains(x.e)&&x.e.compareDocumentPosition(y.e)&4&&hit(x.r,y.r,6))o.push('TEXT '+x.t+' | '+y.t)}
return [...new Set(o)]}'''
bad=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist'])
    for w,h in V:
        c=b.new_context(viewport={'width':w,'height':h},is_mobile=w<800,has_touch=w<800);g=c.new_page();g.goto('http://127.0.0.1:8871/?adult');g.wait_for_timeout(700)
        P=g.evaluate('''()=>{const o=[],t=s=>{const e=document.querySelector(s);return[e.getBoundingClientRect().top+scrollY,e.offsetHeight-innerHeight]};const a=(s,l)=>{const[y,h]=t(s);l.forEach(p=>o.push([s+' '+p,y+h*p]))};a('#hero',[0]);a('#creed',[.55]);a('#wines',[.12,.48,.85]);a('#cellar',[.5,.95]);a('#molly',[.97]);a('#farm',[.9]);return o}''')
        f=g.evaluate("(()=>{const o=[];for(const s of['#scores','#record','#guide','#story','#order','.foot']){const e=document.querySelector(s),y=e.getBoundingClientRect().top+scrollY;for(let k=0;k<e.offsetHeight;k+=innerHeight*.9)o.push([s+' '+Math.round(k),y+k])}return o})()")
        res=[]
        for pin,L in((1,P),(0,f)):
            for n,y in L:
                g.evaluate(f'scrollTo({{top:{y},behavior:"instant"}})');g.wait_for_timeout(190 if pin else 130)
                r=g.evaluate(JS.replace('PIN',str(pin)));r=[x for x in r if pin or not x.startswith('CUTY')]
                if r:res.append((n,r[:4]))
        ov=g.evaluate('document.documentElement.scrollWidth')-w
        print(w,h,'overflow' if ov>0 else 'ok',ov,res);bad+=len(res)+(ov>0);c.close()
    b.close()
print('bad',bad)
