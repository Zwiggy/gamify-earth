"""Spain as a whole: cities, the highest peak of each main range, and the islands, in both world networks, 2019-2025.
usage: python3 test_country.py FLASHMAP_FILE WGLC_FILE LAKES      (needs netCDF4, numpy, matplotlib)
For a point: the land cells within 25 km against the land 50 to 150 km away. For an island: its cells against the sea within 100 km.
The range comes from resampling the seven years 2,000 times. The chance figures are made by tools/moved.py, with the same circles:
  python3 tools/moved.py places  ES FLASHMAP_FILE WGLC_FILE LAKES 'Name,lat,lon' ...
  python3 tools/moved.py islands ES FLASHMAP_FILE WGLC_FILE LAKES 'Mallorca,39.62,2.98' 'Ibiza,38.98,1.41'
The list: the seven biggest city areas, and the top of each big mountain range."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [H, H + '/../../tools']
from common import BORDERS
import fetch, wglc
CITY = [('Madrid', 40.42, -3.70), ('Barcelona', 41.39, 2.17), ('Valencia', 39.47, -.38), ('Seville', 37.39, -5.99), ('Zaragoza', 41.65, -.89), ('Málaga', 36.72, -4.42), ('Bilbao', 43.26, -2.93)]
PEAK = [('Aneto (Pyrenees)', 42.63, .66), ('Torre Cerredo (Cantabrian range)', 43.20, -4.85), ('Moncayo (Iberian range)', 41.79, -1.84), ('Peñarroya (Maestrazgo)', 40.39, -.66), ('Peñalara (Central range)', 40.85, -3.96), ('Mulhacén (Sierra Nevada)', 37.05, -3.31)]
ISLE = [('Mallorca', 39.62, 2.98), ('Ibiza', 38.98, 1.41)]
b = fetch.BOX
BOX = b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2
S, W, days, n = fetch.read(sys.argv[1], box=BOX)
yr = np.array([int(str(d)[:4]) for d in days])
YEARS = range(2019, 2026)
F = np.array([n[yr == y].sum(0) for y in YEARS], float)
_, _, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = np.array([w[[k for k, m in enumerate(months) if m[0] == y]].sum(0).reshape(len(S), 3, len(W), 3).sum((1, 3)) for y in YEARS])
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
for f in json.load(open(sys.argv[3], encoding='utf-8'))['features']:
    g = f['geometry']
    water |= inside([p[0] for p in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates'])])
land = ground & ~water
pick = np.random.default_rng(1).integers(0, 7, (2000, 7))


def row(name, a, c):
    for T, net in ((F, 'FLASHMAP'), (G, 'WGLC')):
        A, C = T[:, a].sum(1), T[:, c].sum(1)
        ka, kc = KM2[a].sum(), KM2[c].sum()
        r = (A[pick].sum(1) / ka) / (C[pick].sum(1) / kc)
        with np.errstate(divide='ignore'):
            up = int((A / ka > C / kc).sum())
        print(f'| {name} | {net} | {a.sum()} | {A.sum() / ka / 7:.2f} | {c.sum()} | {C.sum() / kc / 7:.2f} | {A.sum() / ka / (C.sum() / kc):.2f} | {np.percentile(r, 2.5):.2f}-{np.percentile(r, 97.5):.2f} | {up} of 7 |')


def dist(y, x):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y)))


print('| Place | Network | Cells | Strokes per km² a year | Cells around | Strokes per km² a year | Times the area around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|---|')
for L in (CITY, PEAK):
    A = C = np.zeros(X.shape, bool)
    for name, y, x in L:
        d = dist(y, x)
        a, c = (d <= 25) & land, (d >= 50) & (d <= 150) & land
        row(name, a, c)
        A, C = A | a, C | c
    row('All seven cities together' if L is CITY else 'All six peaks together', A, C & ~A)
for name, y, x in ISLE:
    a = inside([r for r in BORDERS['ES']['rings'] if Path(np.array(r)[:, :2]).contains_point((x, y))])
    c = np.zeros(X.shape, bool)
    for yy, xx in zip(Y[a], X[a]):
        c |= dist(yy, xx) <= 100
    row(name, a, c & ~ground)

# groups: how often do as many random places on Spanish land, taken together, differ as much?
home = np.argwhere(inside(BORDERS['ES']['rings']) & land)
home = home[W[home[:, 1]] > -12]  # not the Canary Islands, which are nearly empty
rng = np.random.default_rng(2)
C2 = {}
for i, j in home:
    d = dist(Y[i, j], X[i, j])
    C2[i, j] = (d <= 25) & land, (d >= 50) & (d <= 150) & land
print('\n| Group | Network | Times the land around | Middle of 1,000 random groups | 95 % between | Random groups as high |\n|---|---|---|---|---|---|')
for L, name in ((CITY, 'All seven cities together'), (PEAK, 'All six peaks together')):
    def pooled(M):
        a, c = np.any([m[0] for m in M], 0), np.any([m[1] for m in M], 0)
        c &= ~a
        return [(T.sum(0)[a].sum() / KM2[a].sum()) / (T.sum(0)[c].sum() / KM2[c].sum()) for T in (F, G)]
    M = []
    for _, y, x in L:
        d = dist(y, x)
        M.append(((d <= 25) & land, (d >= 50) & (d <= 150) & land))
    real = pooled(M)
    R = np.array([pooled([C2[tuple(home[k])] for k in rng.choice(len(home), len(L), replace=False)]) for _ in range(1000)])
    for k, net in enumerate(('FLASHMAP', 'WGLC')):
        r = R[:, k]
        print(f'| {name} | {net} | {real[k]:.2f} | {np.median(r):.2f} | {np.percentile(r, 2.5):.2f}-{np.percentile(r, 97.5):.2f} | {(r >= real[k]).sum()} of 1000 |')
