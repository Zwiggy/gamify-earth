"""Zimbabwe: do big cities, Lake Kariba and the eastern highlands get a different amount of lightning from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); the waters are tested in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
Lake Kariba: the cells whose centre is on the water, against the land cells within 100 km. The lake is taken whole, also
the part in Zambia.
The eastern highlands: the cells in Zimbabwe east of 32.5 E between 18 S and 20.5 S (Nyanga to Chipinge, along the
Mozambique border), against the land cells within 100 km, on both sides of the border.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. How much a place differs from the land
around it when there is no city or lake is shown by the controls at the end, and they decide the reading:
- for the cities, the same test on 1,000 random places in Zimbabwe (points drawn evenly over the country);
- for the lake, the same test on 1,000 random round patches of land in Zimbabwe as large as the lake;
- for the highlands, their own shape moved to 1,000 random places in Zimbabwe (keeping the cells that land on land, and
  only places where at least half of them do).
For each row the control says how many random places are as far from 1 on the same side.
Land means cells whose centre is inside Zimbabwe or a neighbour (and Malawi, near the box's north-east corner) and not on a
lake: the land around a border place lies partly in the next country."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 23.5, -24.0, 34.75, -14.0   # wider than fetch.py's box: the land 150 km around every place in Zimbabwe, and all of Lake Kariba
RNG = np.random.default_rng(1)
CITIES = [('Harare', [(-17.83, 31.05)]), ('Bulawayo', [(-20.15, 28.58)]), ('Mutare', [(-18.97, 32.67)])]
WATERS = [('Lake Kariba', 'Lake Kariba')]   # name shown, name in Natural Earth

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


land = np.zeros(X.shape, bool)
for c in ('ZW', 'ZM', 'MZ', 'ZA', 'BW', 'NA', 'MW'):
    land |= inside(BORDERS[c]['rings'])
shape, water = {}, np.zeros(X.shape, bool)
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        m = inside([p[0] for p in polys])
        water |= m
        key = f['properties'].get('name') or 'unnamed'
        shape[key] = shape.get(key, np.zeros(X.shape, bool)) | m
land &= ~water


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
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return a, b


HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
print('FLASHMAP, ground strokes 2019-2025\n' + HEAD)
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
CM = {}
for name, centres in CITIES:
    a, b = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
    for y, x in centres:
        a |= near(y, x, 25)
        b |= near(y, x, 150) & ~near(y, x, 50)
    for y, x in centres:
        b &= ~near(y, x, 50)
    a, b = test(name, a & land, b & land)
    CM[name] = a, b
    ca |= a
    cb |= b
test('All three cities together', ca, cb & ~ca)
WM = {}
for name, key in WATERS:
    L = shape[key]
    WM[name] = L, within(L, 100) & land
    test(name, *WM[name])
zw = inside(BORDERS['ZW']['rings'])
HL = zw & (X >= 32.5) & (Y > -20.5) & (Y <= -18)
WM['The eastern highlands'] = HL, within(HL, 100) & land & ~HL
test('The eastern highlands', *WM['The eastern highlands'])
print('\nWGLC (WWLLN network), strokes 2019-2025, same cells\n' + HEAD)
for name, (a, b) in list(CM.items()) + list(WM.items()):
    test(name, a, b, G=WG)

# Controls. The ranges above only cover the difference between years, not how much any place differs from the land around it.
rings = [Path(p) for p in BORDERS['ZW']['rings']]


def points(k):
    out = []
    while len(out) < k:
        x, y = RNG.uniform(W[0], W[-1] + .25), RNG.uniform(S[0], S[-1] + .25)
        if any(p.contains_point((x, y)) for p in rings):
            out.append((y, x))
    return out


def control(make):
    """1,000 random places in Zimbabwe, each turned into (place cells, land around) by make(y, x); places with no land cell are
    skipped and drawn again. Returns the "times the land around" of each place, in FLASHMAP and in WGLC."""
    out = []
    while len(out) < 1000:
        a, b = make(*points(1)[0])
        if a.any() and b.any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(out).T


def disc(km):
    def make(y, x):
        a = near(y, x, km) & land
        return a, within(a, 100) & land & ~a
    return make


CTRL = {'city': control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land))}
print('\ncity control, 1,000 random places in Zimbabwe: percentiles 2.5, 5, 50, 95, 97.5 of "times the land around": FLASHMAP',
      np.round(np.percentile(CTRL['city'][0], [2.5, 5, 50, 95, 97.5]), 2), '| WGLC', np.round(np.percentile(CTRL['city'][1], [2.5, 5, 50, 95, 97.5]), 2))
def moved(m):
    """The shape m moved so that its middle cell lands on the random place; only its cells on land are kept."""
    ci, cj = int(round(np.nonzero(m)[0].mean())), int(round(np.nonzero(m)[1].mean()))
    def make(y, x):
        di, dj = int((y - S[0]) // .25) - ci, int((x - W[0]) // .25) - cj
        a = np.zeros(m.shape, bool)
        ii, jj = np.nonzero(m)
        ii, jj = ii + di, jj + dj
        ok = (ii >= 0) & (ii < m.shape[0]) & (jj >= 0) & (jj < m.shape[1])
        a[ii[ok], jj[ok]] = True
        a &= land
        if a.sum() * 2 < m.sum():
            a[:] = False
        return a, within(a, 100) & land & ~a
    return make


CTRL['The eastern highlands'] = control(moved(HL))
print('highlands control: their shape moved to 1,000 random places in Zimbabwe: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
      np.round(np.percentile(CTRL['The eastern highlands'][0], [2.5, 5, 50, 95, 97.5]), 2), '| WGLC', np.round(np.percentile(CTRL['The eastern highlands'][1], [2.5, 5, 50, 95, 97.5]), 2))
for name, (L, _) in WM.items():                    # the water test, on random round patches of land as large as the water
    if L.any() and name in dict(WATERS):
        km = np.sqrt(KM2[L].sum() / np.pi)
        CTRL[name] = control(disc(km))
        print(f'water control for {name}: 1,000 random round patches of land in Zimbabwe, radius {km:.0f} km: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
              np.round(np.percentile(CTRL[name][0], [2.5, 5, 50, 95, 97.5]), 2), '| WGLC', np.round(np.percentile(CTRL[name][1], [2.5, 5, 50, 95, 97.5]), 2))
for name, (a, b) in list(CM.items()) + [('All three cities together', (ca, cb & ~ca))] + list(WM.items()):
    if not a.any():
        continue
    out = []
    for k, G in enumerate((FL, WG)):
        v, c = ratio(G, a, b), CTRL.get(name, CTRL['city'])[k]
        out.append(f'{v:.2f}, random {"patches" if name in dict(WATERS) else "shapes" if name in WM else "places"} as far on the same side: {int((c >= v).sum()) if v >= 1 else int((c <= v).sum())} of 1000')
    print(f'{name}: FLASHMAP {out[0]} | WGLC {out[1]}')
