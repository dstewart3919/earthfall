# is the ship inside the part of the picture that gets edge smoothing?
await steps(3); await ef("__ef.warm.then(()=>1)")
await ef("(__ef.place(40,-60,30),__ef.Ship.landed=false,1)"); await steps(20)
print(await ef("JSON.stringify([__ef.Ship.box(__ef.camera),__ef.Post.lit.width,__ef.Post.lit.height,__ef.renderer.getPixelRatio()])"))
