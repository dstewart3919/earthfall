import json, os, statistics
# LOOP=1: the real loop. From the start screen straight into a low flight; how long each frame takes, and what is built meanwhile
await pg.wait_for_function("window.__ef&&__ef.Ship&&document.getElementById('hud')&&!document.getElementById('hud').hidden",timeout=90000)
await pg.wait_for_timeout(int(os.environ.get('PARK','2500')))
await ef("""(()=>{window.G=[];let l=performance.now(),t0=l;const S=__ef.Ship;__ef.place(%s);S.landed=false;S.throttle=1;const f=()=>{const n=performance.now();const w=__ef.here().ground.stats;G.push([n-l,n-t0,__ef.renderer.info.programs.length,S.alt,S.speed,w.building]);l=n;S.throttle=1;if(S.alt>2.5)__ef.place(%s),S.landed=false;requestAnimationFrame(f)};requestAnimationFrame(f);return 1})()"""%((os.environ.get('AT','40.9,-74.3,0.5'),)*2))
await pg.wait_for_timeout(int(os.environ.get('SECS','60'))*1000)
G=json.loads(await ef("JSON.stringify(G)")); d=[g[0] for g in G]; m=statistics.median(d); N=len(d)
print('REAL frames',N,'middle %.0f ms'%m,'over 2x middle:',sum(x>2*m for x in d),'over 4x:',sum(x>4*m for x in d),'worst',[round(x) for x in sorted(d)[-8:]],'lost to them %.1f s'%(sum(x-m for x in d if x>2*m)/1000),'programs',G[0][2],'->',G[-1][2],'end alt %.2f v %.2f'%(G[-1][3],G[-1][4]))
