"""The dug ground's materials, from the user's Terrain Destruction System (github.com/dstewart3919/terrain-destruction-systems):
  TDS=<its folder> python3 -I tools/make_dirt.py
Writes assets/dirt.webp: one 512 x 512 layer for each name below, colour in RGB, its height map in alpha (as
assets/ground.webp, whose stack they join: ground/atlas.js), src/ground/dirt_data.js with their names and average
colours, and copies the two pictures of smoke lit from six sides."""
import os, shutil, json, numpy as np
from PIL import Image
T = os.environ['TDS'] + '/assets/'; out = []; avg = {}
for n in ['topsoil', 'clay', 'rubble', 'rock_gneiss', 'sand', 'rock_sandstone', 'rock_banded', 'rock_basalt', 'scoria', 'ash', 'gravel', 'drift', 'moon']:
    a = Image.open(T + n + '_a.webp').convert('RGB').resize((512, 512), Image.LANCZOS)
    h = Image.open(T + n + '_n.webp').convert('RGB').resize((512, 512), Image.LANCZOS).getchannel(2)
    out.append(np.dstack([np.asarray(a), np.asarray(h)]))
    l = (np.asarray(a) / 255.0) ** 2.2; avg[n.replace('rock_', '')] = [round(float(v), 4) for v in l.reshape(-1, 3).mean(0)]
Image.fromarray(np.concatenate(out)).save('assets/dirt.webp', quality=80, method=6, alpha_quality=70, exact=True)
for s in 'AB': shutil.copy(T + f'smoke{s}.webp', f'assets/smoke{s}.webp')
open('src/ground/dirt_data.js', 'w').write('// Written by tools/make_dirt.py: the layers of assets/dirt.webp, top to bottom, and the average colour of each (linear)\nexport const DUG = ' + json.dumps(avg) + ';\n')
print(os.path.getsize('assets/dirt.webp') >> 10, 'KB', avg)
