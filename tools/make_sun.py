"""The sun's surface patterns, made from nothing and seamless: three grey squares one above the other in one picture.
 1 granules: tops of boiling cells, bright, with dark lanes between   2 fibrils: fine threads drawn along a swirling field   3 network: large soft cells"""
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.spatial import cKDTree
N=1024; rng=np.random.default_rng(5); Y,X=np.mgrid[0:N,0:N].astype(np.float32)
def fbm(f,o,g=.55):
    s=0;a=1.;t=0
    for i in range(o):
        n=f*2**i; c=rng.random((n,n)); s=s+a*map_coordinates(c,[Y*n/N,X*n/N],order=3,mode='grid-wrap'); t+=a; a*=g
    return s/t
def eq(a,lo=.0,hi=1.):
    r=np.argsort(np.argsort(a.ravel(),kind='stable'),kind='stable').reshape(a.shape)/a.size; return lo+(hi-lo)*r
def cells(n,jit,warp,wf):
    g=(np.stack(np.mgrid[0:n,0:n],-1).reshape(-1,2)+.5+(rng.random((n*n,2))-.5)*jit)*N/n; P=np.concatenate([g+[a*N,b*N] for a in(-1,0,1) for b in(-1,0,1)]); w=np.tile(rng.random(n*n),9)
    wx=(fbm(wf,3)-.5)*warp*N/n; wy=(fbm(wf,3)-.5)*warp*N/n; q=np.stack([Y+wy,X+wx],-1).reshape(-1,2); d,i=cKDTree(P).query(q,k=3,workers=-1); d=d.reshape(N,N,3)/(N/n); return d,w[i.reshape(N,N,3)[...,0]],g
d,w,_=cells(17,.95,.42,40); e=(d[...,1]-d[...,0]); lane=np.clip(e/.30,0,1); lane=lane*lane*(3-2*lane)
sub=fbm(40,4,.6); crack=np.abs(fbm(26,3)*2-1); top=.62+.26*w+.55*(sub-.5)-.22*np.clip(1-crack/.10,0,1)*np.clip(e/.5,0,1)+.16*np.exp(-((e-.26)/.12)**2)-.18*np.exp(-(d[...,0]/.16)**2)*(w>.6)
gran=np.clip(gaussian_filter(lane*top+.05*(sub-.5),.8,mode='wrap'),0,1); gran=np.clip((gran-gran.min())/(np.percentile(gran,99.7)-gran.min()),0,1)
th=2*np.pi*1.5*fbm(3,3,.42); vx,vy=np.cos(th),np.sin(th)
def lic(src,n):
    s=src.copy(); 
    for sg in(1,-1):
        px,py=X.copy(),Y.copy()
        for k in range(n):
            ax=map_coordinates(vx,[py,px],order=1,mode='grid-wrap'); ay=map_coordinates(vy,[py,px],order=1,mode='grid-wrap'); l=np.hypot(ax,ay)+1e-6; px+=sg*ax/l; py+=sg*ay/l; s+=map_coordinates(src,[py,px],order=1,mode='grid-wrap')*(1-k/n)
    return s
n1=gaussian_filter(rng.random((N,N)),1.0,mode='wrap'); n2=gaussian_filter(rng.random((N,N)),3.2,mode='wrap'); f=eq(lic(n1,26)); f2=eq(lic(n2,46)); fib=eq(.45*f+.55*f2+.5*fbm(7,4))
d,w,_=cells(6,.9,.9,12); e=d[...,1]-d[...,0]; net=np.exp(-(e/.20)**2)*(fbm(26,4).clip(0)**1.5)*1.3+.8*fbm(6,6,.68); net=eq(net)
Image.fromarray((np.concatenate([gran,fib,net])*255).clip(0,255).astype(np.uint8)).save('assets/sun_skin.webp',quality=86,method=6)
Image.fromarray((np.concatenate([gran,fib,net],1)*255).clip(0,255).astype(np.uint8)).resize((1536,512)).save('shots/skin.jpg')
