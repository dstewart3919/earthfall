"""The nebula, made from nothing: 128 x 128 x 128 cells of gas and dust round a hollow blown open by young stars, with pillars pointing at them.
Three numbers a cell, baked as grey slices in one picture each: how much gas, how much starlight reaches it (worked out through the gas, so pillars cast shadows), and the glow of hot gas.
Prints the places of the bright young stars, which src/nebula.js uses."""
import numpy as np, sys
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter, zoom
N=128; rng=np.random.default_rng(11); ax=(np.arange(N)+.5)/N*2-1; Z,Y,X=np.meshgrid(ax,ax,ax,indexing='ij'); P=np.stack([X,Y,Z],-1).astype(np.float32)
def noise(p,f,o,g=.5,ridge=False):
    s=0;a=1.;t=0
    for i in range(o):
        n=24; c=rng.random((n,n,n)).astype(np.float32); q=(p*f*2**i*.5+rng.random(3)*n)%n; v=map_coordinates(c,np.moveaxis(q,-1,0),order=1,mode='grid-wrap'); v=v*v*(3-2*v)
        if ridge: v=1-np.abs(v*2-1)
        s=s+a*v; t+=a; a*=g
    return s/t
st=np.array([[0.02,0.05,0.02],[0.09,-0.03,0.06],[-0.06,0.00,-0.05],[0.04,0.11,-0.04],[-0.10,0.08,0.05],[0.33,-0.30,0.18],[-0.36,0.22,-0.24]]); lum=np.array([1.,.55,.5,.4,.35,.30,.28])
w=np.stack([noise(P,1.9,4,.6) for _ in range(3)],-1)-.5; q=P+w*.62
r=np.linalg.norm(P,axis=-1); rw=np.linalg.norm(P+w*.42,axis=-1)
base=noise(q,2.2,5,.55); fil=noise(q,3.0,4,.55,True)
d=np.clip(base*1.9+fil*1.05-1.52,0,1)*2.2
hollow=1/(1+np.exp(-(rw-.34)/.035)); d*=hollow; shell=np.exp(-((rw-.42)/.09)**2); d+=shell*np.clip(fil*1.5-.72,0,1)*1.0
# pillars: tall fingers of dust left standing in the wind from the stars, thick at the foot, with a dense head
rngp=np.random.default_rng(3); dirs=[(-.55,-.50,-.62),(-.40,-.62,-.60),(-.66,-.36,-.60),(.75,.30,-.45),(.10,.85,.42),(-.2,-.35,.9)]
det=noise(P,7,4,.6)
for k,dv in enumerate(dirs):
    u=np.array(dv)/np.linalg.norm(dv); al=P@u; side=P-al[...,None]*u; bend=np.stack([np.sin(al*9+k),np.cos(al*7+k*2),np.sin(al*8+k*3)],-1)*.025; rr=np.linalg.norm(side+bend+w*.10,axis=-1); top=.24+.05*(k%3); wd=.030+.13*np.clip(al-top,0,1)**1.1+.012*np.exp(-((al-top-.03)/.03)**2)
    f=np.clip((wd-rr+(det-.5)*.16)/.026,0,1)*np.clip((al-top)/.02,0,1)*np.clip((1.0-al)/.3,0,1); d=np.maximum(d,f*2.3)
edge=np.clip((1.0-(r+(noise(P,2.4,3)-.5)*.5))/.38,0,1); edge=edge*edge*(3-2*edge); box=np.clip((1-np.max(np.abs(P),-1))/.10,0,1); d=np.clip(d*edge*box,0,2.6)
# starlight through the gas
M=64; dl=zoom(d,M/N,order=1); a2=(np.arange(M)+.5)/M*2-1; z2,y2,x2=np.meshgrid(a2,a2,a2,indexing='ij'); p2=np.stack([x2,y2,z2],-1).astype(np.float32); L=np.zeros((M,)*3,np.float32); S=np.zeros_like(L); smooth=gaussian_filter(dl,.5)
for s,l in zip(st,lum):
    v=p2-s; dist=np.linalg.norm(v,axis=-1); od=np.zeros_like(L); K=44
    for i in range(K): t=(i+.5)/K; c=((s+v*t)+1)/2*M-.5; od+=map_coordinates(smooth,[c[...,2],c[...,1],c[...,0]],order=1,mode='constant')
    od*=dist/K; tr=np.exp(-od*8.5); L+=l*tr/(dist**2*7+.10); S+=l*np.exp(-od*2.6)/(dist*3+.5)
Lb=zoom(L+S*.10,N/M,order=1); glow=np.clip(1.25*np.exp(-(rw/.40)**4)*(.35+.9*noise(q,3.4,4))+shell*.5,0,1)*edge*box
print('L',np.percentile(Lb,[50,90,99,100])); lit=np.clip(Lb/(Lb+1.6),0,1); den=np.clip(d/2.6,0,1)**.6
def sheet(v):
    s=(np.clip(v,0,1)*255).astype(np.uint8); return np.concatenate([np.concatenate([s[r*12+c] if r*12+c<N else np.zeros((N,N),np.uint8) for c in range(12)],1) for r in range(11)],0)
im=np.concatenate([sheet(den),sheet(lit),sheet(glow)],0); Image.fromarray(im).save('assets/nebula.webp',quality=82,method=6)
Image.fromarray(np.concatenate([(np.clip(np.max(den[k:k+4],0),0,1)*255).astype(np.uint8) for k in (30,60,90)]+[(lit[64]*255).astype(np.uint8),(glow[64]*255).astype(np.uint8)],1)).resize((1600,320)).save('shots/neb_slices.jpg'); print(im.shape,'cover',(den>.1).mean())
