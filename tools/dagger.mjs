/* The Obsidian Dagger as the Rig & Motion Lab has it (v094_obsidiandagger.js: 39 pieces, 39 materials, bones, clips) ->
   assets/dagger3.glb, what the game loads: two hull pieces (one per set of pictures) and the glass. What each material said
   is written into the corners instead: _surf = metal, roughness, 1 where the pictures count, 0.5 an engine's light or 1 a
   blinking lamp; _glow = its own light (times the paint where the pictures count), a: strength, root of a quarter.
   Bones, clips, bolts and the muzzle flash are left out: nothing here moves them.
     node tools/dagger.mjs <path to v094_obsidiandagger.js> [shots/backs.json]
   Two steps, as only the outsides are drawn: run it, then test/shipback.py, then again with its list, which gives the
   faces that can be seen from behind a second side. */
import { gzipSync } from 'node:zlib';
import fs from 'fs';
import zlib from 'zlib';
import { MeshoptDecoder as M } from '../node_modules/three/examples/jsm/libs/meshopt_decoder.module.js';

const [, , from, backs] = process.argv,
  b = zlib.inflateSync(Buffer.from(/B64\s*=\s*"([^"]+)"/.exec(fs.readFileSync(from, 'utf8'))[1], 'base64')),
  n = b.readUInt32LE(12),
  j = JSON.parse(b.subarray(20, 20 + n)),
  bin = b.subarray(28 + n);
await M.ready;

const KIND = {
  5120: [Int8Array, 'getInt8', 127],
  5121: [Uint8Array, 'getUint8', 255],
  5122: [Int16Array, 'getInt16', 32767],
  5123: [Uint16Array, 'getUint16', 65535],
  5125: [Uint32Array, 'getUint32', 1],
  5126: [Float32Array, 'getFloat32', 1],
};
const WIDTH = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4 };

function view(i) {
  const v = j.bufferViews[i],
    e = v.extensions?.EXT_meshopt_compression;
  if (!e) return { d: bin.subarray(v.byteOffset || 0, (v.byteOffset || 0) + v.byteLength), stride: v.byteStride };
  const d = new Uint8Array(e.count * e.byteStride),
    o = e.byteOffset || 0;
  M.decodeGltfBuffer(d, e.count, e.byteStride, bin.subarray(o, o + e.byteLength), e.mode, e.filter);
  return { d, stride: e.byteStride };
}
function read(i) {
  const a = j.accessors[i],
    [C, get, top] = KIND[a.componentType],
    k = WIDTH[a.type],
    { d, stride } = view(a.bufferView),
    st = stride || C.BYTES_PER_ELEMENT * k,
    dv = new DataView(d.buffer, d.byteOffset, d.byteLength),
    out = new Float64Array(a.count * k);
  for (let q = 0; q < a.count; q++)
    for (let c = 0; c < k; c++) out[q * k + c] = dv[get]((a.byteOffset || 0) + q * st + c * C.BYTES_PER_ELEMENT, true) / (a.normalized ? top : 1);
  return out;
}

const part = () => ({ pos: [], nor: [], col: [], uv: [], surf: [], glow: [], ix: [] }),
  hull = part(),
  works = part(),
  glass = part();
for (const p of j.meshes[0].primitives) {
  const m = j.materials[p.material],
    pbr = m.pbrMetallicRoughness;
  if (m.name === 'Bolt') continue;
  const see = m.alphaMode === 'BLEND',
    tex = pbr.baseColorTexture?.index,
    to = see ? glass : tex === 3 ? works : hull,
    at = to.pos.length / 3,
    f = pbr.baseColorFactor || [1, 1, 1, 1],
    e = m.emissiveFactor || [0, 0, 0],
    k = m.extensions?.KHR_materials_emissive_strength?.emissiveStrength ?? 1,
    own = tex === undefined || m.name.startsWith('Floodlit'), // light not drawn in the pictures of light
    g = own ? e.map(v => v * k) : [0, 0, 0],
    top = Math.max(...g),
    A = Object.fromEntries(Object.entries(p.attributes).map(([key, v]) => [key, read(v)])),
    kind = /^Engine/.test(m.name) ? 0.5 : m.extras?.light?.mode === 'strobe' ? 1 : 0,
    tint = see ? m.extras.glass.tint : f;
  for (let i = 0; i < A.POSITION.length / 3; i++) {
    to.pos.push(...A.POSITION.subarray(i * 3, i * 3 + 3));
    const N = A.NORMAL.subarray(i * 3, i * 3 + 3),
      l = Math.hypot(...N) || 1;
    to.nor.push(N[0] / l, N[1] / l, N[2] / l);
    for (let c = 0; c < 3; c++) to.col.push(see ? tint[c] : A.COLOR_0[i * 4 + c] * tint[c]);
    to.col.push(see ? 0.16 : 1);
    to.uv.push(...(A.TEXCOORD_0 ? A.TEXCOORD_0.subarray(i * 2, i * 2 + 2) : [0, 0]));
    to.surf.push(pbr.metallicFactor ?? 1, see ? 0.08 : (pbr.roughnessFactor ?? 1), tex === undefined ? 0 : 1, kind);
    to.glow.push(...(top ? g.map(v => v / top) : [0, 0, 0]), Math.sqrt(top / 4));
  }
  for (const v of read(p.indices)) to.ix.push(v + at);
}

