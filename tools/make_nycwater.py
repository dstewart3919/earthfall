"""Where the water is on the photo of New York (assets/nyc.jpg): smooth and dark, in large pieces. Land is speckled with
streets. Writes src/ground/nycwater.js, 256 x 256 bits, for what a hit there does (isWet in terrain.js)."""
import base64, cv2, numpy as np
m = cv2.imread('assets/nyc.jpg').astype(np.float32); H, W = m.shape[:2]; S = 512
g = m.mean(2); hi = g - cv2.GaussianBlur(g, (0, 0), 6)
sd = np.sqrt(cv2.GaussianBlur(hi * hi, (0, 0), 7))
sm = lambda a: cv2.resize(a, (S, S), interpolation=cv2.INTER_AREA)
b, gr, r = [sm(cv2.GaussianBlur(m[..., i], (0, 0), 3)) for i in range(3)]; sd = sm(sd)
w = ((sd < 5.5) & (r < 100) & (gr - r > -14) & ((r < 45) | (b < gr))).astype('uint8')
w = cv2.morphologyEx(w, cv2.MORPH_OPEN, np.ones((3, 3), 'uint8')); n, L, st, _ = cv2.connectedComponentsWithStats(w)
keep = np.isin(L, [i for i in range(1, n) if st[i, 4] > 420]).astype('uint8')
keep = cv2.dilate(cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((5, 5), 'uint8')), np.ones((3, 3), 'uint8'))
k = cv2.resize(keep, (256, 256), interpolation=cv2.INTER_NEAREST)
t = base64.b64encode(np.packbits(k).tobytes()).decode()
open('src/ground/nycwater.js', 'w').write('/* Water on the photo of New York, 256 x 256 bits from its top left (tools/make_nycwater.py). */\nexport const NYC_WATER =\n  \'' + "' +\n  '".join(t[i:i+116] for i in range(0, len(t), 116)) + "';\n")
o = np.hstack([cv2.resize(m, (S, S), interpolation=cv2.INTER_AREA).astype('uint8'), cv2.cvtColor(cv2.resize(k, (S, S), interpolation=cv2.INTER_NEAREST) * 255, cv2.COLOR_GRAY2BGR)])
cv2.imwrite('/tmp/nyc.png', o)
