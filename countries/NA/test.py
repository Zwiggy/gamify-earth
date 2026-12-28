"""Namibia: does the coast, do the larger towns, and does the Etosha pan get a different amount of lightning from the land around
them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson playas.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  playas.geojson Natural Earth's dry lake beds, 1:10 million (public domain); the Etosha pan is in it, not in the lakes:
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_playas.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); used only to see whether a second network finds the same
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Coast: Namibian land cells whose centre is within 50 km of a sea cell's centre, against Namibian land cells further in; then bands
by distance from the sea, each against the Namibian land more than 300 km from the sea; then the same with only the cells whose
four corners are all on land. Sea: a cell whose centre is inside no country's border. Sea cells are never land.
Towns: the cells whose centre is within 25 km of the town centre, against the land cells 50 to 150 km away. Land here may be in a
neighbouring country (Rundu and Oshakati are close to Angola) but never sea and never a lake.
Etosha pan: the cells whose centre is on the pan, against the land cells within 100 km that are not on it.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. How much a place with no town differs from
the land around it is shown by two controls at the end: the town test on 1,000 random places drawn evenly over Namibia, and on
1,000 random places in Namibia within 50 km of the sea (the right control for Walvis Bay and Swakopmund), and on 1,000 random
places more than 150 km from the sea (the fairer control for the inland towns and the pan: their rings then hold little desert)."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 10.0, -30.5, 27.0, -15.25   # wider than fetch.py's box, so that the land 150 km around every place in Namibia is read
RNG = np.random.default_rng(1)
TOWNS = [('Windhoek', -22.56, 17.08), ('Walvis Bay and Swakopmund (midpoint)', -22.82, 14.52), ('Rundu', -17.92, 19.77),
         ('Oshakati', -17.79, 15.69)]

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
G = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings, pts=PTS):
    m = np.zeros(len(pts), bool)
    for r in rings:
        m |= Path(r).contains_points(pts)
    return m.reshape(X.shape) if pts is PTS else m


NEAR = [b['rings'] for b in BORDERS.values() if (lambda a: a[:, 0].max() > BOX[0] and a[:, 0].min() < BOX[2]
        and a[:, 1].max() > BOX[1] and a[:, 1].min() < BOX[3])(np.vstack(b['rings']))]
ALL = [r for rings in NEAR for r in rings]
land = inside(ALL)
sea = ~land
na = inside(BORDERS['NA']['rings'])


def shapes(path):
    out = {}
    for f in json.load(open(path))['features']:
        geo = f['geometry']
        polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
        if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
            key = f['properties'].get('name') or 'unnamed'
            out[key] = out.get(key, np.zeros(X.shape, bool)) | inside([p[0] for p in polys])
    return out


lakes = shapes(sys.argv[2])
for m in lakes.values():
    land &= ~m
pan = shapes(sys.argv[3])['Etosha Pan']
sy, sx = Y[sea], X[sea]
KM = np.array([np.hypot((sy - y) * 111.19, (sx - x) * 111.19 * np.cos(np.radians(y))).min() for x, y in PTS]).reshape(X.shape)


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


def test(name, a, b, g=G, show=True):
    if not a.sum():
        print(f'| {name} | 0 | - | - | - | - | - | - |', flush=True)
        return None
    A, B = g[:, a].sum(1), g[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    t = (A.sum() / ka) / (B.sum() / kb)
    if show:
        print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.3f} | {b.sum()} | {B.sum() / kb / 7:.3f} | {t:.3f} | {lo:.3f}-{hi:.3f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return t


HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
# The coast. Only Namibian land cells. A cell is "wholly on land" when its four corners are inside some country's border.
whole = np.ones(X.shape, bool)
for dx in (-.125, .125):
    for dy in (-.125, .125):
        whole &= inside(ALL, np.c_[X.ravel() + dx, Y.ravel() + dy]).reshape(X.shape)
nl = na & land
far = nl & (KM > 300)
COASTS = [('Coast, land within 50 km of the sea, against all land further in', nl & (KM <= 50), nl & (KM > 50)),
          ('Coast, 0-50 km, against the next band, 50-100 km', nl & (KM <= 50), nl & (KM > 50) & (KM <= 100))]
for a, b in ((0, 50), (50, 100), (100, 200), (200, 300)):
    COASTS.append((f'Band {a}-{b} km from the sea, against land more than 300 km in', nl & (KM > a) & (KM <= b), far))
COASTS += [('Coast, cells wholly on land, against all land further in', nl & (KM <= 50) & whole, nl & (KM > 50)),
           ('Band 0-50 km, cells wholly on land, against land more than 300 km in', nl & (KM <= 50) & whole, far),
           ('Band 50-100 km, cells wholly on land, against land more than 300 km in', nl & (KM > 50) & (KM <= 100) & whole, far)]
print('THE COAST (FLASHMAP)\n' + HEAD)
for name, a, b in COASTS:
    test(name, a, b)

print('\nTOWNS AND THE ETOSHA PAN (FLASHMAP)\n' + HEAD)
got = {}
for name, y, x in TOWNS:
    got[name] = test(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land)
got['Etosha pan'] = test('Etosha pan', pan, within(pan, 100) & land & ~pan)


# Controls: the town test on random places. Points are drawn evenly by area (a point is kept with a chance in proportion to the
# cosine of its latitude), so that the far south is not over-weighted.
def control(keep):
    rings = [Path(p) for p in BORDERS['NA']['rings']]
    c0 = np.cos(np.radians(16.9))
    r = []
    while len(r) < 1000:
        x, y = RNG.uniform(11.5, 25.5), RNG.uniform(-29.0, -16.75)
        if RNG.uniform() > np.cos(np.radians(y)) / c0 or not any(p.contains_point((x, y)) for p in rings) or not keep(y, x):
            continue
        a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
        if a.sum() and b.sum():
            r.append((G[:, a].sum() / KM2[a].sum()) / (G[:, b].sum() / KM2[b].sum()))
    return np.array(r)


def seadist(y, x):
    return np.hypot((sy - y) * 111.19, (sx - x) * 111.19 * np.cos(np.radians(y))).min()


for label, keep in (('1,000 random places in Namibia', lambda y, x: True),
                    ('1,000 random places in Namibia within 50 km of the sea', lambda y, x: seadist(y, x) <= 50),
                    ('1,000 random places in Namibia more than 150 km from the sea', lambda y, x: seadist(y, x) > 150)):
    r = control(keep)
    print(f'\ncontrol, {label}: percentiles 2.5, 5, 25, 50, 75, 95, 97.5 of "times the land around":', np.round(np.percentile(r, [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
    for name, t in got.items():
        if t is None:
            continue
        k = int((r >= round(t, 2) - 1e-9).sum()) if t >= 1 else int((r <= round(t, 2) + 1e-9).sum())
        print(f'    {name} {t:.2f}: random places {"at or above" if t >= 1 else "at or below"} it: {k} of 1000')

# The same coast and the same places seen by a second network, WGLC (WWLLN): same cells, same years.
lat, lon, months, w, _ = wglc.read(sys.argv[4], box=BOX)
Gw = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))[2019 - months[0][0]:2026 - months[0][0]]
print('\nTHE SAME IN WGLC\n' + HEAD)
for name, a, b in COASTS:
    test(name, a, b, Gw)
for name, y, x in TOWNS:
    test(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land, Gw)
test('Etosha pan', pan, within(pan, 100) & land & ~pan, Gw)
print('WGLC strokes in seven years: coast 0-50 km', int(Gw[:, nl & (KM <= 50)].sum()), '| Etosha pan', int(Gw[:, pan].sum()),
      '| Walvis Bay and Swakopmund cells', int(Gw[:, near(-22.82, 14.52, 25) & land].sum()))
