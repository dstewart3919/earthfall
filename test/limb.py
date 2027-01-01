import os
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1000); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("(__ef.setMode('strike'),1)"); await steps(90)
for k in range(30): await ef("(__ef.render(),1)")
await shot('lb_'+os.environ.get('OUT','a'))
