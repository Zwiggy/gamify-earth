"""Places against the land around them, year by year, in both world networks, 2019-2025. Needs netCDF4, numpy, matplotlib.
usage: python3 tools/around.py CC FLASHMAP_FILE WGLC_FILE LAKES 'Name,lat,lon' ... [= 'Name of the group'] 'Name,lat,lon' ...
The land cells within 25 km of each point against the land 50 to 150 km away. '= Name' closes a group: the mean of its
places' ratios is set against the mean of as many random places on the country's land, 1,000 times. (The mean of ratios, not all cells
pooled: pooled, one place in a bright region would outweigh the rest.) The range comes from resampling the years.
For each place against chance, run tools/moved.py places with the same list."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
ROOT = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), '..')
CC, ff, wf, lf = sys.argv[1:5]
sys.path[:0] = [os.path.join(ROOT, 'tools'), os.path.join(ROOT, 'countries', CC, 'world'), os.path.join(ROOT, 'countries', CC)]
from common import BORDERS
import fetch, wglc
b = fetch.BOX
BOX = b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2
S, W, days, n = fetch.read(ff, box=BOX)
yr = np.array([d.year for d in days])
F = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)
_, _, months, w, _ = wglc.read(wf, box=BOX)
G = np.array([w[[k for k, m in enumerate(months) if m[0] == y]].sum(0).reshape(len(S), 3, len(W), 3).sum((1, 3)) for y in range(2019, 2026)])
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
P = np.c_[X.ravel(), Y.ravel()]


def inside(rings):
    m = np.zeros(len(P), bool)
    for r in rings:
        m |= Path(np.array(r)[:, :2]).contains_points(P)
    return m.reshape(X.shape)


ground = inside([r for c in BORDERS.values() for r in c['rings']])
water = np.zeros(X.shape, bool)
for f in json.load(open(lf, encoding='utf-8'))['features']:
    g = f['geometry']
    water |= inside([p[0] for p in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates'])])
land = ground & ~water
home = np.argwhere(inside(BORDERS[CC]['rings']) & land)
rng = np.random.default_rng(1)
pick = rng.integers(0, 7, (2000, 7))


def masks(y, x):
    d = np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y)))
    return (d <= 25) & land, (d >= 50) & (d <= 150) & land


def ratio(T, a, c):
    return (T[..., a].sum(-1) / KM2[a].sum()) / (T[..., c].sum(-1) / KM2[c].sum())


def row(name, a, c):
    for T, net in ((F, 'FLASHMAP'), (G, 'WGLC')):
        r = ratio(T[pick].sum(1), a, c)
        with np.errstate(divide='ignore', invalid='ignore'):
            up = int((ratio(T, a, c) > 1).sum())
        print(f'| {name} | {net} | {a.sum()} | {T[:, a].sum() / KM2[a].sum() / 7:.3g} | {c.sum()} | {T[:, c].sum() / KM2[c].sum() / 7:.3g} | {ratio(T.sum(0), a, c):.2f} | {np.percentile(r, 2.5):.2f}-{np.percentile(r, 97.5):.2f} | {up} of 7 |')


print('| Place | Network | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|---|')
M, groups = [], []
for arg in sys.argv[5:]:
    if arg.startswith('='):
        groups.append((arg[1:].strip(), M))
        M = []
        continue
    name, y, x = arg.split(',')
    a, c = masks(float(y), float(x))
    if a.any():
        row(name, a, c)
        M.append((a, c))
    else:
        print(f'| {name} | both | 0 | | | | not testable | | |')
if groups:
    print('\n| Group | Network | Mean of times the land around | Middle of 1,000 random groups | 95 % between | Random groups as far from 1, same side |\n|---|---|---|---|---|---|')
def mean(M):
    return [np.mean([ratio(T.sum(0), *m) for m in M]) for T in (F, G)]


ALL = [masks(Y[tuple(h)], X[tuple(h)]) for h in home[rng.choice(len(home), min(len(home), 1500), replace=False)]] if groups else []
ALL = np.array([mean([m]) for m in ALL if all(T.sum(0)[m[1]].sum() for T in (F, G))])
for name, M in groups:
    R = np.array([ALL[rng.choice(len(ALL), len(M), replace=False)].mean(0) for _ in range(1000)])
    for v, r, net in zip(mean(M), R.T, ('FLASHMAP', 'WGLC')):
        print(f'| {name} | {net} | {v:.2f} | {np.median(r):.2f} | {np.percentile(r, 2.5):.2f}-{np.percentile(r, 97.5):.2f} | {int((r <= v).sum() if v < 1 else (r >= v).sum())} of 1000 |')
