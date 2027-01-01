await steps(3); await ef("__ef.warm.then(()=>1)")
for h in (12,60,160,300,900,3000):
    await ef(f"(()=>{{__ef.place(50,-5,{h});__ef.Ship.landed=false;return 1}})()"); await steps(3); await ef("__ef.settle()"); await ef("__ef.render()")
    print(h,await ef("(()=>{const g=__ef.WORLDS[0].ground,U=g.U.uCell,o={};g.group.traverseVisible(m=>{if(m.isMesh&&m.onBeforeRender&&m.geometry.attributes.aMo){m.onBeforeRender();const k=U.value<2?'<2':U.value<4?'<4':U.value<8?'<8':U.value<16?'<16':'more';o[k]=(o[k]||0)+1}});return JSON.stringify(o)})()"))
