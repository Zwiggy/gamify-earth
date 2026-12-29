"""Australia: does the land get more lightning than the sea next to it? In two networks and two periods. Needs netCDF4, numpy, matplotlib.
usage: python3 land_sea.py FLASHMAP_FILE WGLC_FILE
skyecraft92's test (second-map/test.py) repeated on the main map's data. Half-degree cells wholly on land are paired with a cell wholly
off it, on the same latitude and one or two cells away, each cell used once, 39.75 to 12.25 S. Chance: swap land and sea at random
within each pair, 10,000 times. FLASHMAP's cells are 0.25 degree and WGLC's 1/12; both are summed to half a degree."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '..', '..', 'tools')]
from common import BORDERS
import fetch, wglc
lat, lon = np.arange(-39.75, -12, .5), np.arange(112.25, 155, .5)
BOX = 112, -40, 155, -12
x, y = np.meshgrid(lon, lat)


def inside(x, y):
    m = np.zeros(x.size, bool)
    for r in BORDERS['AU']['rings']:
        m |= Path(np.array(r)[:, :2]).contains_points(np.c_[x.ravel(), y.ravel()])
    return m.reshape(x.shape)


T = -.2, -.1, 0, .1, .2
cover = np.mean([inside(x + a, y + b) for a in T for b in T], axis=0)
pairs, used = [], set()
for a, b in zip(*np.where(cover == 1)):
    for d in (-1, 1, -2, 2):
        c = b + d
        if 0 <= c < len(lon) and cover[a, c] == 0 and (a, b) not in used and (a, c) not in used:
            pairs.append((a, b, c))
            used |= {(a, b), (a, c)}
            break
a, b, c = np.array(pairs).T
km2 = (111.19 * .5) ** 2 * np.cos(np.radians(lat))[:, None]
_, _, days, n = fetch.read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
F = np.array([n[yr == k].sum(0) for k in range(2019, 2026)], float).reshape(7, len(lat), 2, len(lon), 2).sum((2, 4)) / km2
_, _, M, g, _ = wglc.read(sys.argv[2], box=BOX)
my = np.array([q[0] for q in M])
H = lambda ys: np.array([g[my == k].sum(0).reshape(len(lat), 6, len(lon), 6).sum((1, 3)) for k in ys]) / km2
rng = np.random.default_rng(1)
print('| Network and years | Pairs | Land, strokes per km² a year | Sea | Land for one at sea | 95 % of chance | Highest of 10,000 | By year |\n|---|---|---|---|---|---|---|---|')
for name, v in (('FLASHMAP 2019-2025', F), ('WGLC 2019-2025', H(range(2019, 2026))), ('WGLC 2010-2018', H(range(2010, 2019)))):
    L, Z = v[:, a, b], v[:, a, c]
    l, z = L.mean(0), Z.mean(0)
    s = rng.integers(0, 2, (10000, len(a))).astype(bool)
    r = np.where(s, l, z).mean(1) / np.where(s, z, l).mean(1)
    e = L.mean(1) / Z.mean(1)
    print(f'| {name} | {len(a)} | {l.mean():.2f} | {z.mean():.2f} | **{l.mean() / z.mean():.2f}** | {np.quantile(r, .025):.2f}-{np.quantile(r, .975):.2f} | {r.max():.2f} | {e.min():.2f} to {e.max():.2f} |')
