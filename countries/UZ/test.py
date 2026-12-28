"""Uzbekistan: do big waters, the dry Aral Sea floor, the Fergana valley and the biggest cities get a different amount of
lightning from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson playas.geojson WGLC_FILE
  FLASHMAP_FILE   the file fetch.py keeps
  lakes.geojson   Natural Earth's lakes, 1:10 million (public domain):
                  https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  playas.geojson  Natural Earth's dry lake beds (playas), 1:10 million (public domain):
                  https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_playas.geojson
  WGLC_FILE       wglc_timeseries_05m_monthly.nc (see check.py); everything is tested in it too, as a second opinion
The data is a count per day and cell of about 28 km north-south and 19 to 22 km east-west, so masts cannot be tested. Things
30 km wide or more can. Every area uses the cosine of the latitude.
Waters: the cells whose centre is on the water, against the land cells within 100 km. Each lake is taken whole, also the parts
in neighbouring countries. The Aral Sea's remains are Natural Earth's South Aral Sea, North Aral Sea, Barsakelmes Lake and two
small unnamed lakes by them; the South Aral Sea, the part that touches Uzbekistan, is also taken alone. The Aralkum, the dry
floor of the old sea, is Natural Earth's playa of that name, tested the same way: it is not water, so it asks whether the
basin, rather than the water, stands out.
The Fergana valley: the cells of Uzbekistan east of 70.75 E (the Uzbek part of the valley and its two small exclaves), against
the land cells within 100 km outside it, which are mostly the mountains of Kyrgyzstan and Tajikistan.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away. The brightest
spot on the map, east of Tashkent in the Kurama and Chatkal ranges (no big city), gets the same test.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. How much a place differs from the land
around it when there is no city or lake is shown by the controls at the end, and they decide the reading:
- for the cities and the bright spot, the same test on 1,000 random places in Uzbekistan (points drawn evenly over the country);
- for each water, the Aralkum and the Fergana valley, the same test on 1,000 random round patches of land in Uzbekistan with
  the same area.
For each row the control says how many random places are as far from 1 on the same side.
Land means cells whose centre is inside any country and not on a lake: the land around a border place lies partly in the next
country. Sea cells (the Caspian at the west edge of the box) are never land.
Last, the east of the country against the west, in both networks: no control can be drawn for a comparison that spans the
country, so it is shown with the year range only."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 54.0, 35.5, 75.0, 47.5   # wider than fetch.py's box: the land 150 km around every place in Uzbekistan
RNG = np.random.default_rng(1)
CITIES = [('Tashkent', [(41.31, 69.28)]), ('Samarkand', [(39.65, 66.96)]), ('Namangan', [(41.00, 71.67)]),
          ('Andijan', [(40.78, 72.34)]), ('Bukhara', [(39.77, 64.42)]), ('Nukus', [(42.46, 59.60)])]
# The five busiest cells of the country lie at 41.1-41.4 N, 70.1-70.6 E (check.py), 80 to 110 km east of Tashkent.
SPOT = [('Bright spot, Kurama and Chatkal ranges (41.25 N 70.35 E)', [(41.25, 70.35)])]
WATERS = [('Aydar Ko\u2018l', ['Aydar Ko\u2018l']), ('Sarygamysh lake', ['Sarygamysh K\u00f6li']), ('Shardara reservoir', ['Shardara Bgeni']),
          ('Aral Sea, all remains', ['South Aral Sea', 'North Aral Sea', 'Barsakelmes Lake', 'unnamed Aral']),
          ('South Aral Sea', ['South Aral Sea'])]   # name shown, names in Natural Earth

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
FL = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
del n
lat, lon, months, w, _ = wglc.read(sys.argv[4], box=BOX)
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


def polygons(path):
    """(name, mask of the cells whose centre is inside) for every feature in the box."""
    out = []
    for f in json.load(open(path))['features']:
        geo = f['geometry']
        polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
        if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
            key = f['properties'].get('name')
            if not key:                              # small unnamed lakes by the North Aral Sea
                a = np.vstack([p[0] for p in polys])
                key = 'unnamed Aral' if 59.5 < a[:, 0].min() < 62 and 45.5 < a[:, 1].min() < 46.5 else 'unnamed'
            out.append((key, inside([p[0] for p in polys])))
    return out


country = np.zeros(X.shape, bool)
for c, b in BORDERS.items():
    rs = [r for r in b['rings'] if any(BOX[0] - 1 < p[0] < BOX[2] + 1 and BOX[1] - 1 < p[1] < BOX[3] + 1 for p in r)]
    if rs:
        country |= inside(rs)
uz = inside(BORDERS['UZ']['rings'])
shape, water = {}, np.zeros(X.shape, bool)
for key, m in polygons(sys.argv[2]):
    water |= m
    shape[key] = shape.get(key, np.zeros(X.shape, bool)) | m
playa = dict(polygons(sys.argv[3]))
land = country & ~water
print('cells in no country and on no lake (sea, or gaps between borders), east of 55 E:',
      [(round(float(a), 3), round(float(b), 3)) for a, b in zip(Y[~country & ~water & (X > 55)], X[~country & ~water & (X > 55)])])


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


def ratio(G, a, b):
    return (G[:, a].sum() / KM2[a].sum()) / (G[:, b].sum() / KM2[b].sum())


def test(name, a, b, G=FL):
    if not a.any():
        print(f'| {name} | 0 | - | - | - | - | - | - |')
        return a, b
    A, B = G[:, a].sum(1), G[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.3f} | {b.sum()} | {B.sum() / kb / 7:.3f} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return a, b


HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
print('FLASHMAP, ground strokes 2019-2025\n' + HEAD)
WM = {}
for name, keys in WATERS:
    L = np.zeros(X.shape, bool)
    for k in keys:
        L |= shape[k]
    WM[name] = L, within(L, 100) & land
    test(name, *WM[name])
ak = playa['Aralkum Desert'] & ~water
WM['Aralkum, the dry sea floor'] = ak, within(ak, 100) & land & ~ak
test('Aralkum, the dry sea floor', *WM['Aralkum, the dry sea floor'])
fv = uz & (X >= 70.75)
WM['Fergana valley, Uzbek part'] = fv, within(fv, 100) & land & ~fv
test('Fergana valley, Uzbek part', *WM['Fergana valley, Uzbek part'])
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
CM = {}
for name, centres in CITIES:
    a, b = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
    for y, x in centres:
        a |= near(y, x, 25)
        b |= near(y, x, 150) & ~near(y, x, 50)
    a, b = test(name, a & land, b & land)
    CM[name] = a, b
    ca |= a
    cb |= b
test('All six cities together', ca, cb & ~ca)
for name, centres in SPOT:
    (y, x), = centres
    CM[name] = test(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land)
print('\nWGLC (WWLLN network), strokes 2019-2025, same cells\n' + HEAD)
for name, (a, b) in list(WM.items()) + list(CM.items()) + [('All six cities together', (ca, cb & ~ca))]:
    test(name, a, b, G=WG)

# Controls. The ranges above only cover the difference between years, not how much any place differs from the land around it.
rings = [Path(p) for p in BORDERS['UZ']['rings']]


def point():
    while True:
        x, y = RNG.uniform(55.9, 73.2), RNG.uniform(37.1, 45.6)
        if any(p.contains_point((x, y)) for p in rings):
            return y, x


def control(make):
    """1,000 random places in Uzbekistan, each turned into (place cells, land around) by make(y, x); places with no land cell
    are skipped and drawn again. Returns the "times the land around" of each place, in FLASHMAP and in WGLC."""
    out = []
    while len(out) < 1000:
        a, b = make(*point())
        if a.any() and b.any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(out).T


def disc(km):
    def make(y, x):
        a = near(y, x, km) & land
        return a, within(a, 100) & land & ~a
    return make


CTRL = {'city': control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land))}
print('\ncity control, 1,000 random places in Uzbekistan: percentiles 2.5, 5, 50, 95, 97.5 of "times the land around": FLASHMAP',
      np.round(np.percentile(CTRL['city'][0], [2.5, 5, 50, 95, 97.5]), 2), '| WGLC', np.round(np.percentile(CTRL['city'][1], [2.5, 5, 50, 95, 97.5]), 2))
for name, (L, _) in WM.items():                    # the area test, on random round patches of land as large as the place
    if L.any():
        km = np.sqrt(KM2[L].sum() / np.pi)
        CTRL[name] = control(disc(km))
        print(f'area control for {name}: 1,000 random round patches of land in Uzbekistan, radius {km:.0f} km: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
              np.round(np.percentile(CTRL[name][0], [2.5, 5, 50, 95, 97.5]), 2), '| WGLC', np.round(np.percentile(CTRL[name][1], [2.5, 5, 50, 95, 97.5]), 2), flush=True)
for name, (a, b) in list(WM.items()) + list(CM.items()) + [('All six cities together', (ca, cb & ~ca))]:
    if not a.any():
        continue
    out = []
    for k, G in enumerate((FL, WG)):
        v, c = ratio(G, a, b), CTRL.get(name, CTRL['city'])[k]
        out.append(f'{v:.2f}, random {"patches" if name in WM else "places"} as far on the same side: {int((c >= v).sum()) if v >= 1 else int((c <= v).sum())} of 1000')
    print(f'{name}: FLASHMAP {out[0]} | WGLC {out[1]}')

# The east against the west of the country, the comparison the two networks disagree on in check.py.
print('\nEast against west, inside Uzbekistan (the "land around" column is the west)\n' + HEAD)
EW = [('Mountains and Fergana valley (69 E and east) against the desert west of 65 E', uz & (X >= 69), uz & (X < 65)),
      ('The same, only the Fergana valley (70.75 E and east)', fv, uz & (X < 65))]
for G, lab in ((FL, 'FLASHMAP'), (WG, 'WGLC')):
    for name, a, b in EW:
        test(f'{lab}: {name}', a, b, G=G)
