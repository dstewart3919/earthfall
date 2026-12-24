"""Ceres: a dark, battered ball. The craters are made up, except the ones that make it itself: Occator with its bright salt (19.8 N, 239 E), Ahuna Mons, a lone steep mountain (10.5 S, 316 E),
and the two great old basins Kerwan (11 S, 124 E) and Yalode (43 S, 292 E). Heights 0..span as in the comet's map (16 bits in red and green). Longitude 0 is in the middle."""
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
rng=np.random.default_rng(1801)
def dirs(w,h):
    lo=((np.arange(w)+.5)/w-.5)*2*np.pi; la=(.5-(np.arange(h)+.5)/h)*np.pi; lo,la=np.meshgrid(lo,la); return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1).astype(np.float32)
cubes=[(rng.random((32,32,32)).astype(np.float32),rng.random(3)*32) for _ in range(40)]; used=[0]
def noise(d,f,o,g=.5,k=0):
    s=0;a=1;t=0
    for i in range(o):
        c,off=cubes[(k*7+i)%40]; p=(d*f*2**i+off)%32; s=s+a*map_coordinates(c,p.reshape(-1,3).T,order=1,mode='grid-wrap').reshape(d.shape[:2]); t+=a; a*=g
    return s/t
def ll(la,lo): la,lo=np.radians(la),np.radians(lo); return np.array([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],np.float32)
KM=470.
cr=[(ll(-10.8,124),142,3.0),(ll(-42.6,292.5),130,3.4),(ll(19.8,239.3),46,3.6),(ll(-37,86),85,3.2),(ll(33,317),38,3.0),(ll(52,238),52,3.4),(ll(-20,346),36,3.2),(ll(24,3),60,2.6),(ll(-9,21),31,2.8)]
for _ in range(2600):
    v=rng.normal(size=3); v/=np.linalg.norm(v); r=3.2*rng.random()**-.55; r=min(r,62); cr.append((v.astype(np.float32),r,min(3.4,.17*r**.85)))
def shape(d):
    h=1.9*(noise(d,1.4,4,.5,0)-.5)*2+.5*(noise(d,9,4,.55,1)-.5); H,W=h.shape; fresh=np.zeros_like(h)
    for v,r,dep in sorted(cr,key=lambda c:-c[1]):
        la=np.arcsin(v[2]); span=2.1*r/KM; y0=int(max(0,(.5-(la+span)/np.pi)*H)); y1=int(min(H,(.5-(la-span)/np.pi)*H+2)); sub=d[y0:y1]; x=np.arccos(np.clip(sub@v,-1,1))*KM/r; m=x<2.1
        if not m.any(): continue
        q=x[m]; bowl=np.where(q<1,-1+1.12*q**2.4,.12*np.exp(-(q-1)*3.2)); mid=.26*np.exp(-(q/.16)**2)*(r>16); b=h[y0:y1]; b[m]=b[m]*np.where(q<.95,.55+.45*q,1)+dep*(bowl*np.where(q<1,1,1)+mid)*(1 if r<100 else .7)
        f=fresh[y0:y1]; f[m]=np.maximum(f[m],np.exp(-q*1.5)*(1 if r>9 and rng.random()<.10 else 0))
    a=np.arccos(np.clip(d@ll(-10.5,316),-1,1))*KM; h=np.maximum(h,h*0+(4.6*np.clip(1-a/10.5,0,1)**.8-1)*(a<10.5)-9*(a>=10.5)); return h,fresh
d=dirs(2048,1024); h,_=shape(d); lo,hi=np.percentile(h,.01),h.max(); print('km',lo,hi,h.min())
e=(np.clip((h-lo)/(hi-lo),0,1)*65000).astype(np.uint16)&0xfff0; Image.fromarray(np.stack([e>>8,e&255,e*0],-1).astype(np.uint8)).save('assets/ceres_elev.png')
d=dirs(4096,2048); h,fr=shape(d); gy,gx=np.gradient(h); n=noise(d,2.4,5,.55,2); m=noise(d,22,4,.6,3); c=.30+.16*(n-.5)*2+.16*(m-.5)+.05*np.clip(h,-3,3)/3+.16*fr
c=c[...,None]*np.array([1.0,.985,.955])
def spot(la,lo,km,k,p=2.): 
    a=np.arccos(np.clip(d@ll(la,lo),-1,1))*KM; j=noise(d,60,4,.6,4); return np.clip(np.exp(-(a/km)**p)*1.5*(.35+1.3*j)*k,0,1)
s=spot(19.9,239.4,6,1.2)+spot(20.3,242.3,8,.9)+spot(19.0,241.4,4,.6)+spot(-10.5,316,5,.35); 
for _ in range(60): v=rng.normal(size=3); v/=np.linalg.norm(v); s=s+spot(np.degrees(np.arcsin(v[2])),np.degrees(np.arctan2(v[1],v[0])),1.2+2.4*rng.random(),.5+.4*rng.random())
s=np.clip(s,0,1)[...,None]; c=c*(1-s)+s*np.array([1.0,.99,.96]); im=Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)); im.save('assets/ceres_color.webp',quality=80)
im.resize((1400,700)).save('/tmp/ceres.png')