if (backs) {
  // the list counts the faces of the hull first, then those of the works
  const L = JSON.parse(fs.readFileSync(backs)).L.slice(0, 3500).map(x => x[0]), // the rest is never more than a speck
   
    first = hull.ix.length / 3;
  for (const [q, lo, hi] of [
    [hull, 0, first],
    [works, first, first + works.ix.length / 3],
  ]) {
    const twin = new Map(),
      wide = { pos: 3, nor: 3, col: 4, uv: 2, surf: 4, glow: 4 };
    const turn = v => {
      if (!twin.has(v)) {
        twin.set(v, q.pos.length / 3);
        for (const key in wide) for (let c = 0; c < wide[key]; c++) q[key].push(q[key][v * wide[key] + c] * (key === 'nor' ? -1 : 1));
      }
      return twin.get(v);
    };
    for (const t of L) if (t >= lo && t < hi) q.ix.push(...[0, 2, 1].map(c => turn(q.ix[(t - lo) * 3 + c])));
  }
}

const out = [],
  views = [],
  accessors = [];
let size = 0;
function put(data, target, byteStride) {
  const d = Buffer.from(data.buffer, data.byteOffset, data.byteLength);
  views.push({ buffer: 0, byteOffset: size, byteLength: d.length, ...(target && { target }), ...(byteStride && { byteStride }) });
  out.push(d, Buffer.alloc(-d.length & 3));
  size += d.length + (-d.length & 3);
  return views.length - 1;
}
function acc(data, componentType, type, count, more = {}, target = 34962, stride) {
  accessors.push({ bufferView: put(data, target, stride), componentType, type, count, ...more });
  return accessors.length - 1;
}
const u8 = a => Uint8Array.from(a, v => Math.round(Math.min(1, Math.max(0, v)) * 255));
function primitive(q, material) {
  const c = q.pos.length / 3,
    P = Float32Array.from(q.pos),
    N = new Int8Array(c * 4),
    side = i => q.pos.filter((_, k) => k % 3 === i);
  for (let i = 0; i < c * 3; i++) N[((i / 3) | 0) * 4 + (i % 3)] = Math.round(q.nor[i] * 127);
  const lo = [0, 1, 2].map(i => side(i).reduce((a, v) => Math.min(a, v), 1e9)),
    hi = [0, 1, 2].map(i => side(i).reduce((a, v) => Math.max(a, v), -1e9)),
    nm = { normalized: true };
  return {
    material,
    indices: acc(Uint32Array.from(q.ix), 5125, 'SCALAR', q.ix.length, {}, 34963),
    attributes: {
      POSITION: acc(P, 5126, 'VEC3', c, { min: lo.map(Math.fround), max: hi.map(Math.fround) }),
      NORMAL: acc(N, 5120, 'VEC3', c, nm, 34962, 4),
      COLOR_0: acc(u8(q.col), 5121, 'VEC4', c, nm),
      TEXCOORD_0: acc(Float32Array.from(q.uv), 5126, 'VEC2', c),
      ...(q !== glass && { _SURF: acc(u8(q.surf), 5121, 'VEC4', c, nm), _GLOW: acc(u8(q.glow), 5121, 'VEC4', c, nm) }),
    },
  };
}
const drawn = (name, t) => ({
  name,
  pbrMetallicRoughness: { baseColorTexture: { index: t }, metallicFactor: 1, roughnessFactor: 1 },
  normalTexture: { index: t + 1, scale: 0.9 },
  emissiveTexture: { index: t + 2 },
  emissiveFactor: [1, 1, 1],
  extensions: { KHR_materials_emissive_strength: { emissiveStrength: 2.2 } },
});
const doc = {
  asset: { version: '2.0', generator: 'space-engine tools/dagger.mjs, from rig-motion-lab v094_obsidiandagger' },
  extensionsUsed: ['EXT_texture_webp', 'KHR_materials_emissive_strength', 'KHR_mesh_quantization'],
  extensionsRequired: ['KHR_mesh_quantization'],
  scene: 0,
  scenes: [{ nodes: [0] }],
  nodes: [{ name: 'Obsidian Dagger', mesh: 0 }],
  meshes: [{ name: 'Obsidian Dagger', primitives: [primitive(hull, 0), primitive(works, 1), primitive(glass, 2)] }],
  materials: [
    drawn('Hull', 0),
    drawn('Works', 3),
    { name: 'Glass', alphaMode: 'BLEND', pbrMetallicRoughness: { metallicFactor: 0, roughnessFactor: 0.08 } },
  ],
  images: j.images.map((im, i) => ({ mimeType: im.mimeType, name: 'dagger' + i, bufferView: put(Uint8Array.from(view(im.bufferView).d)) })),
  textures: j.textures,
  bufferViews: views,
  accessors,
  buffers: [{ byteLength: 0 }],
};
doc.buffers[0].byteLength = size;
let s = Buffer.from(JSON.stringify(doc));
s = Buffer.concat([s, Buffer.alloc(-s.length & 3, 32)]);
const head = Buffer.alloc(20),
  mid = Buffer.alloc(8);
head.write('glTF');
[2, 28 + s.length + size, s.length].forEach((v, i) => head.writeUInt32LE(v, 4 + i * 4));
head.write('JSON', 16);
mid.writeUInt32LE(size, 0);
mid.write('BIN\0', 4);
const file = new URL('../assets/dagger3.glb', import.meta.url);
fs.writeFileSync(file, Buffer.concat([head, s, mid, ...out]));
// and squeezed, a fifth of the size: what the game asks for first (ship.js)
fs.writeFileSync(new URL('../assets/dagger3.bin', import.meta.url), gzipSync(fs.readFileSync(file), { level: 9 }));
console.log([hull, works, glass].map(q => q.ix.length / 3 + ' faces, ' + q.pos.length / 3 + ' corners').join('; '), (fs.statSync(file).size / 1024) | 0, 'KB');
