"""The comet's maps, second version (25 Dec): one big flat slab with a jagged rim, its crust broken into dark plates
with seams that glow gold, after the user's rock-smasher rocks. Writes the height, the colour and the seams' glow."""
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
rng=np.random.default_rng(71); A,B,C=1.5,1.05,0.5
def dirs(w,h):
    lo=((np.arange(w)+.5)/w-.5)*2*np.pi; la=(.5-(np.arange(h)+.5)/h)*np.pi; lo,la=np.meshgrid(lo,la); return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1)
NZ=[(rng.random((32,32,32)),rng.random(3)*32) for i in range(12)]
def noise(d,f,o,g=.5,k=0):
    s=0;a=1;t=0
    for i in range(o):
        c,off=NZ[(k+i)%12]; p=(d*f*2**i+off)%32; s=s+a*map_coordinates(c,p.reshape(-1,3).T,order=1,mode='grid-wrap').reshape(d.shape[:2]); t+=a; a*=g
    return s/t
seeds=rng.normal(size=(340,3)); seeds/=np.linalg.norm(seeds,axis=1)[:,None]; off=rng.random(340)
def plates(d):
    q=d+0.05*np.stack([noise(d,5,3,k=1)-.5,noise(d,5,3,k=4)-.5,noise(d,5,3,k=7)-.5],-1); q/=np.linalg.norm(q,axis=-1)[...,None]; f=q.reshape(-1,3); a1=np.empty(len(f)); a2=np.empty(len(f)); idx=np.empty(len(f),int)
    for i in range(0,len(f),200000):
        dp=f[i:i+200000]@seeds.T; j=np.argpartition(-dp,2,axis=1)[:,:2]; v=np.take_along_axis(dp,j,1); sw=v[:,0]<v[:,1]; v[sw]=v[sw][:,::-1]; j[sw]=j[sw][:,::-1]; a1[i:i+200000]=np.arccos(np.clip(v[:,0],-1,1)); a2[i:i+200000]=np.arccos(np.clip(v[:,1],-1,1)); idx[i:i+200000]=j[:,0]
    sh=d.shape[:2]; return a1.reshape(sh),a2.reshape(sh),idx.reshape(sh)
def build(w,h):
    d=dirs(w,h); r=1/np.sqrt((d[...,0]/A)**2+(d[...,1]/B)**2+(d[...,2]/C)**2); rim=1-np.abs(d[...,2]); n=noise(d,2.0,4); rid=1-np.abs(noise(d,4.5,3,k=3)*2-1)
    r=r*(1+0.16*(n-.5)+0.14*rid*rid*rim*rim); a1,a2,idx=plates(d); edge=a2-a1; crack=np.clip(1-edge/0.016,0,1); crack=crack*crack*(3-2*crack); ring=np.sin(a1*95+off[idx]*6); return d,r,crack,ring,off[idx]
d,r,crack,ring,po=build(1024,512); r=r*(1+0.035*(po-.5)-0.045*crack+0.004*ring); lo,hi=r.min(),r.max(); print('radius',lo,hi,'span',hi/lo-1)
e=((r-lo)/(hi-lo)*65000).astype(np.uint16); Image.fromarray(np.stack([e>>8,e&255,e*0],-1).astype(np.uint8)).save('assets/comet_elev.png')
d,r,crack,ring,po=build(2048,1024); n=noise(d,3,5,.6,k=2); m=noise(d,11,4,.6,k=5); sheen=np.clip((n-.52)*5,0,1)
c=(0.030+0.035*m+0.012*ring+0.02*po)[...,None]*np.array([1.0,1.0,1.05])+sheen[...,None]*np.array([0.015,0.04,0.10])*(0.5+m[...,None]); hot=np.clip((noise(d,2.6,3,k=8)-.42)*4,0,1)
c=c*(1-crack[...,None])+crack[...,None]*np.array([0.55,0.30,0.07])*(0.5+0.5*hot[...,None]); Image.fromarray((np.clip(c,0,1)**(1/2.2)*255).astype(np.uint8)).save('assets/comet_color.webp',quality=86)
g=crack**1.5*(0.25+0.75*hot); Image.fromarray((np.clip(g,0,1)*255).astype(np.uint8)).save('assets/comet_glow.webp',quality=84)
