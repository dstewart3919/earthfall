"""The comet's maps, third version (27 Dec): a flat, angular slab, cut by planes like the user's rock-smasher boulders. Its crust is
broken into blocks of even size all over (the second version spaced them by direction, so they looked crowded in the middle of the
flat sides and the slab looked dished), with deep dark gaps and gold only at the bottom of them.
Writes comet_elev.png (shape), comet_color.webp, comet_glow.webp (red: light in the gaps, green: the blocks' own relief, blue: open sky)."""
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.spatial import cKDTree
rng=np.random.default_rng(23); A,B,C=1.62,1.10,0.56; W,H=2048,1024
lo=((np.arange(W)+.5)/W-.5)*2*np.pi; la=(.5-(np.arange(H)+.5)/H)*np.pi; lo,la=np.meshgrid(lo,la); D=np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],-1)
NZ=[(rng.random((32,32,32)),rng.random(3)*32) for i in range(12)]
def noise(p,f,o,g=.5,k=0):
    s=0;a=1;t=0
    for i in range(o):
        c,off=NZ[(k+i)%12]; q=(p*f*2**i+off)%32; s=s+a*map_coordinates(c,q.reshape(-1,3).T,order=1,mode='grid-wrap').reshape(p.shape[:-1]); t+=a; a*=g
    return s/t
# --- the body: planes laid against a flat ellipsoid
n0=np.stack([rng.normal(size=30),rng.normal(size=30),rng.normal(size=30)],1); n0/=np.linalg.norm(n0,axis=1)[:,None]
pt=n0*np.array([A,B,C]); nn=n0/np.array([A,B,C]); nn/=np.linalg.norm(nn,axis=1)[:,None]; off=(pt*nn).sum(1)*rng.uniform(.74,1.0,30)
nn=np.vstack([nn,[[0.06,0.02,1],[-.05,.06,-1]]]); nn/=np.linalg.norm(nn,axis=1)[:,None]; off=np.append(off,[C*.93,C*.95])
def body(d):
    inv=np.clip(d@nn.T/off,1e-3,None); k=70.0; m=inv.max(-1); return 1/(m+np.log(np.exp((inv-m[...,None])*k).sum(-1))/k*0.55)
r0=body(D); P=D*r0[...,None]
r0=r0*(1+0.12*(noise(P,1.6,3)-.5)); P=D*r0[...,None]
# v97, jagged: the body is broken into big shards, each pushed in or out and leaning its own way, so the outline is all steps, points and notches
def shards(P,n,seed,push,lean,sharp):
    g=np.random.default_rng(seed); c=g.normal(size=(n*6,3)); c/=np.linalg.norm(c,axis=1)[:,None]; q=c*body(c)[:,None]; keep=[]
    for x in q:
        if not keep or ((np.array(keep)-x)**2).sum(1).min()>(3.0/np.sqrt(n))**2*.55: keep.append(x)
    S=np.array(keep[:n]); _,i=cKDTree(S*[1,1,1.5]).query((P*[1,1,1.5]).reshape(-1,3),workers=-1); i=i.reshape(H,W); d=P-S[i]; out=(g.random(len(S))**1.5*2-.75)*push
    f=np.stack([(d*(v:=g.normal(size=(len(S),3)))[i]).sum(-1)*lean for _ in range(3)],-1).min(-1)      # three planes to a shard: a broken point, not a dome
    return out[i]+np.clip(f,-sharp,sharp)
rimK=np.clip(r0/1.25,.35,1.05)      # by how far out it stands, or the flat sides would be all cliffs seen end on
r0=r0+rimK*(shards(P,40,31,.19,.42,.24)+shards(P,170,32,.040,.36,.09)); P=D*r0[...,None]
rid=1-np.abs(noise(P,3.2,4,.55,k=3)*2-1); r0=r0+.05*rimK*(rid**3-.3); P=D*r0[...,None]
# --- blocks: seeds spread evenly over the surface itself
def seeds(n,seed):
    g=np.random.default_rng(seed); c=g.normal(size=(60000,3)); c/=np.linalg.norm(c,axis=1)[:,None]; r=body(c); q=c*r[:,None]; w=r**3; w/=w.max(); q=q[g.random(len(q))<w]; out=[]; h=np.sqrt(4*np.pi*1.2/n)*0.72; t=np.empty((0,3))
    for p in q:
        if len(out)==0 or ((np.array(out)-p)**2).sum(1).min()>h*h: out.append(p)
        if len(out)>=n: break
    return np.array(out)
