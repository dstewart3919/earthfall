"""Two runs of the tour side by side: python3 test/delta.py before after     time per frame, and how far the pictures differ (of 255).
Writes shots/delta_<before>_<after>.txt too. With BASE=before2 (the same build again) the last column shows the difference a mere second run makes."""
import json, os, sys
import numpy as np
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
a, b = sys.argv[1:3]
A, B = [json.load(open(f'shots/tour_{x}.json')) for x in (a, b)]
base, out, sa, sb, by = os.environ.get('BASE'), [], 0, 0, {}
def far(x, y, n):
    p = [f'shots/t_{k}_{n}.png' for k in (x, y)]
    if not all(map(os.path.exists, p)): return None
    u, v = [np.asarray(Image.open(f).convert('RGB')).astype(int) for f in p]
    d = np.abs(u - v)
    return d.mean(), d.max(), (d.max(2) > 12).mean() * 100
for n in A:
    if n not in B: continue
    x, y = [k[n]['picture'] + k[n]['work'] for k in (A, B)]
    sa += x; sb += y
    d, z = far(a, b, n), far(a, base, n) if base else None
    out.append(f'{n:18s} {x:7.1f} -> {y:7.1f} ms {100 * (y / x - 1):+6.1f}%' + (f'   mean {d[0]:6.3f} max {d[1]:3d} over12 {d[2]:6.3f}%' if d else '') + (f'   (same build: {z[0]:.3f} {z[1]} {z[2]:.3f}%)' if z else ''))
    for k, r in ((0, A[n]), (1, B[n])):
        for f in r['functions']:
            by.setdefault(f['name'], [0, 0])[k] += f['own'] / r['n']
out.append(f'ALL {sa:.0f} -> {sb:.0f} ms {100 * (sb / sa - 1):+.1f}%\n\nby part, added up over all stops:')
for k, (x, y) in sorted(by.items(), key=lambda t: -max(t[1]))[:32]: out.append(f'{x:9.1f} -> {y:9.1f} ms {100 * (y / x - 1) if x else 0:+6.1f}%  {k}')
open(f'shots/delta_{a}_{b}.txt', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
