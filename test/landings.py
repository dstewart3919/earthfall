import json
await steps(2)
for i,lat,lon,alt in ((0,38,-60,300),(1,-10,60,2600),(2,0,-60,5000),(5,-12,-80,90000),(8,-8,-84,36000)):
    await ef(f"__ef.raise({i})"); await ef(f"__ef.place({lat},{lon},{alt},__ef.WORLDS[{i}]);__ef.Ship.heat=0;__ef.auto('return')"); hot=0; T=0; L=[]
    for k in range(400):
        await steps(20,0.05); T+=1; r=json.loads(await ef("JSON.stringify([__ef.Ship.alt,__ef.Ship.speed,__ef.Ship.landed,__ef.Ship.heat,(()=>{const S=__ef.Ship,w=S.at;return S.pos.clone().sub(w.C).normalize().angleTo(w.home)*w.R})()])"))
        if k%30==0: L.append('%d:%.0f/%.0f'%(T,r[0],r[4]))
        hot=max(hot,r[3])
        if i==5 and r[3]>.7 and not L[-1].startswith('hot'): await ef('__ef.settle()'); await shot('y1'); L.append('hot')
        if r[2]: break
    if i==5: await steps(4); await ef('__ef.settle()'); await shot('y2')
    print(i,'landed' if r[2] else 'NOT','after',T,'heat %.2f'%hot,' '.join(L[:16]))
