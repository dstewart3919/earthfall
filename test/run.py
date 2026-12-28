"""Drive Earthfall in headless Chrome: python3 test/run.py <name or path> [w h]     (test/README.md lists the scenarios)
The scenario body runs with: pg (page), steps(n, dt=1/60), shot(name), ef(js) -> evaluates in page."""
import asyncio, os, sys, subprocess, time
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def find(n):  # 'fluid', 'fluid.py' or a path
    n = n[:-3] if n.endswith('.py') else n
    return next((p for p in (n + '.py', os.path.join(ROOT, 'test', os.path.basename(n) + '.py'), os.path.join(ROOT, 'test', 'old', os.path.basename(n) + '.py')) if os.path.exists(p)), n + '.py')
NM = os.path.join(ROOT, 'node_modules')
def fetch(u):
    import urllib.request
    with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'earthfall-test'}), timeout=30) as f: return f.read(), f.headers.get('content-type', 'application/octet-stream')
async def main():
    w, h = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (390, 844)
    BENCH = bool(os.environ.get('BENCH'))  # the build with timers (BENCH=1 tools/pack.mjs), and a clock that reads to 5 microseconds
    if BENCH: os.environ['PACK'] = '1'
    cmd = [sys.executable, os.path.join(ROOT, 'test', '_serve.py')] if BENCH else [sys.executable, '-m', 'http.server', '8793', '--bind', '127.0.0.1']
    srv = subprocess.Popen(cmd, cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(0.6)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
            pg = await b.new_page(viewport={'width': w, 'height': h}, has_touch=w < 700)
            pg.on('console', lambda m: print('[console]', m.type, m.text[:400]) if m.type in ('error', 'warning') and 'GPU stall' not in m.text else None)
            pg.on('pageerror', lambda e: print('[pageerror]', str(e)[:300], (getattr(e,'stack','') or '')[:700]))
            async def route(r):
                u = r.request.url
                if 'cdn.jsdelivr.net/npm/three@0.170.0/' in u: await r.fulfill(path=os.path.join(NM, 'three', u.split('three@0.170.0/')[1]), content_type='text/javascript', headers={'cross-origin-resource-policy': 'cross-origin', 'access-control-allow-origin': '*'})
                elif 'three@0.149.0/' in u: await r.fulfill(path='/home/claude/ws/node_modules/three/' + u.split('three@0.149.0/')[1], content_type='text/javascript')
                elif 'fonts.g' in u: await r.abort()
                elif os.environ.get('LIVE'):  # pass map and library requests through this machine's proxy
                    try:
                        body, ctype = await asyncio.get_event_loop().run_in_executor(None, fetch, u)
                        await r.fulfill(body=body, content_type=ctype, headers={'access-control-allow-origin': '*'})
                    except Exception as e: print('[fetch failed]', u[:90], str(e)[:80]); await r.abort()
                else: await r.abort()
            await pg.route('https://**', route)
            if not os.environ.get('LOOP'): await pg.add_init_script('window.__efManual=true;window.__wsManual=true')
            if os.environ.get('SEED'): await pg.add_init_script('{let s=%s;Math.random=()=>{s=(s*1664525+1013904223)%%4294967296;return s/4294967296}}' % os.environ['SEED'])
            if os.environ.get('SEED'): await pg.add_init_script('Date.now=()=>1798300800000')  # the worlds stand where they stood on 27 Dec 2026, whatever the day of the test
            for kv in os.environ.get('SW', '').split(): await pg.add_init_script("try{localStorage.setItem('earthfall-%s','%s')}catch(e){}" % tuple(kv.split('=')))  # SW="ship=full air=sum": switches (engine/settings.js)
            await pg.goto('http://127.0.0.1:8793/index.html' + (os.environ.get('QS','') or '?') + ('' if os.environ.get('PACK') else '&code=plain'))
            try: await pg.wait_for_function('window.__ef', timeout=70000)
            except Exception as e: print('never started:', e); print(await pg.inner_text('#loadMsg')); return
            async def steps(n, dt=1/60): await pg.evaluate(f'__ef.step({n},{dt})')
            async def shot(name): await pg.evaluate('__ef.render()'); await pg.screenshot(path=os.path.join(ROOT, 'shots', name + '.png'))
            async def ef(js): return await pg.evaluate(js)
            src = open(find(sys.argv[1])).read(); ns = {}
            exec('async def _s(pg, steps, shot, ef):\n' + '\n'.join('    ' + l for l in src.split('\n')), ns)
            await ns['_s'](pg, steps, shot, ef)
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
