# the real buttons and the real finger: draw a line on the Moon, throw a star at the sun
async def b(sel): await ef(f"document.querySelector('{sel}').click()")
await steps(3); await pg.wait_for_timeout(2500); await ef("__ef.setMode('strike')"); await steps(5); await b('[data-w=slice]'); await steps(2); print(await ef("[document.querySelector('[data-w=throwstar]').hidden,document.querySelector('[data-w=slice]').hidden,document.getElementById('tip').textContent]"))
await pg.mouse.move(60,350); await pg.mouse.down(); await pg.mouse.move(200,430,steps=4); await steps(1); await shot('t0'); await pg.mouse.move(340,470,steps=4); await pg.mouse.up(); await steps(20,1/30); await shot('t1'); print(await ef("__ef.state.phase")); await steps(120,1/30)
await b('#bRebuild') if await ef("!!document.querySelector('#bRebuild')") else None
print(await ef("[__ef.state.phase,!!__ef.WORLDS[0].cut]")); await ef("__ef.WORLDS[0].end.rebuild()"); await steps(10,1/30); print(await ef("[__ef.state.phase,!!__ef.WORLDS[0].cut,__ef.state.atmoK]")); await shot('t2')
await pg.mouse.move(60,350); await pg.mouse.down(); await pg.mouse.move(64,352); await pg.mouse.up(); await steps(2); print(await ef("document.getElementById('tip').textContent"))
await ef("__ef.look(__ef.WORLDS[10])"); await steps(20); print(await ef("[...document.querySelectorAll('#wrow button')].filter(x=>!x.hidden).map(x=>x.textContent).join('|')")); await b('[data-w=throwstar]'); await steps(5); await pg.mouse.click(195,420); await steps(200,1/30); await shot('t3'); print(await ef("[__ef.WORLDS[10].state.phase,__ef.Star.pair.on]"))
