"""assets/dagger.glb (as it was made) -> assets/dagger2k.glb (what the game loads): the same mesh, its pictures at half the
size across (a quarter of the graphics memory), and without what the game never reads: the height picture, bone
weights (its bones never move here, and moving every corner by four of them costs time) with their animations, and two
numbers for a shader that only the maker's own page has.   python3 -I tools/slimship.py"""
import io, json, os, struct
import numpy as np
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__)) + '/../assets/'
b = open(here + 'dagger.glb', 'rb').read()
n = struct.unpack('<I', b[12:16])[0]
j, bin_ = json.loads(b[20 : 20 + n]), b[28 + n :]
view = lambda i: bin_[j['bufferViews'][i].get('byteOffset', 0) :][: j['bufferViews'][i]['byteLength']]


def half(data, linear):
    """as a graphics card makes its next smaller size: four neighbours averaged, colour in true light"""
    a = np.asarray(Image.open(io.BytesIO(data)).convert('RGB')).astype(np.float32) / 255
    if not linear:
        a = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    a = (a[0::2, 0::2] + a[1::2, 0::2] + a[0::2, 1::2] + a[1::2, 1::2]) / 4
    if not linear:
        a = np.where(a <= 0.0031308, a * 12.92, 1.055 * a ** (1 / 2.4) - 0.055)
    o = io.BytesIO()
    Image.fromarray((a * 255 + 0.5).clip(0, 255).astype(np.uint8)).save(o, 'WEBP', quality=95 if linear else 92, method=6)
    return o.getvalue()


names = [i['name'] for i in j['images']]
use = [i for i, m in enumerate(names) if m != 'photo_height']
out, views = b'', []


def put(data, target=None):
    global out
    v = {'buffer': 0, 'byteOffset': len(out), 'byteLength': len(data)}
    if target:
        v['target'] = target
    out += data + b'\0' * (-len(data) % 4)
    views.append(v)
    return len(views) - 1


images = [{**j['images'][i], 'bufferView': put(half(view(j['images'][i]['bufferView']), 'normal' in names[i]))} for i in use]
accessors = []


def acc(i):
    a = dict(j['accessors'][i])
    assert not a.get('byteOffset')
    v = j['bufferViews'][a['bufferView']]
    a['bufferView'] = put(view(a['bufferView']), v.get('target'))
    accessors.append(a)
    return len(accessors) - 1


for m in j['meshes']:
    for p in m['primitives']:
        p['attributes'] = {k: acc(v) for k, v in p['attributes'].items() if k in ('POSITION', 'NORMAL', 'COLOR_0', 'TEXCOORD_0')}
        p['indices'] = acc(p['indices'])
j['textures'] = [{**t, 'extensions': {'EXT_texture_webp': {'source': use.index(t['extensions']['EXT_texture_webp']['source'])}}} for i, t in enumerate(j['textures']) if i in use]
move = lambda t: t.update(index=use.index(t['index']))
for m in j['materials']:
    m.pop('extras', None)
    for t in (m.get('pbrMetallicRoughness', {}).get('baseColorTexture'), m.get('normalTexture'), m.get('emissiveTexture')):
        if t:
            move(t)
j.update(images=images, accessors=accessors, bufferViews=views, buffers=[{'byteLength': len(out)}])
for k in ('skins', 'animations'):
    j.pop(k, None)
j['nodes'], j['scenes'] = [{'name': 'Obsidian Dagger', 'mesh': 0}], [{'nodes': [0]}]
s = json.dumps(j, separators=(',', ':')).encode()
s += b' ' * (-len(s) % 4)
g = struct.pack('<4sII', b'glTF', 2, 28 + len(s) + len(out)) + struct.pack('<I4s', len(s), b'JSON') + s + struct.pack('<I4s', len(out), b'BIN\0') + out
open(here + 'dagger2k.glb', 'wb').write(g)
print(len(b) >> 10, 'KB ->', len(g) >> 10, 'KB')
