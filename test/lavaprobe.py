await steps(3); await ef("__ef.warm.then(()=>1)")
await ef("(async()=>{await __ef.raise(0);__ef.landfall(__ef.WORLDS[0],null);__ef.setMode('strike');return 1})()"); await steps(20)
await ef("(__ef.fire('asteroid'),1)")
for k in range(14):
    await ef("(()=>{for(let i=0;i<12;i++)__ef.step(1,1/30);return 1})()"); await ef("(__ef.render(),new Promise(r=>setTimeout(()=>r(1),300)))")
    print(await ef("(()=>{const W=__ef.WORLDS[0];return JSON.stringify([W.state.phase,W.state.t.toFixed(2),W.Lava.wins.map(w=>[w.ready,w.row,w.calm,w.still,w.src.length,+w.acc.toFixed(3),+w.fade.toFixed(2),+(W.state.t-w.last).toFixed(1)])])})()"))
