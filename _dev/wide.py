# extend the plain studio backdrop to the left so the headline has clean space; static title font; og + icon
from PIL import Image,ImageDraw,ImageFilter,ImageFont
import numpy as np,glob,cv2
f=lambda n:glob.glob('raw/im/'+n+'_*')[0];O='../assets/img/'
im=np.array(Image.open(f('127')).convert('RGB')).astype(np.float32);H,W=im.shape[:2]
E=1000
strip=im[:,:120].mean(1,keepdims=True);strip=cv2.GaussianBlur(strip.reshape(H,1,3),(1,0x1f),0).reshape(H,1,3)
x=np.arange(E)/E
far=strip*np.array([.97,.96,.95]);ext=far+(strip-far)*x[None,:,None]
hf=im[:,:440]-cv2.GaussianBlur(im[:,:440],(0,0),24);tile=np.concatenate([hf,hf[:,::-1]],1);tile=np.concatenate([tile,tile],1)[:,:E][:,::-1];ext+=tile
o=np.concatenate([ext,im],1);B=260
for i in range(B):
    a=i/B;a=a*a*(3-2*a);o[:,E+i]=(strip[:,0]+hf[:,i])*(1-a)+im[:,i]*a
o=np.clip(o,0,255).astype(np.uint8);w=Image.fromarray(o);print(w.size)
w=w.crop((0,120,w.width,1800));w.resize((2200,round(w.height*2200/w.width)),Image.LANCZOS).save(O+'tiara-wide.webp',quality=82);w.resize((1200,round(w.height*1200/w.width))).save('raw/wide.jpg')
og=Image.open('../shots/d_00.png').convert('RGB') if glob.glob('../shots/d_00.png') else None
c=Image.open(O+'crest.webp').convert('RGBA');ic=Image.new('RGBA',(192,192),(180,23,45,255));c.thumbnail((170,170));ic.alpha_composite(c,((192-c.width)//2,(192-c.height)//2));ic.save(O+'icon.png')
