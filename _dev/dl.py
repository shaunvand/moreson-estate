import urllib.request,concurrent.futures as cf,os,re,io,json
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
os.makedirs('raw/im',exist_ok=True)
L=[l.split(' ',1) for l in open('raw/imgs.txt',encoding='utf-8').read().splitlines()]
h=open('raw/home.html',encoding='utf-8').read()
for u in set(re.findall(r'(?:https?:)?//(?:cdn\.shopify\.com|moreson\.co\.za)/[^"\s\\]+?\.(?:jpe?g|png|webp)',h)): L.append(['home',u])
for p in json.load(open('raw/products.json',encoding='utf-8'))['products']:
    for i in p['images']: L.append(['prod',i['src'].split('?')[0]])
seen=set();J=[]
for n,u in L:
    u=re.sub(r'_(\d+x\d*|\d*x\d+|grande|large|medium|compact|small|1024x1024)(?=\.\w+$)','',u)
    if u.startswith('//'):u='https:'+u
    if u in seen or not u.startswith('http'):continue
    seen.add(u);J.append((n,u))
def g(a):
    i,(n,u)=a
    f='raw/im/%03d_%s'%(i,re.sub(r'[^\w.]','_',u.split('/')[-1])[:60])
    try:
        if not os.path.exists(f):
            d=urllib.request.urlopen(urllib.request.Request(u+'?width=1800' if 'shopify' in u or 'moreson.co.za' in u else u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read(); open(f,'wb').write(d)
        im=Image.open(f);im.load();return i,n,f,im.size
    except Exception as e: return i,n,u,str(e)[:50]
with cf.ThreadPoolExecutor(8) as ex:R=list(ex.map(g,enumerate(J)))
ok=[r for r in R if isinstance(r[3],tuple)]
open('raw/im.txt','w',encoding='utf-8').write('\n'.join(map(str,R)))
print(len(R),len(ok))
W=8
for s in range(0,len(ok),40):
    sh=Image.new('RGB',(W*230,5*200),'#222');d=ImageDraw.Draw(sh)
    for k,(i,n,f,z) in enumerate(ok[s:s+40]):
        im=Image.open(f).convert('RGBA');im.thumbnail((225,180));sh.paste(im.convert('RGB'),(k%W*230,k//W*200));d.text((k%W*230+3,k//W*200+182),f'{i} {z[0]}x{z[1]}',fill='white')
    sh.save(f'raw/sheet{s//40}.jpg')
