"""Democratic Republic of the Congo: check the WGLC grid, and the lake test, against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py WGLC_FILE FLASHMAP_FILE lakes.geojson
  WGLC_FILE      the file fetch.py keeps
  FLASHMAP_FILE  FLASHMAP_Daily_CG_Strokes_2019_2025.nc from https://zenodo.org/records/18925362 (2.2 GB, CC BY 4.0):
                 ground strokes per day on 0.25 degree cells, from Vaisala's GLD360 network. Fetch it once, by hand.
  lakes.geojson  Natural Earth's lakes, as for test.py
Both are put on the same 0.25 degree cells (three by three WGLC cells make one) and compared for 2019-2025: by year, by
calendar month, and lake against the land within 100 km, as in test.py. FLASHMAP's lat and lon are the south-west corners of
its cells: with that reading the two maps correlate 0.96 on half-degree cells over Venezuela, with the other 0.85."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
BOX = 11.5, -14.0, 32.0, 6.0   # west, south, east, north: whole quarter degrees
RNG = np.random.default_rng(1)


def flashmap(path):
    """Ground strokes per (year, month, lat, lon) for 2019-2025 in BOX, and the south and west edges of the cells."""
    import netCDF4
    ds = netCDF4.Dataset(path)
    la, lo = np.array(ds['lat'][:]), np.array(ds['lon'][:])
    i, j = int(np.argmin(abs(la - BOX[1]))), int(np.argmin(abs(lo - BOX[0])))
    ny, nx = int((BOX[3] - BOX[1]) * 4), int((BOX[2] - BOX[0]) * 4)
    t = netCDF4.num2date(ds['time'][:], ds['time'].units)
    out = np.zeros((7, 12, ny, nx))
    for k in range(0, len(t), 285):                # the file is stored in blocks of 285 days
        blk = sum(np.nan_to_num(np.ma.filled(ds[v][k:k + 285, i:i + ny, j:j + nx], 0)) for v in ('CG_positive_stroke_count', 'CG_negative_stroke_count'))
        for q in range(blk.shape[0]):
            out[t[k + q].year - 2019, t[k + q].month - 1] += blk[q]
    return out, la[i:i + ny], lo[j:j + nx]


F, S, W = flashmap(sys.argv[2])
lat, lon, months, n, _ = read(sys.argv[1], box=BOX)
G = n.reshape(16, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))[9:]        # WGLC on the same cells, 2019-2025
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings):
    m = np.zeros(len(PTS), bool)
    for r in rings:
        m |= Path(r).contains_points(PTS)
    return m.reshape(X.shape)


cd = inside(BORDERS['CD']['rings'])
f, g = F[..., cd], G[..., cd]
print('inside the country, 2019-2025: FLASHMAP', round(f.sum() / 7 / KM2[cd].sum(), 1), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / KM2[cd].sum(), 2))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 3))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 3))
print('share of the year in each month, FLASHMAP:', np.round(f.sum(axis=(0, 2)) / f.sum(), 3))
print('share of the year in each month, WGLC:    ', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells, by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2), 'all years:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
r = g.sum(axis=(0, 1)) / np.maximum(f.sum(axis=(0, 1)), 1)
print('share cell by cell, 5th to 95th percentile:', np.round(np.percentile(r, [5, 50, 95]), 3))

shape, water = {}, np.zeros(X.shape, bool)
for ft in json.load(open(sys.argv[3]))['features']:
    geo = ft['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(11 < p[0][0][0] < 33 and -15 < p[0][0][1] < 7 for p in polys):
        m = inside([p[0] for p in polys])
        water |= m
        shape[ft['properties'].get('name')] = m


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km
    return out


def ratio(D, a, b):
    A, B = D[..., a].sum(axis=(1, 2)), D[..., b].sum(axis=(1, 2))
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / KM2[a].sum()) / (pick @ B / KM2[b].sum()), [2.5, 97.5])
    return f'{(A.sum() / KM2[a].sum()) / (B.sum() / KM2[b].sum()):.2f} | {lo:.2f}-{hi:.2f}'


print('| Lake | Cells | Land cells | FLASHMAP: times the land around | Range | WGLC, same cells and years | Range |\n|---|---|---|---|---|---|---|')
for name in ['Lake Tanganyika', 'Lake Albert', 'Lac Moeru', 'Lake Kivu']:
    L = shape[name]
    ring = within(L, 100) & ~water
    print(f'| {name} | {L.sum()} | {ring.sum()} | {ratio(F, L, ring)} | {ratio(G, L, ring)} |')
