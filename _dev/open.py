# open bottle (cork off) for the pour, smoother rose edge, traced ridgeline, og image
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2,glob,random,json
f=lambda n:glob.glob('raw/im/'+n+'_*')[0]
O='../assets/img/'
def trim(im): return im.crop(im.getchannel('A').point(lambda v:255*(v>12)).getbbox())
B=trim(Image.open(f('125')).convert('RGBA'));W,H=B.size
a=np.array(B);al=a[...,3]
cut=575;random.seed(4)
row=np.where(al[cut]>128)[0];x0,x1=row[0],row[-1];cx=(x0+x1)/2
edge=[(x0-60,cut+10)]+[(x0-20+i*(x1-x0+40)/14,cut+random.randint(-34,16)) for i in range(15)]+[(x1+60,cut)]
m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon(edge+[(W,cut+20),(W,H),(0,H),(0,cut+20)],fill=255)
al2=np.minimum(al,np.array(m.filter(ImageFilter.GaussianBlur(1.5))))
body=B.copy();body.putalpha(Image.fromarray(al2))
lw=(x1-x0)*.80;top=cut-215
c=Image.new('RGBA',(W,H),(0,0,0,0))
xs=np.linspace(-1,1,W*1);X=(np.arange(W)-cx)/(lw/2)
def glass(y0,y1,k):
    g=np.zeros((H,W,4),np.uint8);inside=np.abs(X)<=k
    t=np.clip(X/k,-1,1);sh=.30+.55*np.exp(-((t+.45)/.16)**2)+.35*np.exp(-((t-.62)/.1)**2)-.18*np.abs(t)**4
    for ch,v in enumerate((118,150,62)): g[y0:y1,:,ch]=np.clip(v*sh*.95+(sh>.75)*22,0,255).astype(np.uint8)
    g[y0:y1,:,3]=(inside*255).astype(np.uint8);return Image.fromarray(g)
c.alpha_composite(glass(top+20,cut+30,.80));c.alpha_composite(glass(top+30,top+110,1.0))
d=ImageDraw.Draw(c)
d.ellipse((cx-lw/2,top+8,cx+lw/2,top+56),fill=(104,128,62,255));d.ellipse((cx-lw*.36,top+17,cx+lw*.36,top+47),fill=(24,30,8,255))
d.ellipse((cx-lw/2,top+88,cx+lw/2,top+132),fill=(42,58,20,255))
c=c.filter(ImageFilter.GaussianBlur(2));c.alpha_composite(body)
t=trim(c);print('open',t.size);t.resize((round(t.width*1300/t.height),1300),Image.LANCZOS).save(O+'open.webp',quality=86)
t.crop((0,0,t.width,1100)).save('raw/openchk.png')
# rose edge
im=cv2.imread(f('117'));h,w=im.shape[:2];mk=np.zeros((h+2,w+2),np.uint8)
for p in((0,0),(w-1,0),(0,h-1),(w-1,h-1)):cv2.floodFill(im.copy(),mk,p,(0,0,0),(9,)*3,(9,)*3,4|cv2.FLOODFILL_MASK_ONLY|(255<<8)|cv2.FLOODFILL_FIXED_RANGE)
al=255-mk[1:-1,1:-1];k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31));al=cv2.morphologyEx(cv2.morphologyEx(al,cv2.MORPH_CLOSE,k),cv2.MORPH_OPEN,k)
al=cv2.GaussianBlur(al,(0,0),9).astype(float);al=np.clip((al-150)/60*255,0,255).astype(np.uint8)
r=trim(Image.fromarray(np.dstack([cv2.cvtColor(im,cv2.COLOR_BGR2RGB),al])));print('rose',r.size)
for hh,s in((1500,''),(760,'-s')):r.resize((round(r.width*hh/r.height),hh),Image.LANCZOS).save(O+'rose'+s+'.webp',quality=86)
# ridgeline from the farm's own photo
g=cv2.cvtColor(cv2.imread(f('010')),cv2.COLOR_BGR2GRAY);g=cv2.GaussianBlur(g,(0,0),4);hh,ww=g.shape
pts=[]
for x in range(0,ww,18):
    col=g[:,x];y=next((y for y in range(int(hh*.2),int(hh*.62)) if col[y:y+60].mean()<78 and col[y:y+60].max()<105),int(hh*.5));pts.append(y)
p=np.array(pts,float);p=cv2.medianBlur(p.astype(np.float32).reshape(1,-1),5).ravel();print([int(v) for v in p])
json.dump([round(float(v/hh),4) for v in p],open('ridge.json','w'))
