"""Germany: is it the mast, or the hill it stands on? Added in review. Needs netCDF4, numpy, matplotlib and pillow (to read height pictures).
usage: python3 hills.py FOLDER tall.json HEIGHTS        (FOLDER and tall.json as for test.py; HEIGHTS is a folder for the height tiles)
Heights: Terrain Tiles on AWS, open, no key, https://registry.opendata.aws/terrain-tiles/ , zoom 8, about 400 m a dot in Germany.
test.py compares each mast cell with the cells 3 to 9 km around it. This does the same with 2,000 sets of cells that hold no listed
structure: first picked anywhere in Germany, then picked so that each stands as high above its surroundings as the mast cell it
replaces (top of the cell, less the mean of the tops around it) and at a like height above the sea. If the hill does it, the hill
sets come out as high as the masts."""
import io, json, math, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from matplotlib.path import Path
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
folder, tall, tiles = sys.argv[1:4]
src = open(os.path.join(HERE, 'test.py')).read()
sys.argv = ['test.py', folder, tall]
exec(src[:src.index("print('months'")].replace('__file__', repr(os.path.join(HERE, 'test.py'))))   # its data, cells() and moves()
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
CC = os.environ.get('CC', 'DE')
RNG = np.random.default_rng(1)
Z, n = 8, 256 * 2 ** 8
os.makedirs(tiles, exist_ok=True)


def tile(xy):
    p = f'{tiles}/{Z}-{xy[0]}-{xy[1]}.png'
    if not os.path.exists(p):
        b = urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{xy[0]}/{xy[1]}.png', timeout=60).read()
        open(p, 'wb').write(b)
    a = np.array(Image.open(p).convert('RGB')).astype(float)
    return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768


px = lambda lo: (lo + 180) / 360 * n
py = lambda la: (1 - np.arcsinh(np.tan(np.radians(la))) / math.pi) / 2 * n
la, lo = np.array(lat, float), np.array(lon, float)
tx, ty = range(int(px(lo[0] - .1)) // 256, int(px(lo[-1] + .1)) // 256 + 1), range(int(py(la.max() + .1)) // 256, int(py(la.min() - .1)) // 256 + 1)
with ThreadPoolExecutor(4) as ex:
    got = list(ex.map(tile, [(x, y) for y in ty for x in tx]))
H = np.block([[got[r * len(tx) + c] for c in range(len(tx))] for r in range(len(ty))])
ox, oy = tx[0] * 256, ty[0] * 256
top = np.array([[H[int(py(a + .025)) - oy:int(py(a - .025)) - oy + 1, int(px(b - .025)) - ox:int(px(b + .025)) - ox + 1].max() for b in lo] for a in la])

T = [t for t in T if t[0] >= float(os.environ.get('LOWEST', 150))] if CC != 'DE' else T
every = cells([t[2] for t in T])
taken = np.zeros(F.shape[1:], bool); taken[every[:, 0], every[:, 1]] = True
X, Y = np.meshgrid(lo, la)
home = np.zeros(X.size, bool)
for r in BORDERS[CC]['rings']:
    home |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
home = home.reshape(X.shape)
home[:12] = home[-12:] = False; home[:, :12] = home[:, -12:] = False
tot, M = F.sum(0).astype(float), moves(3, 9)
num, den, hs = np.zeros(tot.shape), np.zeros(tot.shape), np.zeros(tot.shape)
for dy, dx in M:                                       # mean of the cells 3 to 9 km away that hold no listed structure
    f = np.roll(~taken, (-dy, -dx), (0, 1))
    num += np.roll(tot, (-dy, -dx), (0, 1)) * f; hs += np.roll(top, (-dy, -dx), (0, 1)) * f; den += f
near, rise = num / den, top - hs / den
free = np.argwhere(home & ~taken)
fr, ft = rise[free[:, 0], free[:, 1]], top[free[:, 0], free[:, 1]]
val = lambda C: tot[C[:, 0], C[:, 1]].sum() / near[C[:, 0], C[:, 1]].sum()
allv = tot / near
print('cells in the country with no listed structure:', len(free), '| all of them together:', round(val(free), 3))
q = np.percentile(fr, [0, 25, 50, 75, 90, 97, 100])
print('strokes against the cells around, by how far the cell stands above them:', '; '.join(f'{a:.0f} to {b:.0f} m: {val(free[(fr >= a) & (fr <= b)]):.3f}' for a, b in zip(q, q[1:])))
print('| Cells that hold | Cells | Times the cells around | Middle rise | Random cells: middle, 95 % | As high | Hills like theirs: middle, 95 % | As high |\n|---|---|---|---|---|---|---|---|')
GROUPS = [('a mast or tower of 200 m or more', lambda t: t[0] >= 200 and t[1] != 'chimney'), ('a mast or tower of 150 to 200 m', lambda t: 150 <= t[0] < 200 and t[1] != 'chimney'),
          ('a chimney of 150 m or more', lambda t: t[0] >= 150 and t[1] == 'chimney'), ('any of these, 200 m or more', lambda t: t[0] >= 200)]
for name, keep in GROUPS:
    C = cells([t[2] for t in T if keep(t)])
    if not len(C):
        continue
    C = C[home[C[:, 0], C[:, 1]]]
    real = val(C)
    rnd = np.array([val(free[RNG.integers(0, len(free), len(C))]) for _ in range(2000)])
    like = [np.argsort(abs(fr - rise[i, j]) / 10 + abs(ft - top[i, j]) / 50)[:40] for i, j in C]       # 40 cells on a like hill for each
    hill = np.array([val(free[[RNG.choice(l) for l in like]]) for _ in range(2000)])
    pr = lambda a: f'{np.median(a):.3f}, {np.percentile(a, 2.5):.3f}-{np.percentile(a, 97.5):.3f} | {int((a >= real).sum())} of 2000'
    print(f'| {name} | {len(C)} | {real:.3f} | {np.median(rise[C[:, 0], C[:, 1]]):.0f} m | {pr(rnd)} | {pr(hill)} |', flush=True)
