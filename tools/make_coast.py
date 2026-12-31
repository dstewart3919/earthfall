"""Where the shore is, for the terrain generator (src/ground/landform.js).
  ATLAS=<package/land-10m.json of npm world-atlas 2 (Natural Earth, public domain)> python3 -I tools/make_coast.py
Writes
  assets/earth_coast2.webp  4096 x 2048: how far it is to the shore. 128 + 127 * sign * sqrt(km / 40), land above 128
  assets/nyc_coast.webp    704 x 640, on the photo of New York (its own Mercator): the same, with 2.5 km for 40
  assets/earth_sea2.webp    4096 x 2048: sea 255, land 0; lakes as in earth_water.webp
  assets/earth_land.jpg    earth_day.jpg with the colours of the land carried on over the sea, so that none of its blue is left on a beach"""
import json, os, sys, cv2, numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import distance_transform_edt, gaussian_filter
SRC = 'assets'
W, H, R = 4096, 2048, 6371.0
t = json.load(open(os.environ['ATLAS'])); (sx, sy), (tx, ty) = t['transform']['scale'], t['transform']['translate']
arcs = []
for a in t['arcs']:
    p = np.cumsum(np.array(a, float), 0); arcs.append(np.c_[p[:, 0] * sx + tx, p[:, 1] * sy + ty])
def ring(r):
    o = []
    for i in r:
        q = arcs[i] if i >= 0 else arcs[~i][::-1]; o.append(q if not o else q[1:])
    return np.concatenate(o)
polys = []
for g in t['objects']['land']['geometries']:
    for p in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]): polys.append([ring(r) for r in p])
def whole(r):  # a ring that crosses the date line goes on past 180 degrees in place of jumping back; one round the pole is closed through it (v110: such jumps drew strips of land right across the oceans)
    lo = np.degrees(np.unwrap(np.radians(r[:, 0]))); q = np.c_[lo, r[:, 1]]
    if abs(lo[-1] - lo[0]) > 180: q = np.r_[q, [[lo[-1], -90.0], [lo[0], -90.0]]]
    return q
S = 4; m = np.zeros((H * S, W * S), 'uint8'); sh = 8
for p in polys:
    P_ = [whole(r) for r in p]; P_ = [r + [360 * np.round((P_[0][0, 0] - r[0, 0]) / 360), 0] for r in P_]
    for o in (-360, 0, 360):
        if max(r[:, 0].max() for r in P_) + o < -180 or min(r[:, 0].min() for r in P_) + o > 180: continue
        q = [np.round(np.c_[(r[:, 0] + o + 180) / 360 * W * S - .5, (90 - r[:, 1]) / 180 * H * S - .5] * (1 << sh)).astype(np.int32) for r in P_]
        cv2.fillPoly(m, q, 255, shift=sh)
cover = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
# the shore as points a third of a km apart. Not the edges of the map itself (the date line, the pole)
P = []
for p in polys:
    for r in p:
        r = whole(r); a, b = r[:-1], r[1:]; e = lambda x: np.abs(np.abs(x) - 180) < .01; ok = ~(e(a[:, 0]) & e(b[:, 0])) & ~((a[:, 1] < -89.9) | (b[:, 1] < -89.9)); a, b = a[ok], b[ok]
        L = np.hypot((b[:, 0] - a[:, 0]) * np.cos(np.radians(a[:, 1])), b[:, 1] - a[:, 1]) * 111.2; n = np.maximum(1, np.ceil(L / .33)).astype(int)
        k = np.repeat(np.arange(len(a)), n); f = (np.arange(n.sum()) - np.repeat(np.cumsum(n) - n, n)) / n[k]; P.append(a[k] + (b[k] - a[k]) * f[:, None])
P = np.radians(np.concatenate(P)); sph = lambda lo, la: np.c_[np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)] * R
print(len(P), 'points of shore'); T = cKDTree(sph(P[:, 0], P[:, 1]))
lo = np.radians((np.arange(W) + .5) / W * 360 - 180); la = np.radians(90 - (np.arange(H) + .5) / H * 180); D = np.empty((H, W), np.float32)
for j in range(0, H, 64):
    A, B = np.meshgrid(lo, la[j:j + 64]); D[j:j + 64] = np.minimum(T.query(sph(A.ravel(), B.ravel()), distance_upper_bound=41, workers=-1)[0], 40).reshape(A.shape)
