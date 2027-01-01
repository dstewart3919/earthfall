# are the tiles of patch normals given back? free tiles and ground in use, from place to place
await steps(3); await ef("__ef.warm.then(()=>1)")
for i in range(8):
    await ef(f"(__ef.place({10+i*9},{20+i*30},{[1,30,400,5,2000,0.5,30000,2][i]}),__ef.Ship.landed=false,1)"); await steps(6); await ef("__ef.settle()"); await ef("(__ef.render(),1)")
    print(await ef("JSON.stringify([__ef.LandCache.Tiles.free.length,__ef.renderer.info.memory.geometries])"))
