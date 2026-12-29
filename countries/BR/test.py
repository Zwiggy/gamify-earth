"""Brazil: do big cities and big waters get a different amount of lightning from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
Waters: the cells whose centre is on the water, against the land cells within 100 km.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. How much a place with no city differs
from the land around it is shown by the control at the end: the same test on 1,000 random places. Sea cells are never used: only cells
whose centre is inside Brazil, Uruguay, Paraguay or Argentina count as land."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
RNG = np.random.default_rng(1)
CITIES = [('Sao Paulo', -23.55, -46.63), ('Rio de Janeiro', -22.91, -43.21), ('Belo Horizonte', -19.92, -43.94), ('Brasilia', -15.79, -47.88),
          ('Salvador', -12.97, -38.50), ('Fortaleza', -3.73, -38.53), ('Curitiba', -25.43, -49.27), ('Manaus', -3.12, -60.02),
          ('Recife', -8.05, -34.90), ('Porto Alegre', -30.03, -51.23), ('Belem', -1.46, -48.49), ('Goiania', -16.69, -49.25)]
WATERS = ['Lagoa Mirim', 'Represa de Sobradinho', 'Represa de Tucuruí', 'Represa Itaipu']

S, W, days, n = read(sys.argv[1])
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
for c in ('BR', 'UY', 'PY', 'AR'):
    land |= inside(BORDERS[c]['rings'])
shape, water = {}, np.zeros(X.shape, bool)
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        m = inside([p[0] for p in polys])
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


def test(name, a, b):
    A, B = G[:, a].sum(1), G[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return a, b


print('| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|')
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for name, y, x in CITIES:
    a, b = test(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land)
    ca |= a
    cb |= b
test('All twelve cities together', ca, cb & ~ca)
for name in WATERS:
    L = shape[name]
    test(name, L, within(L, 100) & land)
# Control: the same city test on 1,000 random places inside Brazil. It shows how much a place differs from the land around
# it when there is no city: the ranges above only cover the difference between years, not this.
br = inside(BORDERS['BR']['rings']) & land
iy, ix = np.nonzero(br)
r = []
for k in RNG.choice(len(iy), 1000, replace=False):
    y, x = Y[iy[k], ix[k]], X[iy[k], ix[k]]
    a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    r.append((G[:, a].sum() / KM2[a].sum()) / (G[:, b].sum() / KM2[b].sum()))
r = np.array(r)
print('control, 1,000 random places: percentiles 2.5, 5, 50, 95, 97.5 of "times the land around":', np.round(np.percentile(r, [2.5, 5, 50, 95, 97.5]), 2))
for v in (1.31, 1.35, 1.75, 1.76):
    print(f'random places at or above {v}: {int((r >= v).sum())} of 1000')
for v in (0.71, 0.62, 0.31):
    print(f'random places at or below {v}: {int((r <= v).sum())} of 1000')
