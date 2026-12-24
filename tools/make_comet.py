"""The comet's maps, made from nothing: two lobes grown together (like 67P), dark crust, bright ice in the neck and in patches."""
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
W,H=1024,512; rng=np.random.default_rng(67)
def dirs(w,h):
    lo=((np.arange(w)+.5)/w-.5)*2*np.pi; la=(.5-(np.arange(h)+.5)/h)*np.pi; lo,la=np.meshgrid(lo,la); return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1)
def noise(d,f,o,g=.5):
    s=0;a=1;t=0
    for i in range(o):
        n=32; c=rng.random((n,n,n)); p=(d*f*2**i+rng.random(3)*n)%n; s=s+a*map_coordinates(c,p.reshape(-1,3).T,order=1,mode='grid-wrap').reshape(d.shape[:2]); t+=a; a*=g
    return s/t
def lobe(d,c,r):
    b=d@np.array(c); return b+np.sqrt(np.maximum(b*b-np.dot(c,c)+r*r,0))
def shape(d):
    a=lobe(d,(-.45,.05,0),1.15); b=lobe(d,(.72,.1,.12),.85); k=14; return np.log(np.exp(a*k)+np.exp(b*k))/k
d=dirs(W,H); r=shape(d); r=r*(1+.10*(noise(d,2.2,4)-.5)); lo,hi=r.min(),r.max(); print('radius',lo,hi,'span',hi/lo-1)
e=((r-lo)/(hi-lo)*65000).astype(np.uint16); Image.fromarray(np.stack([e>>8,e&255,e*0],-1).astype(np.uint8)).save('assets/comet_elev.png')
d=dirs(2048,1024); r=shape(d); n=noise(d,3,6,.6); m=noise(d,9,5,.6); neck=1-np.clip((r/lo-1.0)/.22,0,1); ice=np.clip((neck*.50+n*1.1+m*.8-1.14)*7,0,1)
c=(.10+.26*n+.30*(m-.5))[...,None]*np.array([1.0,.98,.95]); c=c*(1-ice[...,None])+ice[...,None]*np.array([.80,.88,.95])*(.75+.4*m[...,None]); Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save('assets/comet_color.webp',quality=82)
