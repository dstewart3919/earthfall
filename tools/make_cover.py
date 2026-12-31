"""What covers the land, seen from above, for src/ground/landlook.js: four tiles of 512 x 512 that repeat, colour in RGB, height in alpha.
  python3 -I tools/make_cover.py          writes assets/cover.webp
  0 leafy wood (250 m)   1 fir wood (250 m)   2 shrubs and single trees on grass (250 m)   3 fields (4 km)"""
import numpy as np, cv2, os
from PIL import Image
N = 512; rng = np.random.default_rng(7); Y, X = np.mgrid[0:N, 0:N].astype('f4')
def noise(f, oct=4, seed=0):
    r = np.random.default_rng(seed); o = np.zeros((N, N), 'f4'); a = 1.0; s = 0
    for k in range(oct):
        n = f << k; g = r.random((n, n)).astype('f4'); g = np.tile(g, (3, 3)); b = cv2.resize(g, (N * 3, N * 3), interpolation=cv2.INTER_CUBIC)[N:2 * N, N:2 * N]; o += b * a; s += a; a *= .5
    return o / s
def crowns(n, rmin, rmax, seed, pointed, lay=1.0, clump=None):
    """crowns of trees: height, which tree, how far from its middle"""
    r = np.random.default_rng(seed); h = np.full((N, N), 0, 'f4'); who = np.full((N, N), -1, 'i4'); lumps = noise(40, 3, seed + 9) - .5
    P = []
    while len(P) < n:
        x, y = r.random(2) * N
        if clump is not None and r.random() > clump[int(y), int(x)]: continue
        P.append((x, y, rmin + (rmax - rmin) * r.random() ** 1.6, .72 + .28 * r.random()))
    for i, (x, y, R, t) in enumerate(P):
        R2 = int(R * 1.25) + 2; xs = (np.arange(int(x) - R2, int(x) + R2 + 1)); ys = (np.arange(int(y) - R2, int(y) + R2 + 1)); U, V = np.meshgrid(xs, ys); IX, IY = U % N, V % N
        a = np.arctan2(V - y, U - x); w = 1 + .13 * np.sin(a * 3 + i) + .09 * np.sin(a * 5 + i * 2.3) + (.10 * np.sin(a * 9 + i) if pointed else 0)
        d = np.hypot(U - x, V - y) / (R * w) + lumps[IY, IX] * .35
        z = (np.clip(1 - d, 0, 1) if pointed else np.sqrt(np.clip(1 - d * d, 0, 1))) * t * (R / rmax) ** .5 * lay
        m = (z > h[IY, IX]) & (d < 1); h[IY[m], IX[m]] = z[m]; who[IY[m], IX[m]] = i
    return h, who, len(P)
def shade(h, who, n, base, seed, floor, vary=.35):
    r = np.random.default_rng(seed); c = np.array(base, 'f4')[None] * (1 + vary * (r.random((n + 1, 1)) - .5) * 2) * (1 + .12 * (r.random((n + 1, 3)) - .5)); c[-1] = floor
    b = np.zeros_like(h); 
    for s in (3, 8): b += cv2.GaussianBlur(np.tile(h, (3, 3)), (0, 0), s)[N:2 * N, N:2 * N] * .5
    ao = np.clip(.55 + (h - b) * 1.6 + h * .45, .18, 1.25); g = 1 + .28 * (noise(90, 2, seed) - .5)
    return c[who] * (ao * g)[..., None]
out = []
def put(col, h):
    col = np.clip(col, 0, 1) ** (1 / 2.2); lo, hi = np.percentile(h, [.5, 99.7]); a = 24 + 231 * np.clip((h - lo) / max(hi - lo, 1e-6), 0, 1); out.append(np.dstack([col * 255, a]).clip(0, 255).astype('u1')); m = (col ** 2.2).mean(); print(len(out) - 1, 'mean', round(float(m), 4))
