# the first hit on an untouched world changes its ground from the short shader to the full one: no program may be built then, and no
# frame may be out of line
await ef("__ef.warm.then(()=>1)"); await steps(3)
await ef("(__ef.setMode('strike'),1)"); await steps(20,1/30); await ef("__ef.settle()")
F="(()=>{const g=__ef.renderer.getContext(),px=new Uint8Array(4),a=performance.now();__ef.step(1,1/30);__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);return [Math.round(performance.now()-a),__ef.renderer.info.programs.length,__ef.here().ground.pristine?1:0]})()"
b=[await ef(F) for _ in range(6)]; print('before',b)
await ef("(__ef.fire('asteroid'),1)"); r=[await ef(F) for _ in range(110)]
i=next((k for k,x in enumerate(r) if not x[2]),None); print('full shader from frame',i,r[max(0,i-3):i+6] if i is not None else r[-3:]); print('programs',b[-1][1],'->',r[-1][1],'worst frame',max(x[0] for x in r))
