"""The colours of the land, from NASA's Blue Marble (public domain): the same picture that src/ground/sharp.js streams in
finer pieces, so the two are one (v110; before it was a painted relief map).
  TILES=<folder with 5_x_y.jpeg, the 1024 web-map tiles of level 5> python3 -I tools/make_true.py
Writes assets/earth_true.webp  4096 x 2048: the land's colours carried on over the sea, so that none of its blue is left on a beach"""
import os, cv2, numpy as np
from scipy.ndimage import distance_transform_edt, gaussian_filter
W, H, N = 4096, 2048, 8192
T = os.environ['TILES']; M = np.zeros((N, N, 3), 'uint8')
for x in range(32):
    for y in range(32): M[y * 256:y * 256 + 256, x * 256:x * 256 + 256] = cv2.imread(f'{T}/5_{x}_{y}.jpeg')
# Mercator to plain degrees: two rows of samples a pixel are enough near the equator; the far north is averaged first
la = np.radians(90 - (np.arange(H * 2) + .5) / (H * 2) * 180); y = (.5 - np.log(np.tan(np.pi / 4 + np.clip(la, -1.4844, 1.4844) / 2)) / (2 * np.pi)) * N - .5
lin = (M.astype(np.float32) / 255) ** 2.2; out = np.zeros((H * 2, N, 3), np.float32); y0 = np.clip(np.floor(y).astype(int), 0, N - 2); f = np.clip(y - y0, 0, 1)[:, None, None].astype(np.float32)
step = np.abs(np.gradient(y))
for j in range(H * 2):
    n = int(max(1, round(step[j]))); out[j] = lin[y0[j]] * (1 - f[j]) + lin[y0[j] + 1] * f[j] if n < 2 else lin[max(0, y0[j] - n // 2):y0[j] - n // 2 + n].mean(0)
day = (cv2.resize(out, (W, H), interpolation=cv2.INTER_AREA) ** (1 / 2.2) * 255)
day[int(H * (90 + 84.6) / 180):] = (236, 232, 228); a = cv2.imread('assets/earth_coast2.webp')[..., 2].astype(np.float32) - 128; D = np.sign(a) * (a / 127) ** 2 * 40   # km to the shore, land above 0
b, g, r = [day[..., i] for i in range(3)]; blue = (b > np.maximum(r, g) * 1.04) & (day.mean(2) < 150)
clean = (D > 9) & ~blue | (D > 39.5); clean |= (D > 3) & ~blue & (cv2.GaussianBlur((D > 9).astype(np.float32), (0, 0), 6) < .02)
_, ix = distance_transform_edt(~clean, return_indices=True); far = day[ix[0], ix[1]]; far = np.dstack([gaussian_filter(far[..., c], 1.6) for c in range(3)])
k = np.clip((D - 1) / 5, 0, 1) * (~(blue & (D < 39.5))); k = cv2.GaussianBlur(k.astype(np.float32), (0, 0), .6)[..., None]; far[D < -36] = (60, 52, 48)
o = (day * k + far * (1 - k)).clip(0, 255).astype('uint8'); cv2.imwrite('assets/earth_true.webp', o, [cv2.IMWRITE_WEBP_QUALITY, 82]); print(os.path.getsize('assets/earth_true.webp') >> 10, 'KB')
cv2.imwrite('/tmp/true.png', cv2.resize(o, (2048, 1024), interpolation=cv2.INTER_AREA)); cv2.imwrite('/tmp/true2.png', o[420:1120, 700:2100])
