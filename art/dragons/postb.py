import sys,numpy as np
from PIL import Image,ImageFilter
src,out,bgra,bloom,thr=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5])
im=Image.open(src).convert('RGB').resize((690,412),Image.LANCZOS)
im=im.filter(ImageFilter.UnsharpMask(1,50,2)); a=np.asarray(im).astype(float)/255
if bloom:
    l=a.max(2,keepdims=True); b=a*np.clip((l-thr)/(1-thr),0,1)
    bi=Image.fromarray((b*255).astype('uint8'))
    g=sum(np.asarray(bi.filter(ImageFilter.GaussianBlur(r))).astype(float)/255 for r in(4,14,40))/3
    a=1-(1-a)*(1-np.clip(g*bloom,0,1))
r=np.random.default_rng(3); n=r.normal(0,1,(412,690)); c=np.asarray(Image.fromarray((r.random((206,345))*255).astype('uint8')).resize((690,412),Image.BICUBIC)).astype(float)/255-.5
a*=1+((n*.022+c*.05)*(1.15-.7*a.max(2)))[...,None]
y,x=np.mgrid[0:412,0:690]; v=((x/689-.5)**2*1.1+(y/411-.5)**2*1.1); a*=(1-.38*np.clip(v-.12,0,1)*2)[...,None]
a=(np.clip(a,0,1)*255).astype('uint8'); Image.fromarray(a).save(out)
q=np.dstack([a[...,::-1],np.full((412,690),255,'uint8')]); open(bgra,'wb').write(q.tobytes()); print(q.nbytes)
