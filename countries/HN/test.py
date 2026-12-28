"""Honduras: do the coasts, the Bay Islands and the biggest cities get a different amount of lightning from what is around them?
Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); used only to see whether a second network finds the same
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Land is a cell whose centre is inside the project's border of Honduras, Guatemala, El Salvador, Nicaragua, Belize, Mexico or
Costa Rica and not on a lake. Sea is a cell whose centre is in no country and not on a lake. Sea cells are never land.
Cities, and the place where Lake Yojoa is: the cells whose centre is within 25 km of the centre, against the land cells 50 to
150 km away. Lake Yojoa is not in Natural Earth's lakes, so it cannot be tested as a water; its place is tested like a city.
Caribbean coast: Honduran land cells within 50 km of a Caribbean sea cell (all sea that is not Pacific), against Honduran land
cells more than 50 km from any sea and north of 14 N (the land further in).
Pacific side: Honduran land cells within 50 km of a Pacific sea cell (sea south of 14.5 N and west of 86 W: the Gulf of Fonseca
and the ocean),
against Honduran land cells 50 to 150 km from that sea (the land north of it).
A coast cell can be partly sea, so both coasts are tested again with only the cells whose four corners are on land.
Bay Islands: the 0.25 degree cells the border line of Roatan or Guanaja passes through (no cell has its centre on them),
against the sea cells within 100 km of those cells.
"Times the area around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. Two controls show how much a place
differs from what is around it with nothing special there:
  1,000 random places in Honduras, points drawn evenly over the country, with the city test;
  1,000 made-up Bay Islands: the outlines of Roatan and Guanaja, moved together to random places at sea at least 50 km from
  land, with the island test.
Everything is run again in WGLC (WWLLN network), on the same cells and years."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = -91.0, 11.5, -81.5, 18.0   # wider than fetch.py's box, so that the land 150 km around every place in Honduras is read
RNG = np.random.default_rng(1)
CITIES = [('Tegucigalpa', 14.07, -87.19), ('San Pedro Sula', 15.50, -88.03), ('La Ceiba', 15.76, -86.78),
          ('Choluteca', 13.30, -87.19), ('Comayagua', 14.46, -87.64)]
YOJOA = 14.87, -87.98

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
G = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
lat, lon, months, w, _ = wglc.read(sys.argv[3], box=BOX)
GW = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))[2019 - months[0][0]:2026 - months[0][0]]
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings, pts=PTS):
    m = np.zeros(len(pts), bool)
    for r in rings:
        m |= Path(r).contains_points(pts)
    return m.reshape(X.shape) if pts is PTS else m


RINGS = BORDERS['HN']['rings']
MAIN = max(RINGS, key=len)
ISLES = [r for r in RINGS if r is not MAIN]
hn = inside(RINGS)
land = np.zeros(X.shape, bool)
for c in ('HN', 'GT', 'SV', 'NI', 'BZ', 'MX', 'CR'):
    land |= inside(BORDERS[c]['rings'])
water = np.zeros(X.shape, bool)
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] + .25 and S[0] < p[0][0][1] < S[-1] + .25 for p in polys):
        water |= inside([p[0] for p in polys])
sea = ~land & ~water
land &= ~water
hn &= ~water


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


def on_line(rings):
    """Cells of this 0.25 degree grid that a ring's line passes through, found by walking each edge in steps of 0.005 degrees."""
    m = np.zeros(X.shape, bool)
    for r in rings:
        p = np.array(r, float)
        for (x1, y1), (x2, y2) in zip(p, np.roll(p, -1, 0)):
            t = np.linspace(0, 1, int(max(abs(x2 - x1), abs(y2 - y1)) / .005) + 2)
            i = np.floor((y1 + t * (y2 - y1) - S[0]) * 4 + 1e-9).astype(int)
            j = np.floor((x1 + t * (x2 - x1) - W[0]) * 4 + 1e-9).astype(int)
            ok = (i >= 0) & (i < X.shape[0]) & (j >= 0) & (j < X.shape[1])
            m[i[ok], j[ok]] = True
    return m


def ratio(a, b, g=G):
    return (g[:, a].sum() / KM2[a].sum()) / (g[:, b].sum() / KM2[b].sum())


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


ROWS = []
for name, y, x in CITIES + [('The place of Lake Yojoa (not a water in Natural Earth)', *YOJOA)]:
    ROWS.append((name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land, 'place'))
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for _, a, b, _ in ROWS[:len(CITIES)]:
    ca |= a
    cb |= b
ROWS.append(('All five cities together', ca, cb & ~ca, 'place'))

pacif = sea & (Y <= 14.5) & (X < -86)      # the Gulf of Fonseca and the Pacific; Nicaragua's Caribbean coast is east of 84 W
carib = sea & ~pacif
whole = np.ones(X.shape, bool)
for dx in (-.125, .125):
    for dy in (-.125, .125):
        whole &= inside(BORDERS['HN']['rings'], np.c_[PTS[:, 0] + dx, PTS[:, 1] + dy]).reshape(X.shape)
