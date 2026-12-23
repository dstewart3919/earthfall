"""A fast dive from space to New York and a hit there: how long the page is held up, and how long ground is missing."""
import asyncio
await ef('__ef.warm.then(()=>1)'); await steps(3)
JS="""(async()=>{const W=__ef.WORLDS[0],g=W.ground,out=[];let worst=0,sum=0,n=0,behind=0,late=0;
 const home=W.home.clone();for(let i=0;i<260;i++){const h=Math.max(0.6,3000*Math.pow(1-i/220,3));const d=home.clone().add(new __ef.V3(0.12*Math.max(0,1-i/220),0.05*Math.max(0,1-i/220),0)).normalize();W.eye.copy(d).multiplyScalar(6371+Math.max(0,g.groundAt(d))+h);
  if(i===235)W.end.impactAt(home,12,0.0,6);const t=performance.now();g.update(5);const e=performance.now()-t;worst=Math.max(worst,e);sum+=e;n++;if(g.stats.building){behind=Math.max(behind,g.stats.building);late++}await new Promise(r=>setTimeout(r,12))}
 return `ground update: average ${(sum/n).toFixed(2)} ms, worst ${worst.toFixed(1)} ms, frames with patches still to come ${late}/260, most waiting ${behind}, patches ${g.stats.patches}`})()"""
print(await ef(JS))
