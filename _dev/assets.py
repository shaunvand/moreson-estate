from PIL import Image,ImageFilter,ImageOps
import numpy as np,cv2,glob
R='raw/im/';O='../assets/img/'
f=lambda n:glob.glob(R+n+'_*')[0]
def trim(im): return im.crop(im.getchannel('A').point(lambda v:255*(v>12)).getbbox())
def bottle(im,name):
    im=trim(im); print(name,im.size)
    for h,s in((1500,''),(760,'-s')):
        im.resize((round(im.width*h/im.height),h),Image.LANCZOS).save(O+name+s+'.webp',quality=86)
    return im
b=Image.open(f('125')); print(b.mode); B=bottle(b.convert('RGBA'),'bubbly')
bottle(Image.open(f('122')).convert('RGBA'),'blanc')
# rose: white background -> alpha by border flood
im=cv2.imread(f('117')); h,w=im.shape[:2]
m=np.zeros((h+2,w+2),np.uint8)
g=im.copy()
for p in((0,0),(w-1,0),(0,h-1),(w-1,h-1)): cv2.floodFill(g,m,p,(0,0,0),(5,)*3,(5,)*3,4|cv2.FLOODFILL_MASK_ONLY|(255<<8)|cv2.FLOODFILL_FIXED_RANGE)
a=255-m[1:-1,1:-1]; a=cv2.erode(a,np.ones((3,3),np.uint8),iterations=2); a=cv2.GaussianBlur(a,(0,0),1.6)
r=cv2.cvtColor(im,cv2.COLOR_BGR2RGB); bottle(Image.fromarray(np.dstack([r,a])),'rose')
def photo(n,name,ws,crop=None,q=80):
    i=ImageOps.exif_transpose(Image.open(f(n))).convert('RGB')
    if crop:i=i.crop(crop)
    for w in ws:
        j=i if i.width<=w else i.resize((w,round(i.height*w/i.width)),Image.LANCZOS); j.save(f'{O}{name}-{w}.webp',quality=q)
    print(name,i.size)
photo('119','chess',(1800,900)); photo('127','tiara',(1800,900)); photo('101','bed',(1800,900)); photo('124','table',(1600,800)); photo('128','lineup',(1800,900)); photo('113','paws',(1200,700))
photo('023','harvest',(1024,)); photo('025','picker',(1024,)); photo('019','walk',(960,)); photo('004','track',(1600,900)); photo('022','vines',(1024,));photo('024','molly-vines',(1024,))
for n,name in(('111','crest'),('114','logo')):
    i=Image.open(f(n)).convert('RGBA');print(name,i.size,i.getpixel((i.width//2,i.height//2)));A=i.getchannel('A')
    w=Image.new('RGBA',i.size,(255,244,226,0));w.putalpha(A);w=trim(w);w.save(O+name+'.webp',quality=90,lossless=True)
    k=Image.new('RGBA',i.size,(26,9,10,0));k.putalpha(A);trim(k).save(O+name+'-ink.webp',lossless=True)
# neck preview for the open bottle
B.crop((0,0,B.width,1500)).save('raw/neck.png')
