import json,math,time,os
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(D);P=lambda *a:os.path.join(R,*a)
t=open(P('index.template.html'),encoding='utf-8').read()
BASE='https://shaunvand.github.io/moreson-estate/'
W=[('bubbly','Bubbly','12 bottles',1539,12,1,'miss-molly-bubbly-12-bottle-box-edition','37736226095290'),
('rose','Petit Rosé','12 bottles',1539,12,1,'miss-molly-petit-rose-12-bottle-box-edition','32355573432382'),
('blanc','Blanc de Blancs 2021','6 bottles',1795,6,1,'miss-molly-blanc-de-blancs-15-12-bottle-box-edition','37989893275834'),
('drw','Dr Reason Why 2022','12 bottles, unwooded Chardonnay',1100,12,0,'copy-of-dr-reason-why-2022-12-bottle-edition','43270433210605')]
rows=''
for k,n,s,p,b,m,h,v in W:
    rows+=f'''      <div class="line" data-k="{k}" data-p="{p}" data-b="{b}" data-m="{m}" data-v="{v}">
        <div><h3><a href="https://moreson.co.za/products/{h}" target="_blank" rel="noopener">{n}</a></h3><p>{s}</p></div>
        <p class="lp">R{p:,}</p>
        <div class="qty"><button type="button" data-d="-1" aria-label="Remove a case of {n}">&minus;</button><output aria-label="Cases of {n}">0</output><button type="button" data-d="1" aria-label="Add a case of {n}">+</button></div>
      </div>
'''
# crest outline (quatrefoil with notched corners), used as the iris
def quat(r):
    a=.62*r;n=.16*r
    return (f'M{-a:.1f} {-r*.80:.1f}Q0 {-r*1.16:.1f} {a:.1f} {-r*.80:.1f}A{n:.1f} {n:.1f} 0 0 0 {r*.80:.1f} {-a:.1f}Q{r*1.16:.1f} 0 {r*.80:.1f} {a:.1f}'
            f'A{n:.1f} {n:.1f} 0 0 0 {a:.1f} {r*.80:.1f}Q0 {r*1.16:.1f} {-a:.1f} {r*.80:.1f}A{n:.1f} {n:.1f} 0 0 0 {-r*.80:.1f} {a:.1f}Q{-r*1.16:.1f} 0 {-r*.80:.1f} {-a:.1f}A{n:.1f} {n:.1f} 0 0 0 {-a:.1f} {-r*.80:.1f}Z')
q=quat(300)
iris=f'<g id="iris-g"><path class="iris-plate" fill-rule="evenodd" d="M-200000 -200000H200000V200000H-200000Z{q}"/><path class="iris-ring" d="{quat(309)}"/></g>'
# sun rays, as on the farm's own emblem
rays=''.join(f'<path d="M{math.cos(a-.045)*205:.1f} {math.sin(a-.045)*205:.1f}L{math.cos(a-.075)*495:.1f} {math.sin(a-.075)*495:.1f}L{math.cos(a+.075)*495:.1f} {math.sin(a+.075)*495:.1f}L{math.cos(a+.045)*205:.1f} {math.sin(a+.045)*205:.1f}Z"/>' for a in [i*math.tau/24 for i in range(24)])
# land: ridgeline traced from the farm's own photo, then two lower hills, bell tower, vine rows
r=json.load(open(os.path.join(D,'ridge.json')));lo,hi=min(r),max(r)
def ridge(x0,x1,y0,h,flip=False,base=900):
    v=r[::-1] if flip else r;n=len(v)-1
    return f'M{x0} {base}'+''.join(f'L{x0+(x1-x0)*i/n:.0f} {y0+(a-lo)/(hi-lo)*h:.1f}' for i,a in enumerate(v))+f'L{x1} {base}Z'
hz=640
land=f'<path class="m1" d="{ridge(-90,1720,372,250,True)}"/><path class="m2" d="{ridge(-40,1720,430,205)}"/>'
land+=f'<path class="m3" d="M-20 900V610C200 585 420 625 700 618S1250 575 1620 606V900Z"/>'
tx=1180
land+=f'<g class="tower"><path d="M{tx-26} 640V540H{tx+26}V640Z"/><path d="M{tx-33} 541L{tx} 512L{tx+33} 541Z"/><path class="win" d="M{tx-8} 584V562A8 8 0 0 1 {tx+8} 562V584Z"/><path d="M{tx+26} 640V592L{tx+60} 572L{tx+150} 572L{tx+184} 592V640Z"/></g>'
land+=f'<path class="g0" d="M-20 900V{hz}H1620V900Z"/>'
vx=760;N=15
for i in range(-N,N+1):
    if i==0: pass
    bx=vx+i*150; w=58
    land+=f'<path class="vr" d="M{vx+i*9:.1f} {hz}L{vx+i*9+3:.1f} {hz}L{bx+w} 960L{bx-w} 960Z"/>'
land=f'<g class="lit">{land}</g><g class="nite">{land}</g>'
ld={"@context":"https://schema.org","@graph":[{"@type":"Winery","name":"Môreson","url":"https://moreson.co.za/","address":{"@type":"PostalAddress","addressLocality":"Franschhoek","addressRegion":"Western Cape","addressCountry":"ZA"},"publicAccess":False,"sameAs":["https://www.facebook.com/moreson","https://www.instagram.com/moresonwinefarm"]}]+
[{"@type":"Product","name":("Miss Molly " if m else "Môreson ")+n,"brand":{"@type":"Brand","name":"Miss Molly" if m else "Môreson"},"category":"Cap Classique" if m else "Chardonnay",**({"image":BASE+f"assets/img/{k}.webp"} if m else {}),"offers":{"@type":"Offer","price":str(p),"priceCurrency":"ZAR","availability":"https://schema.org/InStock","url":f"https://moreson.co.za/products/{h}"}} for k,n,s,p,b,m,h,v in W]}
for k,v in {'ROWS':rows.rstrip('\n'),'IRIS':iris,'RAYS':rays,'LAND':land,'LD':json.dumps(ld,ensure_ascii=False),'BASE':BASE,'V':str(int(time.time()))}.items(): t=t.replace('{{'+k+'}}',v)
assert '{{' not in t
open(P('index.html'),'w',encoding='utf-8',newline='\n').write(t);print('built',len(t))
