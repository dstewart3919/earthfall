T="(async()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4),a=[];for(let i=0;i<9;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[4])})()"
await steps(5); await ef("__ef.settle()"); print('ground',await ef(T)); await ef("__ef.setMode('strike')"); await steps(10); await ef("__ef.settle()"); print('orbit',await ef(T))
if await ef("!!__ef.WORLDS[0].end.slicer"):
    await ef("(()=>{const E=__ef.WORLDS[0],q=E.end.slicer,s=(x,y)=>{const t=Math.tan(__ef.camera.fov*Math.PI/360);return new __ef.V3(x*t*__ef.camera.aspect,y*t,-1).normalize().applyQuaternion(__ef.camera.quaternion)};return q.start(E.eye,s(-.2,-.7),s(.2,.7))})()"); await steps(150,1/30); await ef("__ef.settle()"); print('cut',await ef(T)); await ef("__ef.WORLDS[0].end.rebuild()")
await ef("__ef.look(__ef.WORLDS[10])"); await steps(20); print('sun',await ef(T))
if await ef("!!__ef.Star.pair"):
    await ef("__ef.WORLDS[10].end.Weapons.throwstar()&&0"); await steps(300,1/30); print('pair',await ef(T)); await steps(250,1/30); print('gold',await ef(T))
