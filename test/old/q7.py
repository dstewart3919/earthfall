exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
await strike(); await view('over',20,-100); await pick('asteroid'); await tap(); await run(11.5); await view('near',20,-100,'t0')
G="__ef.here().ground.U"
print(await ef("JSON.stringify(__ef.here().end.group.children.map(c=>[c.type,c.name,c.visible,c.children.length,c.material&&c.material.type,c.count||0]))"))
await ef("__ef.here().end.group.visible=false"); await shot('t1'); await ef("__ef.here().end.group.visible=true")
await ef(f"{G}.uFireOn.value=0"); await shot('t2')
await ef(f"{G}.uFireOn.value=0;{G}.uLvN.value=0"); await shot('t3')
await ef(f"__ef.here().ground.resetScars()"); await ef(f"{G}.uLvN.value=0;{G}.uFireOn.value=0;{G}.uWvN.value=0"); await shot('t4')
await ef(f"{G}.uLvN.value=0;{G}.uFireOn.value=0;__ef.here().state.atmoK=0"); await shot('t5')