# leafy wood: rounded crowns, close together
h, w, n = crowns(1500, 8, 21, 1, False); put(shade(h, w, n, (.052, .088, .026), 3, (.014, .018, .008)), h + .06 * noise(60, 3, 5))
# firs: small and pointed
h, w, n = crowns(2600, 5, 12, 2, True); put(shade(h, w, n, (.028, .052, .026), 4, (.016, .018, .010), .3), h + .05 * noise(60, 3, 6))
# shrubs and single trees on grass, with bare ground between
g = noise(6, 5, 11); c = np.clip((g - .42) * 4, 0.05, 1); h, w, n = crowns(330, 4, 15, 5, False, clump=c)
t = noise(18, 5, 12); grass = np.array([.135, .125, .055]) * (.75 + .5 * t[..., None]); earth = np.array([.19, .145, .095]) * (.8 + .4 * noise(30, 4, 13)[..., None]); k = np.clip((noise(9, 5, 14) - .47) * 7, 0, 1)[..., None]
col = grass * (1 - k) + earth * k; s = shade(h, w, n, (.055, .078, .030), 6, (0, 0, 0)); m = np.clip(h * 8, 0, 1)[..., None]
sh = np.roll(cv2.GaussianBlur(np.tile(h, (3, 3)), (0, 0), 2)[N:2 * N, N:2 * N], (5, 5), (0, 1)); col = col * (1 - .55 * np.clip(sh * 2.5, 0, 1))[..., None]; put(col * (1 - m) + s * m, h + .12 * t + .05 * noise(70, 2, 15))
# fields: a patchwork, split again and again, with hedges, tracks and rows
who = np.zeros((N, N), 'i4'); edge = np.zeros((N, N), 'f4'); ang = {}; q = [(0, 0, N, N, 0)]; i = 0; big = []
while q:
    x, y, a, b, d = q.pop()
    if (a > 95 or b > 95 or (d < 7 and max(a, b) > 40 and rng.random() < .72)) and max(a, b) > 26:
        f = .34 + .32 * rng.random()
        if a > b: c = int(a * f); q += [(x, y, c, b, d + 1), (x + c, y, a - c, b, d + 1)]
        else: c = int(b * f); q += [(x, y, a, c, d + 1), (x, y + c, a, b - c, d + 1)]
    else: big.append((x, y, a, b))
wx, wy = (noise(4, 3, 21) - .5) * 46, (noise(4, 3, 22) - .5) * 46; F = np.zeros((N, N), 'i4'); E = np.full((N, N), 99, 'f4')
for i, (x, y, a, b) in enumerate(big): F[y:y + b, x:x + a] = i; u = np.minimum(np.arange(a), a - 1 - np.arange(a))[None]; v = np.minimum(np.arange(b), b - 1 - np.arange(b))[:, None]; E[y:y + b, x:x + a] = np.minimum(u, v)
mx, my = ((X + wx) % N).astype('f4'), ((Y + wy) % N).astype('f4'); F = F[my.astype(int) % N, mx.astype(int) % N]; E = cv2.remap(np.pad(E, 2, mode='wrap'), mx + 2, my + 2, cv2.INTER_LINEAR)
pal = np.array([[.075, .105, .034], [.105, .135, .045], [.052, .088, .030], [.20, .165, .072], [.26, .205, .095], [.135, .098, .062], [.095, .072, .050], [.165, .160, .070], [.060, .098, .045], [.125, .145, .060]]); r = np.random.default_rng(31); n = len(big)
c = pal[r.integers(0, len(pal), n)] * (.82 + .36 * r.random((n, 1))); col = c[F]; th = r.choice([0, np.pi / 2], n) + r.normal(0, .06, n); rows = np.sin((X * np.cos(th[F]) + Y * np.sin(th[F])) * 1.9); col = col * (1 + .10 * rows + .22 * (noise(12, 5, 33) - .5))[..., None]
hedge = np.clip(1.6 - E, 0, 1) * np.clip((noise(26, 3, 34) - .36) * 9, 0, 1); road = np.clip(1.3 - E, 0, 1) * (1 - hedge) * .8; col = col * (1 - road[..., None]) + np.array([.26, .23, .185]) * road[..., None]; col = col * (1 - hedge[..., None]) + np.array([.034, .056, .022]) * hedge[..., None]
gr = np.clip((noise(7, 5, 35) - .62) * 14, 0, 1); col = col * (1 - gr[..., None]) + np.array([.036, .060, .023]) * (.8 + .5 * noise(120, 2, 36))[..., None] * gr[..., None]; put(col, .25 * hedge + .6 * gr * (.6 + .5 * noise(120, 2, 36)) + .02 * rows + .06 * r.random(n)[F])
Image.fromarray(np.concatenate(out)).save('assets/cover.webp', quality=84, method=6, alpha_quality=88, exact=True); print(os.path.getsize('assets/cover.webp') >> 10, 'KB')
Image.fromarray(np.hstack([o[..., :3] for o in out])).save('/tmp/g.png')
