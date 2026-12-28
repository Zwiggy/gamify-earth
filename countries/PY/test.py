"""Paraguay: do big cities and big waters get a different amount of lightning from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
Waters: the cells whose centre is on the water, against the land cells within 100 km.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. How much a place with no city differs
from the land around it is shown by the control at the end: the same test on 1,000 random places in Paraguay. For each row the
control then says how many random places are as far from 1 on the same side. Land means cells whose centre is inside Paraguay,
Brazil, Argentina or Bolivia and not on a lake: the land around a border city lies partly in the next country.
Yacyreta, the big reservoir on the Parana by Encarnacion, is not in Natural Earth's lakes, so it cannot be tested as a water and
its cells count as land."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
BOX = -65.0, -29.5, -52.0, -17.5   # wider than fetch.py's box, so that the land 150 km around every place in Paraguay is read
RNG = np.random.default_rng(1)
CITIES = [('Asuncion', -25.28, -57.64), ('Ciudad del Este', -25.51, -54.61), ('Encarnacion', -27.33, -55.87),
          ('Pedro Juan Caballero', -22.55, -55.73), ('Coronel Oviedo', -25.45, -56.44), ('Concepcion', -23.41, -57.43)]
WATERS = ['Represa Itaipu', 'Unnamed lake, 25.0-25.4 S 55.0-55.6 W']

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
G = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings):
    m = np.zeros(len(PTS), bool)
    for r in rings:
        m |= Path(r).contains_points(PTS)
    return m.reshape(X.shape)


land = np.zeros(X.shape, bool)
for c in ('PY', 'BR', 'AR', 'BO'):
    land |= inside(BORDERS[c]['rings'])
shape, water = {}, np.zeros(X.shape, bool)
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        m = inside([p[0] for p in polys])
        water |= m
        (w, s), (e, n) = np.vstack([p[0] for p in polys]).min(0), np.vstack([p[0] for p in polys]).max(0)
        key = f['properties'].get('name') or f'Unnamed lake, {-n:.1f}-{-s:.1f} S {-e:.1f}-{-w:.1f} W'   # Natural Earth gives no name
        shape[key] = shape.get(key, np.zeros(X.shape, bool)) | m
land &= ~water


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


RES = []


def test(name, a, b):
    A, B = G[:, a].sum(1), G[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    RES.append((name, (A.sum() / ka) / (B.sum() / kb)))
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return a, b


print('| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|')
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for name, y, x in CITIES:
    a, b = test(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land)
    ca |= a
    cb |= b
test('All six cities together', ca, cb & ~ca)
for name in WATERS:
    L = shape[name]
    test(name, L, within(L, 100) & land)
# Control: the same city test on 1,000 random places inside Paraguay. It shows how much a place differs from the land around
# it when there is no city: the ranges above only cover the difference between years, not this.
# Paraguay has fewer than 1,000 cells, so the places are points drawn evenly over the country, not cell centres.
rings = [Path(p) for p in BORDERS['PY']['rings']]
r = []
while len(r) < 1000:
    x, y = RNG.uniform(W[0], W[-1] + .25), RNG.uniform(S[0], S[-1] + .25)
    if not any(p.contains_point((x, y)) for p in rings):
        continue
    a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    if a.any():
        r.append((G[:, a].sum() / KM2[a].sum()) / (G[:, b].sum() / KM2[b].sum()))
r = np.array(r)
print('control, 1,000 random places: percentiles 2.5, 5, 50, 95, 97.5 of "times the land around":', np.round(np.percentile(r, [2.5, 5, 50, 95, 97.5]), 2))
for name, v in RES:
    if v >= 1:
        print(f'{name} ({v:.2f}): random places at or above: {int((r >= v).sum())} of 1000')
    else:
        print(f'{name} ({v:.2f}): random places at or below: {int((r <= v).sum())} of 1000')
