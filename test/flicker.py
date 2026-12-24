"""Run the game's own loop and look at what each frame leaves on the screen."""
import asyncio, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':150,'height':300}); pg.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        await pg.goto(f'http://127.0.0.1:{sys.argv[1]}/index.html'); await pg.wait_for_function('window.__ef&&document.getElementById("load").hidden',timeout=120000)
        r=await pg.evaluate('''(secs)=>new Promise(done=>{const c=document.querySelector('canvas'),t=document.createElement('canvas');t.width=t.height=8;const x=t.getContext('2d',{willReadFrequently:true});let n=0,black=[],sizes=[],last=0,t0=performance.now(),dts=[],lt=t0;const go=now=>{x.clearRect(0,0,8,8);x.drawImage(c,0,0,8,8);const d=x.getImageData(0,0,8,8).data;let s=0;for(let i=0;i<256;i+=4)s+=d[i]+d[i+1]+d[i+2];if(c.width!==last){sizes.push([n,c.width]);last=c.width}if(s<30)black.push([n,c.width]);n++;dts.push(now-lt);lt=now;if(performance.now()-t0<secs*1000)requestAnimationFrame(go);else done({frames:n,black,sizes,mean:dts.reduce((a,b)=>a+b,0)/n})};requestAnimationFrame(go)})''',int(sys.argv[2])); print(r); await b.close()
asyncio.run(main())
