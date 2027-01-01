await steps(3); await ef("__ef.warm.then(()=>1)")
await ef("""(()=>{const W=__ef.WORLDS[0];__ef.place(46.6,6.6,1.0);__ef.Ship.landed=false;__ef.Ship.throttle=1;return 1})()"""); await steps(4); await ef("__ef.settle()")
r=await ef("""(async()=>{const K=__ef.WORLDS[0].ground.Kept,o=K.changed,M=new Map();let f=0;const out=[];K.changed=n=>{const k=n.level+':'+n.width.toFixed(2);out.push([f,k]);const id=n.level+'/'+n.face+'/'+n.a+'/'+n.b;M.set(id,(M.get(id)||0)+1);o(n)};
for(f=0;f<150;f++){__ef.step(1,1/30);__ef.render();await new Promise(r=>setTimeout(r,8))}
const L={};for(const [a,k] of out)L[k]=(L[k]||0)+1;return JSON.stringify([out.length,M.size,L,[...M.values()].sort((a,b)=>b-a).slice(0,5),out.slice(0,200).map(x=>x[0]).join(' ')])})()"""); print(r)
