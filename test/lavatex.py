# the four pictures of the lava's surface, to look at: /tmp/lt.png
import base64
from PIL import Image
await ef("__ef.warm.then(()=>1)"); await steps(3)
s=await ef("""(()=>{const V=__ef.WORLDS[0].Volcano,r=__ef.renderer;V.warm(r);const t=V.material.uniforms.tDet.value,gl=r.getContext(),h=r.properties.get(t).__webglTexture,f=gl.createFramebuffer(),out=[];gl.bindFramebuffer(gl.FRAMEBUFFER,f);
for(let l=0;l<4;l++){gl.framebufferTextureLayer(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,h,0,l);const p=new Uint8Array(512*512*4);gl.readPixels(0,0,512,512,gl.RGBA,gl.UNSIGNED_BYTE,p);let s='';for(let i=0;i<p.length;i+=8192)s+=String.fromCharCode(...p.subarray(i,i+8192));out.push(btoa(s))}
gl.bindFramebuffer(gl.FRAMEBUFFER,null);r.resetState();return out})()""")
im=Image.new('RGB',(2048,1024))
for l,b in enumerate(s):
    p=Image.frombytes('RGBA',(512,512),base64.b64decode(b)); r,g,_,_=p.split(); im.paste(Image.merge('RGB',(r,r,r)),(l*512,0)); im.paste(Image.merge('RGB',(g,g,g)),(l*512,512))
im.save('/tmp/lt.png')
