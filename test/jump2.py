# the jump, frame by frame, to Neptune from outside, then to Mars from the cockpit
await steps(3); await ef("__ef.place(30,-60,300);__ef.go('jump',__ef.WORLDS[8])")
async def upto(p,t,n):
    for k in range(200):
        await steps(1,1/30)
        if await ef(f"__ef.Jump.phase=='{p}'&&__ef.Jump.t>={t}"): break
    await shot(n)
await upto('charge',1.6,'q0'); await upto('charge',2.45,'q1'); await upto('tunnel',.35,'q2'); await upto('tunnel',1.6,'q3'); await upto('tunnel',4.8,'q4'); await upto('out',.7,'q5'); await upto('out',1.3,'q6')
await steps(60,1/30); await ef("document.getElementById('bView').click();__ef.go('jump',__ef.WORLDS[2])"); await upto('tunnel',3,'q7'); await upto('out',.9,'q8')
