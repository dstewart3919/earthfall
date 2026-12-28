"""Materials from the user's Material Manager (github.com/dstewart3919/material-manager, kit/matkit.js) for the game's ground.

  KIT=<material-manager>/kit CHROME=<chrome> python3 tools/matkit.py

Bakes the materials listed in LIST with the kit's own MatKit.bake in a headless browser and writes
  assets/matkit.webp            one 512 x 512 layer each: colour in RGB, height in alpha (as assets/ground.webp)
  src/engine/matkit_data.js     what the kit knows of each: its layer, true size, relief, mean brightness, how it breaks
To use another material: add its name here, run this, and name it in src/engine/materials.js."""
import asyncio, base64, io, json, os, subprocess, time
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright

LIST = ['ground.grass', 'stone.rock_face', 'ground.moon', 'ground.desert_pavement', 'ground.sandstone_face', 'stone.basalt_cliff', 'ice.ice']
FIRST, SIZE = 6, 512  # they follow the six layers of ground.webp
KIT, HERE = os.environ['KIT'], os.path.dirname(os.path.abspath(__file__)) + '/../'
JS = """async([id,size])=>{const B=await MatKit.bake(id,{size}),F=MatKit.info(id),b=a=>{let s='';const u=new Uint8Array(a.buffer,a.byteOffset,a.byteLength);for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)};
return {c:b(B.maps.color),h:b(B.maps.height),name:F.name,meters:B.meters[0],depth:B.depth,breaks:F.breaks}}"""


async def main():
    srv = subprocess.Popen(['python3', '-I', '-m', 'http.server', '8797', '--bind', '127.0.0.1', '-d', KIT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(0.7)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
            pg = await b.new_page()
            await pg.goto('http://127.0.0.1:8797/README.md')
            await pg.add_script_tag(path=KIT + '/matkit.js')
            out, facts = [], {}
            for i, id in enumerate(LIST):
                r = await pg.evaluate(JS, [id, SIZE])
                c, h = [np.frombuffer(base64.b64decode(r[k]), np.uint8).reshape(SIZE, SIZE, -1) for k in 'ch']
                h = h[..., 0].astype(np.float32)
                lo, hi = np.percentile(h, [0.5, 99.5])  # the whole range for the relief; never quite 0, or the browser drops the colour
                h = 24 + 231 * ((h - lo) / max(hi - lo, 1)).clip(0, 1)
                out.append(np.dstack([c[..., :3], h.astype(np.uint8)]))
                facts[id] = dict(layer=FIRST + i, name=r['name'], meters=r['meters'], depth=r['depth'], mean=round(float(((c[..., :3] / 255.0) ** 2.2).mean()), 4), breaks=r['breaks'])
                print(id, facts[id]['mean'])
            await b.close()
        Image.fromarray(np.concatenate(out)).save(HERE + 'assets/matkit.webp', quality=86, method=6, alpha_quality=92, exact=True)
        print(os.path.getsize(HERE + 'assets/matkit.webp') >> 10, 'KB')
        with open(HERE + 'src/engine/matkit_data.js', 'w') as f:
            f.write('/* Written by tools/matkit.py from the Material Manager\'s kit: do not edit. layer: in the ground\'s stack of textures.\n   meters: what one tile covers. depth: its relief, metres. mean: brightness, linear. breaks: how it comes apart. */\n')
            f.write('export const KIT = ' + json.dumps(facts, indent=2) + ';\n')
    finally:
        srv.terminate()


asyncio.run(main())