wob=np.stack([noise(P,4.5,3,k=1)-.5,noise(P,4.5,3,k=4)-.5,noise(P,4.5,3,k=7)-.5],-1)
def cells(S,warp):
    q=P+wob*warp; dd,ii=cKDTree(S).query(q.reshape(-1,3),k=2,workers=-1); s=np.linalg.norm(S[ii[:,0]]-S[ii[:,1]],axis=1)+1e-6; e=(dd[:,1]**2-dd[:,0]**2)/(2*s); return e.reshape(H,W),dd[:,0].reshape(H,W),ii[:,0].reshape(H,W)
S1=seeds(330,5); S2=seeds(2600,6); e1,f1,i1=cells(S1,0.035); e2,f2,i2=cells(S2,0.02); print('blocks',len(S1),len(S2))
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
wide=0.009+0.015*sm(.35,.7,noise(P,1.7,2,k=3)); g1=1-sm(0.0,1.0,e1/wide)                       # the gaps between blocks
lift=rng.random(len(S1))[i1]; tilt=(P*rng.normal(size=(len(S1),3))[i1]).sum(-1); gt=np.random.default_rng(77); tilt=np.stack([((P-S1[i1])*gt.normal(size=(len(S1),3))[i1]).sum(-1) for _ in range(3)],-1).min(-1)
some=sm(.45,.6,noise(P,2.3,3,k=6)); g2=(1-sm(0.0,1.0,e2/0.006))*some                                 # finer breaks, in places
edge=1-sm(0,.055,e1); rings=np.sin(f1*150+rng.random(len(S1))[i1]*6.28+3*noise(P,5,2,k=9)); rough=noise(P,14,4,.6,k=2)
rel=rimK*(0.045*(lift-.5)+np.clip(tilt*.42,-.06,.04))-0.045*g1-0.016*g2+0.0007*rings*(1-g1)+0.016*(rough-.5)
r=r0+rel; print('below .37:',(r<.37).mean()); r=gaussian_filter(np.maximum(r,.37),1.0,mode=['nearest','wrap']); lo_,hi_=r.min(),r.max(); print('radius',lo_,hi_,'span km',(hi_/lo_-1)*6371/1.0)
e=((r-lo_)/(hi_-lo_)*65000).astype(np.uint16); Image.fromarray(np.stack([e>>8,e&255,e*0],-1).astype(np.uint8)).save('assets/comet_elev.png')
# --- colour: near black stone with a cold sheen, rust and bronze towards the gaps
m=noise(P,9,4,.6,k=5); sheen=sm(.52,.74,noise(P,2.6,4,.6,k=8)); tone=rng.random(len(S1))[i1]
c=(0.050+0.040*m+0.030*(tone-.5)+0.005*rings)[...,None]*np.array([1.0,.99,1.02])+(sheen*(0.3+m))[...,None]*np.array([0.020,0.042,0.085])
rust=sm(.045,0.0,e1)if 0 else (1-sm(wide*.7,wide*.7+.030,e1))*sm(.40,.62,noise(P,6,3,k=10)); c=c*(1-.7*rust[...,None])+rust[...,None]*np.array([0.30,0.145,0.035])*(.35+.8*m[...,None])
c*=(1-.85*g1-.4*g2)[...,None]; Image.fromarray((np.clip(c*1.5,0,1)**(1/2.2)*255).astype(np.uint8)).save('assets/comet_color.webp',quality=90)
core=1-sm(0.0,1.0,e1/(wide*.40)); hot=.12+.88*sm(.42,.70,noise(P,1.9,3,k=8)); glow=core*hot+0.35*(1-sm(0,1,e2/.0028))*some*hot
hd=np.clip(.5+rel*3.5,0,1); wrap=lambda a,s:gaussian_filter(a,s,mode=['nearest','wrap']); ao=np.clip(1-6*np.clip(wrap(rel,7)-rel,0,1)-.35*g1,0.05,1)
Image.fromarray((np.clip(np.stack([glow,hd,ao],-1),0,1)*255).astype(np.uint8)).save('assets/comet_glow.webp',quality=92)
