await ef("__ef.warm.then(()=>1)"); await steps(3)
H="""(()=>{const r=__ef.renderer,g=r.getContext(),P=__ef.Post,px=new Float32Array(4),cam=__ef.camera;const sync=()=>g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);
const t=()=>{const D=[];for(let i=0;i<9;i++){r.setRenderTarget(P.scene);r.autoClear=false;r.clear();sync();const a=performance.now();r.render(__ef.front,cam);sync();D.push(performance.now()-a)}D.sort((a,b)=>a-b);r.autoClear=true;return D[4]};
__ef.render();const all=t(),o=[];const go=(p,d)=>{for(const c of p.children){if(!c.visible)continue;c.visible=false;const x=all-t();c.visible=true;if(x>0.8){o.push(['-'.repeat(d)+(c.name||c.type).slice(0,18)+' '+(c.material?c.material.type.slice(0,8)+(c.material.transparent?' T':'')+' '+(c.geometry.index?c.geometry.index.count/3:c.geometry.attributes.position.count)+'x'+(c.geometry.instanceCount||c.count||1):''),Math.round(x*10)/10]);if(d<4)go(c,d+1)}}};go(__ef.front,0);return JSON.stringify([Math.round(all*10)/10,o])})()"""
await ef("(__ef.place(40.7,-74,30),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(3,0.001); print('air',await ef(H))
await ef("(__ef.place(40.7,-74,900),1)"); await steps(3,0.001); print('orbit',await ef(H))
await ef("(__ef.setMode('strike'),1)"); await steps(4); print('strike',await ef(H))
