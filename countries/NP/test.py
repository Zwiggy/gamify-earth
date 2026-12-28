"""Nepal: do the three belts, the west and the east, and the biggest cities get different amounts of lightning? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain), only to keep lake cells out of "land":
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
                 (it has no lake inside Nepal; the lakes it has nearby are in Tibet)
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); everything is run in it too, as a second opinion
The data is a count per day and cell of about 28 km north-south and 25 km east-west, so masts cannot be tested. Things 30 km
wide or more can. Nepal is only 150 to 250 km from south to north, so a column of cells holds only 4 to 10 cells.
1. Belts. Each column of cells (0.25 degrees of longitude) is split into a southern, a middle and a northern third by rank of
   latitude among its cells in Nepal, as in check.py. The middle and northern thirds are compared with the southern third.
   Control: the same with the cells of each column given thirds at random (1,000 times).
2. West and east. The east half is compared with the west half, split at the median longitude of the cells; and the same
   within the southern and within the northern third, because the east half lies further south. Control: the columns put
   into two groups of the same sizes at random (1,000 times).
3. Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away. Two controls:
   1,000 random places in Nepal (points drawn evenly over the country), and 1,000 random places in the same third as the city,
   because the land around a city in the hills takes in both the bright south and the dark north.
"Times" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from resampling the
seven years 2,000 times; it covers the difference between years only. For each row the control says how many random draws are
as far from 1 on the same side. Land means cells whose centre is in Nepal, India, China, Bangladesh or Bhutan and not on a lake."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 77.75, 24.75, 90.0, 32.0   # wider than fetch.py's box: the land 150 km around every place in Nepal
RNG = np.random.default_rng(1)
CITIES = [('Kathmandu', 27.71, 85.32), ('Pokhara', 28.21, 83.99), ('Biratnagar', 26.45, 87.27)]

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
FL = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
del n
lat, lon, months, w, _ = wglc.read(sys.argv[3], box=BOX)
assert abs(lat[0] - S[0] - 1 / 24) < 1e-6 and abs(lon[0] - W[0] - 1 / 24) < 1e-6   # three by three WGLC cells make one cell here
first = months[0][0]
WG = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))[2019 - first:2026 - first]
del w
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings):
    m = np.zeros(len(PTS), bool)
    for r in rings:
        m |= Path(r).contains_points(PTS)
    return m.reshape(X.shape)


NP = inside(BORDERS['NP']['rings'])
land = np.zeros(X.shape, bool)
for c in ('NP', 'IN', 'CN', 'BD', 'BT'):
    land |= inside(BORDERS[c]['rings'])
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        land &= ~inside([p[0] for p in polys])
print('cells in Nepal:', int(NP.sum()), '| land cells in Nepal:', int((NP & land).sum()))
cols = [j for j in range(X.shape[1]) if NP[:, j].any()]
print('cells per column in Nepal: fewest', min(NP[:, j].sum() for j in cols), 'most', max(NP[:, j].sum() for j in cols), '| columns', len(cols))
cell_ew = 111.19 * .25 * np.cos(np.radians(Y[NP]))
print(f'cell size in Nepal: {111.19 * .25:.1f} km north-south, {cell_ew.min():.1f} to {cell_ew.max():.1f} km east-west')


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def ratio(G, a, b):
    return (G[:, a].sum() / KM2[a].sum()) / (G[:, b].sum() / KM2[b].sum())


def row(name, a, b, G):
    A, B = G[:, a].sum(1), G[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.3f} | {b.sum()} | {B.sum() / kb / 7:.3f} | {ratio(G, a, b):.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 | {yrs.min():.2f}-{yrs.max():.2f} |', flush=True)


HEAD = '| Test | Cells | Strokes per km2 a year | Cells compared with | Strokes per km2 a year | Times | Range | Years above 1 | Lowest and highest year |\n|---|---|---|---|---|---|---|---|---|'


def thirds(order):
    """order: for each column, the list of its Nepal cells (row numbers) in the order that decides the thirds."""
    t = np.full(X.shape, -1)
    for j, ii in order.items():
        for k, i in enumerate(ii):
            t[i, j] = 3 * k // len(ii)
    return t


T = thirds({j: list(np.where(NP[:, j])[0]) for j in cols})
mid = float(np.median(X[NP]))
west, east = NP & (X < mid), NP & (X >= mid)
TESTS = {'middle third against southern third': (T == 1, T == 0), 'northern third against southern third': (T == 2, T == 0),
         f'east half against west half (split at {mid:.3f} E)': (east, west),
         'east against west, southern third only': ((T == 0) & east, (T == 0) & west),
         'east against west, northern third only': ((T == 2) & east, (T == 2) & west)}
CM = {}
for name, y, x in CITIES:
    CM[name] = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
for G, label in ((FL, 'FLASHMAP, ground strokes 2019-2025'), (WG, 'WGLC (WWLLN network), strokes 2019-2025, same cells')):
    print('\n' + label + '\n' + HEAD)
    for name, (a, b) in list(TESTS.items()) + list(CM.items()):
        row(name, a, b, G)
print('\nlatitude of the cell centres, middle of each third:', [float(np.median(Y[T == k])) for k in range(3)])


def third_of(y, x):
    """The third of the Nepal cell whose centre is nearest (a border city's own cell can lie in the next country)."""
    d = np.where(NP, np.hypot(Y - y, (X - x) * np.cos(np.radians(y))), 9)
    return int(T.ravel()[int(d.argmin())])


for name, y, x in CITIES:
    print(f'{name}: the nearest Nepal cell is in third {third_of(y, x)} (0 south, 2 north)')

# Controls.
print('\nCONTROLS (percentiles 2.5, 5, 50, 95, 97.5; then how many of 1,000 are as far from 1 on the same side)')


def report(name, c, vals):
    out = []
    for k, G in enumerate(('FLASHMAP', 'WGLC')):
        v = vals[k]
        far = int((c[k] >= v).sum()) if v >= 1 else int((c[k] <= v).sum())
        out.append(f'{G} {v:.2f}: control {np.round(np.percentile(c[k], [2.5, 5, 50, 95, 97.5]), 2)}, as far: {far} of 1000')
    print(f'{name}: ' + ' | '.join(out))


bc = {k: [] for k in TESTS}
for _ in range(1000):
    Tr = thirds({j: list(RNG.permutation(np.where(NP[:, j])[0])) for j in cols})
    gc = RNG.permutation(cols)
    wr = np.zeros(X.shape, bool)
    wr[:, gc[:len(set(np.where(west)[1]))]] = True
    wr &= NP
    er = NP & ~wr
    rand = {'middle third against southern third': (Tr == 1, Tr == 0), 'northern third against southern third': (Tr == 2, Tr == 0),
            list(TESTS)[2]: (er, wr), 'east against west, southern third only': ((T == 0) & er, (T == 0) & wr),
            'east against west, northern third only': ((T == 2) & er, (T == 2) & wr)}
    for k, (a, b) in rand.items():
        bc[k].append((ratio(FL, a, b), ratio(WG, a, b)))
for k, (a, b) in TESTS.items():
    report(k, np.array(bc[k]).T, (ratio(FL, a, b), ratio(WG, a, b)))
print('(belts: thirds given at random within each column; west and east: columns put into two groups at random)')

rings = [Path(p) for p in BORDERS['NP']['rings']]


def control(third=None):
    out = []
    while len(out) < 1000:
        x, y = RNG.uniform(W[0], W[-1] + .25), RNG.uniform(S[0], S[-1] + .25)
        if not any(p.contains_point((x, y)) for p in rings):
            continue
        if third is not None:
            i, j = int((y - S[0]) // .25), int((x - W[0]) // .25)
            if not NP[i, j] or T[i, j] != third:
                continue
        a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
        if a.any() and b.any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(out).T


CC = {'all': control()}
for k in range(3):
    CC[k] = control(k)
for name, y, x in CITIES:
    a, b = CM[name]
    report(f'{name}, random places anywhere in Nepal', CC['all'], (ratio(FL, a, b), ratio(WG, a, b)))
    report(f'{name}, random places in the same third ({third_of(y, x)})', CC[third_of(y, x)], (ratio(FL, a, b), ratio(WG, a, b)))
