"""The grain that hides the steps of a march (src/picture/grain.js): 16 pictures of 64 by 64, spread evenly over each picture
and, at every point, over the 16 frames. Spatiotemporal blue noise (Wolfe, Morrical, Akenine-Moller, Ramamoorthi 2022), by void
and cluster: two places compete when they are in the same picture, or are the same point in another. Writes assets/grain.bin: 65,536 bytes."""
import numpy as np, sys
N,F=64,16; rng=np.random.default_rng(7); SS,ST=1.9,1.9
d=np.minimum(np.arange(N),N-np.arange(N)); gx=np.exp(-(d[:,None]**2+d[None,:]**2)/(2*SS*SS)); z=np.minimum(np.arange(F),F-np.arange(F)); gt=np.exp(-z**2/(2*ST*ST))
E=np.zeros((F,N,N))
def put(k,y,x,s):
    E[k]+=s*np.roll(np.roll(gx,y,0),x,1)
    a=s*np.roll(gt,k); a[k]=0; E[:,y,x]+=a
on=np.zeros((F,N,N),bool); M=F*N*N; n0=M//10
for i in rng.choice(M,n0,replace=False):
    p=np.unravel_index(i,on.shape); on[p]=True; put(*p,1)
while True: # settle the first tenth: the tightest goes to the widest gap until they are the same
    a=np.unravel_index(np.argmax(np.where(on,E,-1)),on.shape); on[a]=False; put(*a,-1)
    b=np.unravel_index(np.argmin(np.where(on,1e9,E)),on.shape); on[b]=True; put(*b,1)
    if a==b: break
rank=np.zeros(on.shape,int); keep=(on.copy(),E.copy())
for r in range(n0-1,-1,-1):
    a=np.unravel_index(np.argmax(np.where(on,E,-1)),on.shape); on[a]=False; put(*a,-1); rank[a]=r
on,E2=keep; E[:]=E2
for r in range(n0,M):
    b=np.unravel_index(np.argmin(np.where(on,1e9,E)),on.shape); on[b]=True; put(*b,1); rank[b]=r
v=(rank*256//M).astype(np.uint8)
v.reshape(4,4,N,N).transpose(0,2,1,3).reshape(4*N,4*N).tofile(sys.argv[1])
s=v.astype(float)/256-.5; P=np.abs(np.fft.fft2(s[0]))**2; T=(np.abs(np.fft.fft(s,axis=0))**2).mean((1,2)); print('low against high, over the picture',P[1:5,1:5].mean()/P[28:36,28:36].mean(),'over time',T[1:3].mean()/T[7:9].mean())
