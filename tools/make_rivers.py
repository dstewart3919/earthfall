"""The heights and the rivers of the Earth, for src/ground/height.js and src/ground/rivers.js.
  TOPO=<v2_topo.npz of the PyPI package itur 0.4.0: ITU-R P.1511-2, 1/12 degree> NE=<folder with ne_10m_rivers_lake_centerlines.geojson
  of Natural Earth, public domain> python3 -I tools/make_rivers.py
Writes
  assets/earth_height.webp  4320 x 2160: 255 * sqrt(height / 6600 m), 0 at the sea and below it
  assets/earth_rivers.bin   courses of rivers from source to mouth. uint32 'RIV1', number of rivers, number of points; then for each river
                            int32 x 2 its source, longitude and latitude in 1e-6 rad, uint32 first point, uint16 points, uint8 rank, uint8 flags (1: runs into
                            the sea); then for the points int16 x 2 the way from the one before, uint16 height of the water in quarter metres, uint16
                            how broad it is, m"""
import json, os, struct, numpy as np, cv2
z = np.load(os.environ['TOPO']); t = z[list(z.keys())[0]][2:-2, 2:-2]; H, W = t.shape
v = np.round(255 * np.sqrt(np.clip(t, 0, 6600) / 6600)).astype('uint8')
cv2.imwrite('assets/earth_height.webp', cv2.merge([v, v, v]), [cv2.IMWRITE_WEBP_QUALITY, 95]); v = cv2.imread('assets/earth_height.webp')[..., 1]; print('heights', os.path.getsize('assets/earth_height.webp') >> 10, 'KB')
h = (v / 255.0) ** 2 * 6600                                             # as the game has it
low = cv2.erode(h.astype('f4'), np.ones((3, 3), 'u1'))                    # a river runs along the bottom, not at the average
low = cv2.GaussianBlur(low, (0, 0), 0.7)
R = 6371.0
def at(a, lo, la):
    x = (lo / 360 + .5) * W - .5; y = np.clip((.5 - la / 180) * H - .5, 0, H - 1.001); i = np.floor(x).astype(int); j = np.floor(y).astype(int); u = x - i; w = y - j
    A = a[j, i % W]; B = a[j, (i + 1) % W]; C = a[j + 1, i % W]; D = a[j + 1, (i + 1) % W]
    return (A * (1 - u) + B * u) * (1 - w) + (C * (1 - u) + D * u) * w
coast = cv2.imread('assets/earth_coast.webp', cv2.IMREAD_COLOR)[..., 2].astype('f4')  # red: over 128 is land
S = (coast - 128) / 127; S = np.sign(S) * S * S * 40
def shore(lo, la):
    a = S; Hh, Ww = a.shape; x = (lo / 360 + .5) * Ww - .5; y = np.clip((.5 - la / 180) * Hh - .5, 0, Hh - 1.001); i = np.floor(x).astype(int); j = np.floor(y).astype(int); u = x - i; w = y - j
    return (a[j, i % Ww] * (1 - u) + a[j, (i + 1) % Ww] * u) * (1 - w) + (a[j + 1, i % Ww] * (1 - u) + a[j + 1, (i + 1) % Ww] * u) * w
km = lambda p: np.hypot(np.diff(p[:, 0]) * np.cos(np.radians(p[:-1, 1])), np.diff(p[:, 1])) * 111.2
# ---- the lines, those of one name joined end to end
lines = []
for f in json.load(open(os.environ['NE'] + '/ne_10m_rivers_lake_centerlines.geojson'))['features']:
    g, q = f['geometry'], f['properties']
    if not g: continue
    for l in (g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]):
        p = np.array(l, float)[:, :2]
        if len(p) > 1: lines.append([p, int(q['scalerank']), q.get('rivernum')])
key = lambda p: (round(p[0], 4), round(p[1], 4))
by = {}
for i, (p, r, n) in enumerate(lines): by.setdefault(n, []).append(i)
done = []
for n, I in by.items():
    L = [lines[i] for i in I]
    while L:
        p, r, _ = L.pop(0); go = True
        while go:
            go = False
            for k, (q, r2, _) in enumerate(L):
                for a, b in ((p, q), (p[::-1], q), (p, q[::-1]), (p[::-1], q[::-1])):
                    if key(a[-1]) == key(b[0]): p = np.r_[a, b[1:]]; r = min(r, r2); L.pop(k); go = True; break
                if go: break
        done.append([p, r])