D *= np.where(cover > .5, 1, -1)
enc = lambda d, top: np.clip(np.round(128 + 127 * np.sign(d) * np.sqrt(np.minimum(np.abs(d) / top, 1))), 0, 255).astype('uint8')
def save(n, a): cv2.imwrite('assets/' + n, a, [cv2.IMWRITE_WEBP_QUALITY, 101]); print(n, os.path.getsize('assets/' + n) >> 10, 'KB')
lin = (cv2.imread(SRC + '/earth_day.jpg').astype(np.float32) / 255) ** 2.2; ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); B_, G_, R_ = [cv2.GaussianBlur(lin[..., i], (0, 0), 3) for i in range(3)]
sandy = ss(.03, .12, R_ - B_) * ss(.12, .25, .3 * R_ + .6 * G_ + .1 * B_) * (1 - ss(.02, .08, G_ - R_)); a = enc(D, 40)
save('earth_coast2.webp', np.dstack([a * 0, np.where(D > 1, sandy * 255, 0).astype('uint8') & 0xF0, a]))   # red: the distance, green: how sandy the land is (deserts)
cv2.imwrite('/tmp/coast/sand.png', cv2.resize((sandy * 255).astype('uint8'), (1024, 512)))
# water: the sea from the shore line; lakes from the old map, where that is well inland
old = cv2.resize(cv2.imread(SRC + '/earth_water.webp')[..., 0], (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
w = np.maximum(1 - cover, old * np.clip((D - 9) / 6, 0, 1)); cv2.imwrite('assets/earth_sea2.webp', (w * 255).astype('uint8'), [cv2.IMWRITE_WEBP_QUALITY, 88]); print('water', os.path.getsize('assets/earth_sea2.webp') >> 10, 'KB')
# colours: clean land is at least a pixel and a half from the sea
day = cv2.imread(SRC + '/earth_day.jpg'); hsv = day.astype(np.float32); blue = (hsv[..., 0] > hsv[..., 2] * .9) & (hsv.mean(2) < 175) & (D < 34) | (hsv[..., 0] > hsv[..., 2] * 1.12) & (D < 38)
clean = (D > 14) & ~blue | (D > 40 - 1e-3); clean |= (D > 5) & ~blue & (cv2.GaussianBlur((D > 14).astype(np.float32), (0, 0), 6) < .02)
_, ix = distance_transform_edt(~clean, return_indices=True); far = day[ix[0], ix[1]].astype(np.float32); far = np.dstack([gaussian_filter(far[..., c], 2.2) for c in range(3)])
k = np.clip((D - 3) / 8, 0, 1)[..., None] * (~blue)[..., None].astype(np.float32); k = cv2.GaussianBlur(k, (0, 0), .7)[..., None]; near = (D > -39.9)[..., None]
cv2.imwrite('assets/earth_land.jpg', np.where(near, day * k + far * (1 - k), day).clip(0, 255).astype('uint8'), [cv2.IMWRITE_JPEG_QUALITY, 84]); print('day', os.path.getsize('assets/earth_land.jpg') >> 10, 'KB')
# New York, from its photo: water is smooth and dark, in large pieces (as tools/make_nycwater.py)
c = cv2.imread('assets/nyc.jpg').astype(np.float32); G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s); g = c.mean(2)
sd = np.sqrt(G((g - G(g, 3)) ** 2, 2.5)); sw = np.sqrt(G((g - G(g, 6)) ** 2, 6)); b, gr, r = [G(c[..., i], 1.6) for i in range(3)]; lum = (b + gr + r) / 3
sea = (lum < 30) & (sw < 14) & (np.arange(c.shape[0])[:, None] > 1700)                       # the dark strip of ocean
green = (sd < 5) & (gr - r > -6) & (r < 92) & (b < gr * 1.25) & (lum < 82) & ((gr - r > 9) | (r < 55))   # harbour and sound
river = (sd < 6.5) & (b < gr * .62) & (np.abs(gr - r) < 26) & (gr > 48) & (gr < 128) & (lum < 92) & (gr - b > 26)   # the brown rivers
one = lambda q, n: (lambda N, L, st, _: np.isin(L, [i for i in range(1, N) if st[i, 4] > n]).astype('uint8'))(*cv2.connectedComponentsWithStats(q))
E_ = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n)); q = cv2.morphologyEx((sea | green | river).astype('uint8'), cv2.MORPH_OPEN, E_(7))
q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, E_(23)); q = one(q, 14000); q = cv2.dilate(q, E_(5)); q = 1 - one(1 - q, 1500)
km = 0.008436894333371027 * 2 * R * np.cos(np.radians(40.7)) / c.shape[1]
d = (cv2.distanceTransform(1 - q, cv2.DIST_L2, 5) - cv2.distanceTransform(q, cv2.DIST_L2, 5)) * km; d = cv2.GaussianBlur(d, (0, 0), 2)
save('nyc_coast.webp', cv2.cvtColor(enc(cv2.resize(d, (704, 640), interpolation=cv2.INTER_AREA), 2.5), cv2.COLOR_GRAY2BGR))
cv2.imwrite('/tmp/coast/nyc.png', np.hstack([cv2.resize(c, (704, 640), interpolation=cv2.INTER_AREA).astype('uint8'), cv2.cvtColor(((cv2.resize(d, (704, 640)) > 0) * 255).astype('uint8'), cv2.COLOR_GRAY2BGR)]))
x0, y0 = 1000, 420; cv2.imwrite('/tmp/coast/day.png', np.hstack([cv2.resize(day[y0:y0 + 400, x0:x0 + 500], None, fx=1.4, fy=1.4), cv2.resize(cv2.imread('assets/earth_land.jpg')[y0:y0 + 400, x0:x0 + 500], None, fx=1.4, fy=1.4)]))
