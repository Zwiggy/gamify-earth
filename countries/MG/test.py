"""Madagascar: do big cities, and the coasts, get a different amount of lightning from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); used only to see whether a second network finds the same coasts
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
Waters: the cells whose centre is on the water, against the land cells within 100 km.
Coasts: land cells whose centre is within 50 km of a sea cell's centre, against land cells further in. East and west are split
at the middle of the land in each row of cells: coast cells east of it are the east coast, west of it the west coast, and each
is compared with the inland cells on its own side.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. How much a place with no city differs
from the land around it is shown by the control at the end: the city test on 1,000 random places in Madagascar. Sea cells are
never used: only cells whose centre is inside Madagascar's border count as land (other land, such as Mayotte, is much more than 150 km away)."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import BOX, read
import wglc
RNG = np.random.default_rng(1)
CITIES = [('Antananarivo', -18.91, 47.53), ('Toamasina', -18.15, 49.40), ('Antsirabe', -19.87, 47.03), ('Fianarantsoa', -21.45, 47.09),
          ('Mahajanga', -15.72, 46.32), ('Toliara', -23.35, 43.67), ('Antsiranana', -12.28, 49.29)]
WATERS = ['Lac Alaotra']

S, W, days, n = read(sys.argv[1])
yr = np.array([d.year for d in days])
G = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]
RINGS = BORDERS['MG']['rings']


def inside(rings, pts=PTS):
    m = np.zeros(len(pts), bool)
    for r in rings:
        m |= Path(r).contains_points(pts)
    return m


land = inside(RINGS).reshape(X.shape)
sea = ~land
shape, water = {}, np.zeros(X.shape, bool)
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        m = inside([p[0] for p in polys]).reshape(X.shape)
        water |= m
        if f['properties'].get('name'):
            shape[f['properties']['name']] = m
land &= ~water


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


def test(name, a, b, g=G):
    if not a.sum():
        print(f'| {name} | 0 | - | - | - | - | - | - |', flush=True)
        return None
    A, B = g[:, a].sum(1), g[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    t = (A.sum() / ka) / (B.sum() / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {t:.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return t


print('| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|')
got = {}
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for name, y, x in CITIES:
    a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    got[name] = test(name, a, b)
    ca |= a
    cb |= b
got['All seven cities together'] = test('All seven cities together', ca, cb & ~ca)
for name in WATERS:
    L = shape[name]
    got[name] = test(name, L, within(L, 100) & land)

coast = within(sea, 50) & land
deep = land & ~coast
mid = np.array([X[i][land[i]].mean() if land[i].any() else np.nan for i in range(X.shape[0])])[:, None]
east, west = X >= mid, X < mid
COASTS = [('East coast (land within 50 km of the sea)', coast & east, deep & east),
          ('West coast (land within 50 km of the sea)', coast & west, deep & west),
          ('Whole coast (land within 50 km of the sea)', coast, deep)]
# A coast cell can be partly sea, and the sea gets less lightning. So the coasts again, keeping only the cells whose four corners
# are all on land.
whole = np.ones(X.shape, bool)
for dx in (-.125, .125):
    for dy in (-.125, .125):
        whole &= inside(RINGS, np.c_[X.ravel() + dx, Y.ravel() + dy]).reshape(X.shape)
COASTS += [('East coast, cells wholly on land', coast & east & whole, deep & east),
           ('West coast, cells wholly on land', coast & west & whole, deep & west)]
for name, a, b in COASTS:
    test(name, a, b)

# Control: the city test on 1,000 random places inside Madagascar. It shows how much a place differs from the land around it
# when there is no city: the ranges above only cover the difference between years, not this. Madagascar has only some 800
# land cells, so the places are random points, not cell centres.
r = []
while len(r) < 1000:
    p = np.c_[RNG.uniform(BOX[0], BOX[2], 1), RNG.uniform(BOX[1], BOX[3], 1)]
    if not inside(RINGS, p)[0]:
        continue
    x, y = p[0]
    a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    if a.sum() and b.sum():
        r.append((G[:, a].sum() / KM2[a].sum()) / (G[:, b].sum() / KM2[b].sum()))
r = np.array(r)
print('control, 1,000 random places: percentiles 2.5, 5, 25, 50, 75, 95, 97.5 of "times the land around":', np.round(np.percentile(r, [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
for name, t in got.items():
    if t is None:
        continue
    k = int((r >= round(t, 2) - 1e-9).sum()) if t >= 1 else int((r <= round(t, 2) + 1e-9).sum())
    print(f'{name} {t:.2f}: random places {"at or above" if t >= 1 else "at or below"} it: {k} of 1000')

# The coasts seen by a second network, WGLC (WWLLN): same cells, same years. If it finds the same contrast, the contrast is
# not something of FLASHMAP's network alone.
lat, lon, months, w, _ = wglc.read(sys.argv[3], box=BOX)
Gw = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))[2019 - months[0][0]:2026 - months[0][0]]
print('the same coasts in WGLC:')
for name, a, b in COASTS:
    test(name, a, b, Gw)