print(len(lines), 'lines,', len(done), 'rivers')
# ---- downhill, thinned to what bends (300 m), no piece longer than 12 km
out = []
def thin(p, tol):
    keep = np.zeros(len(p), bool); keep[[0, -1]] = True; st = [(0, len(p) - 1)]; q = np.c_[p[:, 0] * np.cos(np.radians(p[:, 1].mean())), p[:, 1]] * 111.2
    while st:
        a, b = st.pop()
        if b - a < 2: continue
        d = q[b] - q[a]; l = np.hypot(*d) or 1e-9; c = q[a + 1:b] - q[a]; e = np.abs(d[0] * c[:, 1] - d[1] * c[:, 0]) / l; k = e.argmax()
        if e[k] > tol: k += a + 1; keep[k] = True; st += [(a, k), (k, b)]
    return p[keep]
for p, r in done:
    ends = [min(at(low, *p[0]), 9999), min(at(low, *p[-1]), 9999)]; s = [shore(*p[0]), shore(*p[-1])]
    if (ends[0] + 40 * (s[0] > 3)) < (ends[1] + 40 * (s[1] > 3)): p = p[::-1]
    p = thin(p, .75); q = [p[0]]
    for a, b in zip(p[:-1], p[1:]):
        n = max(1, int(np.ceil(km(np.array([a, b]))[0] / 12))); q += [a + (b - a) * (k + 1) / n for k in range(n)]
    p = np.array(q); L = np.r_[0, np.cumsum(km(p))]
    if L[-1] < 6: continue
    out.append([p, r, L])
# parents first, so that a river ends at the height of the one it runs into
out.sort(key=lambda o: (o[1], -o[2][-1]))
from scipy.spatial import cKDTree
P, Z, res = np.zeros((0, 3)), np.zeros(0), []
sph = lambda p: np.c_[np.cos(np.radians(p[:, 1])) * np.cos(np.radians(p[:, 0])), np.cos(np.radians(p[:, 1])) * np.sin(np.radians(p[:, 0])), np.sin(np.radians(p[:, 1]))] * R
batch = 0; tree = None
for r in range(0, 11):
    for p, rk, L in [o for o in out if o[1] == r]:
        z = at(low, p[:, 0], p[:, 1]); s = shore(p[-1, 0], p[-1, 1]); sea = s < 6
        end = 0.0 if sea else z[-1]
        if tree is not None and not sea:
            d, i = tree.query(sph(p[-1:]))
            if d[0] < 6: end = min(end, Z[i[0]]) if abs(end - Z[i[0]]) < 200 else end
        w = np.minimum.accumulate(z)                                    # never uphill
        k = np.exp(-(L[-1] - L) / 25.0); w = np.maximum(w, end); w = np.minimum.accumulate(w * (1 - k) + end * k); w = np.maximum(w, end)
        # smooth along its length, 15 km
        g = np.array([np.sum(w * np.exp(-((L - l) / 9.0) ** 2)) / np.sum(np.exp(-((L - l) / 9.0) ** 2)) for l in L]); g[-1] = end; g = np.minimum.accumulate(g)
        full = {0: 2200, 1: 1500, 2: 1100, 3: 800, 4: 620, 5: 500, 6: 420, 7: 340, 8: 280, 9: 230, 10: 200}[rk]
        b = full * np.clip(0.28 + 0.72 * (L / max(L[-1], 1)) ** 0.7, 0, 1) * (1 + (0.7 * np.exp(-(L[-1] - L) / 14.0) if sea else 0))
        res.append((p, rk, g, b, sea))
    P = np.concatenate([sph(o[0]) for o in res]); Z = np.concatenate([o[2] for o in res]); tree = cKDTree(P)
n = sum(len(o[0]) for o in res); print(len(res), 'rivers,', n, 'points')
with open('assets/earth_rivers.bin', 'wb') as f:
    f.write(struct.pack('<4sII', b'RIV1', len(res), n)); k = 0; D = []
    for p, rk, g, b, sea in res:
        a = np.round(np.radians(p) * 1e6).astype(int); d = np.diff(a, axis=0, prepend=a[:1]); assert abs(d).max() < 32768, d.max()
        f.write(struct.pack('<iiIHBB', a[0, 0], a[0, 1], k, len(p), rk, 1 if sea else 0)); k += len(p); D.append(d)
    f.write(np.concatenate(D).astype('<i2').tobytes())
    f.write(np.round(np.concatenate([o[2] for o in res]) * 4).astype('<u2').tobytes()); f.write(np.round(np.concatenate([o[3] for o in res])).astype('<u2').tobytes())
print('rivers', os.path.getsize('assets/earth_rivers.bin') >> 10, 'KB'); big = [o for o in res if o[1] <= 1][:6]; print([(int(o[2][0]), int(o[2][-1]), len(o[0]), o[4]) for o in big])
