# the skies: every world and deep place as a jump leaves you there, and strike view, for comparing two builds (P: prefix)
import os
P=os.environ.get('P','n_'); await steps(3); await ef("__ef.warm.then(()=>1)")
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
R="await ef('(()=>{let q=7;Math.random=()=>{q=(q*1664525+1013904223)%4294967296;return q/4294967296};__ef.state.t=100;return 1})()')"
n=await ef("__ef.WORLDS.length")
for i in range(n):
    try:
        if not await ef(f"!!__ef.WORLDS[{i}].far"): await ef(f"__ef.raise({i})")
        await ef("(()=>{let q=7;Math.random=()=>{q=(q*1664525+1013904223)%4294967296;return q/4294967296};__ef.state.t=100;return 1})()")
        await ef(f"(__ef.Ship.arrive(__ef.WORLDS[{i}],null),1)"); await steps(3,0.0001); await ef("__ef.settle()"); await steps(2,0.0001); await ef("(__ef.state.t=100,1)"); await steps(1,0.00001); await shot(f"{P}{i}"); print(i,await ef(f"__ef.WORLDS[{i}].name"))
    except Exception as e: print(i,'!',str(e)[:90])
for i in (0,1,6,9,10):
    await ef(f"(__ef.landfall(__ef.WORLDS[{i}],null),__ef.setMode('strike'),1)"); await steps(12,1/30); await ef("__ef.settle()"); await ef("(__ef.state.t=100,1)"); await steps(1,0.00001); await shot(f"{P}s{i}")
