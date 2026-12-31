# every 'as it was' switch on at once (src/engine/settings.js): does it start, and which way does each part say it is
S={'air':'sum','clouds':'many','collapse':'scale','flight':'old','glare':'round','ground':'all','hole':'steps','infall':'old','map':'plain','pace':'old','plunge':'off','prime':'always','skip':'off','sun':'plain','lens':'dirty','fields':'on','sky':'big','mute':'1','sharp':'off','strike':'old'}
import os
P=os.environ.get('P','s_')
for k,v in S.items(): await pg.evaluate("([k,v])=>localStorage.setItem('space-engine-'+k,v)",[k,v])
await pg.reload(); await pg.wait_for_function("window.__ef&&window.__ef.warm",timeout=120000); await ef("__ef.warm.then(()=>1)"); await steps(3)
print(await ef("JSON.stringify(Object.fromEntries(['groundAll','glareRound','flightOld','paceOld','primeAlways','sharp','fields','dirty','big'].map(k=>[k,__ef.state[k]])))"))
async def v(n): await ef("(__ef.state.t=100,1)"); await steps(1,0.0001); await shot(P+n)
await ef("(__ef.place(46,8,30),1)"); await steps(2,0.001); await ef("__ef.settle()"); await v('ground')
for i,n in ((10,'sun'),(24,'hole')):
    await ef(f"__ef.raise({i}).catch(()=>1)"); await ef(f"(__ef.landfall(__ef.WORLDS[{i}],null),1)"); await steps(3,0.001); await v(n)
await ef("(__ef.landfall(__ef.WORLDS[0],null),__ef.openMap(),1)"); await steps(3,0.001); await v('map')
await ef("document.getElementById('mapClose')?.click()")
print('done')
