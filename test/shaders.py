# every shader the game builds, in one file, to compare two versions: OUT=/tmp/a.json, then tools or diff. Spaces do not count
import json, os
await pg.add_init_script("{window.__sh=new Set();const P=WebGL2RenderingContext.prototype,f=P.shaderSource;P.shaderSource=function(s,t){window.__sh.add(t.replace(/\\s+/g,''));return f.call(this,s,t)}}")
await pg.reload(); await pg.wait_for_function("window.__ef&&window.__ef.warm",timeout=120000); await ef("__ef.warm.then(()=>1)"); await steps(3)
await ef("__ef.render()")
async def go(k):
    try: await ef(k)
    except Exception as e: print('!',k[:70],str(e)[:160])
async def walk(n,dt=0):
    for i in range(n):
        try: await steps(1,1/30)
        except Exception as e: print("! step",str(e)[:120]); return
N=await ef("__ef.WORLDS.length")
for i in range(N):
    await go(f"__ef.WORLDS[{i}].raise()"); await go(f"(__ef.landfall(__ef.WORLDS[{i}],null),1)"); await walk(2,1/30); await go("(__ef.render(),1)")
    if i in (0,1,2,5): await go("(__ef.setMode('strike'),1)"); await walk(2,1/30); await go("(__ef.render(),1)"); await go("(__ef.setMode('flight'),1)")
    if i in (0,5): await go(f"(__ef.fire('asteroid'),1)"); await walk(60,1/30); await go("(__ef.render(),1)")
    print(i,await ef("__ef.here().name"),await ef("__sh.size"))
await go("(__ef.landfall(__ef.WORLDS[10],null),1)"); await go("(__ef.setMode('strike'),1)"); await walk(3); await go("__ef.Star.debug.end()")
for t in range(9): await walk(150,1/30); await go("(__ef.render(),1)")
await go("(__ef.setMode('flight'),__ef.openMap(),1)"); await walk(3); await go("(__ef.render(),1)")
json.dump(sorted(await ef("[...__sh]")),open(os.environ.get('OUT','/tmp/shaders.json'),'w')); print('shaders',await ef("__sh.size"))