cc = hn & within(carib, 50)
deep = hn & ~within(sea, 50) & (Y > 14)
pc = hn & within(pacif, 50)
north = hn & within(pacif, 150) & ~within(pacif, 50)
ROWS += [('Caribbean coast (Honduran land within 50 km of the Caribbean)', cc, deep, 'coast'),
         ('Caribbean coast, cells wholly on land', cc & whole, deep, 'coast'),
         ('Pacific side (Honduran land within 50 km of the Gulf of Fonseca or the ocean)', pc, north, 'coast'),
         ('Pacific side, cells wholly on land', pc & whole, north, 'coast')]
isle = on_line(ISLES)
ROWS.append(('Bay Islands (Roatan and Guanaja) against sea within 100 km', isle, within(isle, 100) & sea & ~isle, 'island'))
print('Pacific side cells (centre):', [(round(float(a), 3), round(float(b), 3)) for a, b in zip(Y[pc], X[pc])], '| land north of it: cells', int(north.sum()), 'from', round(float(Y[north].min()), 3), 'to', round(float(Y[north].max()), 3), 'N,', round(float(-X[north].max()), 3), 'to', round(float(-X[north].min()), 3), 'W')
print('island cells:', int(isle.sum()), '| island cells whose centre is on land:', int((isle & land).sum()), '| cells per island:', [int(on_line([r]).sum()) for r in ISLES])

HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times the area around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
print(HEAD)
got = {name: (test(name, a, b), kind) for name, a, b, kind in ROWS}
print('the same in WGLC:')
print(HEAD)
gotw = {name: test(name, a, b, GW) for name, a, b, kind in ROWS}

# Control 1: the city test on 1,000 random places in Honduras's mainland. Honduras has only 150 cells, so the places are points
# drawn evenly over the country, not cell centres.
mp = Path(MAIN)
r, rw = [], []
while len(r) < 1000:
    x, y = RNG.uniform(BOX[0], BOX[2]), RNG.uniform(BOX[1], BOX[3])
    if not mp.contains_point((x, y)):
        continue
    a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    if a.any():
        r.append(ratio(a, b))
        rw.append(ratio(a, b, GW))
r, rw = np.array(r), np.array(rw)
print('control 1, 1,000 random places in Honduras: percentiles 2.5, 5, 25, 50, 75, 95, 97.5:', np.round(np.percentile(r, [2.5, 5, 25, 50, 75, 95, 97.5]), 2),
      '| in WGLC:', np.round(np.percentile(rw, [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
# Control 2: made-up Bay Islands. Both outlines moved together so that their middle lands on a random place at sea at least
# 50 km from land; the cells they touch against the sea cells within 100 km.
mid = np.vstack(ISLES).mean(0)
open_sea = sea & ~within(land | water, 50)
q, qw = [], []
while len(q) < 1000:
    x, y = RNG.uniform(BOX[0], BOX[2]), RNG.uniform(BOX[1], BOX[3])
    i, j = int((y - S[0]) * 4), int((x - W[0]) * 4)
    if not (0 <= i < X.shape[0] and 0 <= j < X.shape[1] and open_sea[i, j]):
        continue
    m = on_line([np.array(rr) + [x - mid[0], y - mid[1]] for rr in ISLES])
    if not m.any() or not sea[m].all():
        continue
    b = within(m, 100) & sea & ~m
    q.append(ratio(m, b))
    qw.append(ratio(m, b, GW))
q, qw = np.array(q), np.array(qw)
print('control 2, 1,000 made-up Bay Islands at sea: percentiles 2.5, 5, 25, 50, 75, 95, 97.5:', np.round(np.percentile(q, [2.5, 5, 25, 50, 75, 95, 97.5]), 2),
      '| in WGLC:', np.round(np.percentile(qw, [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
for name, (t, kind) in got.items():
    if t is None:
        continue
    ctl, ctw = (q, qw) if kind == 'island' else (r, rw)
    tw = gotw[name]
    side = 'at or above' if t >= 1 else 'at or below'
    k = int((ctl >= round(t, 2) - 1e-9).sum()) if t >= 1 else int((ctl <= round(t, 2) + 1e-9).sum())
    kw = int((ctw >= round(tw, 2) - 1e-9).sum()) if tw >= 1 else int((ctw <= round(tw, 2) + 1e-9).sum())
    print(f'{name} {t:.2f}: control {side} it: {k} of 1000 | WGLC {tw:.2f}: WGLC control {"at or above" if tw >= 1 else "at or below"} it: {kw} of 1000'
          f'{" (control 2)" if kind == "island" else ""}')
