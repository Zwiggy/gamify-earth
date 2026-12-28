"""Malawi: do Lake Malawi, its shore, the smaller lakes and the biggest cities get a different amount of lightning from the land
around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); everything is run in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Waters: the cells whose centre is on the water, against the land cells within 100 km. Lake Malawi is taken whole (with its
parts in Mozambique and Tanzania, as in the Mozambique pull request), then in two halves, north and south of 12 S, each against
the land within 100 km of that half.
Shore: the land cells whose centre is within 25 km of Lake Malawi's outline, against the land cells 50 to 100 km from it; also
for the Malawian side (cells inside Malawi's border) and the other sides alone.
Lake Malombe is in Natural Earth (without a name) but about 15 km wide, and no cell centre falls on it, so it is tested like a
city, from the middle of its outline. Lake Chilwa is not in Natural Earth, so it is tested the same way, from a centre typed in by hand.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. The controls decide the reading:
- for the cities, Lake Malombe and Lake Chilwa, the same test on 1,000 random places on Malawi's land (points drawn evenly over it);
- for each water, the same test on 1,000 random round patches of land with as many km2 as the water, centred on points drawn
  evenly over Malawi's land;
- for the shore, around 1,000 random round patches of land with as many km2 as Lake Malawi: the land 0 to 25 km outside the
  patch against the land 50 to 100 km outside it. A round patch has far less shore than the long lake, so this control is rough.
For each row the control says how many random places are as far from 1 on the same side.
Land means cells whose centre is inside Malawi or a neighbour and not on a lake. Malawi has no sea."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 30.5, -19.25, 38.0, -7.5   # wider than fetch.py's box: the land 150 km around every place in Malawi, and all of Lake Malawi
RNG = np.random.default_rng(1)
CITIES = [('Lilongwe', -13.96, 33.79), ('Blantyre', -15.79, 35.01), ('Mzuzu', -11.46, 34.02)]
CHILWA = -15.32, 35.70           # centre of Lake Chilwa, typed in by hand
WATERS = [('Lake Malawi, whole', 'Lake Malawi')]   # name shown, name in Natural Earth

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
for c in ('MW', 'MZ', 'TZ', 'ZM', 'ZW', 'CD', 'BI'):
    land |= inside(BORDERS[c]['rings'])
shape, water, outline = {}, np.zeros(X.shape, bool), None
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        m = inside([p[0] for p in polys])
        water |= m
        name = f['properties'].get('name')
        if name is None and all(35.1 < x < 35.4 and -14.8 < y < -14.4 for p in polys for x, y in p[0]):
            name = None                                          # Lake Malombe, which Natural Earth leaves unnamed
        elif name is None:
            continue
        shape[name] = shape.get(name, np.zeros(X.shape, bool)) | m
        if name == 'Lake Malawi':
            outline = np.vstack([p[0] for p in polys])
            area_ne = sum(abs(np.sum(np.array(p[0])[:-1, 0] * np.array(p[0])[1:, 1] - np.array(p[0])[1:, 0] * np.array(p[0])[:-1, 1])) / 2 for p in polys)
        if name is None:
            malombe_poly = np.vstack([p[0] for p in polys])
land &= ~water
mwb = inside(BORDERS['MW']['rings'])
mw = mwb & land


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
        return
    A, B = G[:, a].sum(1), G[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)


# Distance from each cell centre to Lake Malawi's outline, the outline's edges cut into steps of about 1 km.
p = outline
dense = np.vstack([np.linspace(p[k], p[k + 1], int(np.hypot(*(p[k + 1] - p[k])) / .01) + 2) for k in range(len(p) - 1)])
dist = np.full(X.shape, 1e9)
for x, y in dense[::1]:
    dist = np.minimum(dist, np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))))
L = shape['Lake Malawi']
WM = {}
for name, key in WATERS:
    WM[name] = shape[key], within(shape[key], 100) & land
for name, half in (('Lake Malawi, north half (north of 12 S)', Y > -12), ('Lake Malawi, south half (south of 12 S)', Y <= -12)):
    WM[name] = L & half, within(L & half, 100) & land
SH = {'Shore: land within 25 km of Lake Malawi': (land & (dist <= 25), land & (dist > 50) & (dist <= 100)),
      'Shore, Malawian side': (mw & (dist <= 25), mw & (dist > 50) & (dist <= 100)),
      'Shore, Mozambican and Tanzanian side': (land & ~mwb & (dist <= 25), land & ~mwb & (dist > 50) & (dist <= 100)),
      'Shore: land 25-50 km from the lake, against 50-100 km': (land & (dist > 25) & (dist <= 50), land & (dist > 50) & (dist <= 100))}
CM = {}
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for name, y, x in CITIES:
    CM[name] = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    ca |= CM[name][0]
    cb |= CM[name][1]
CM['All three cities together'] = ca, cb & ~ca
MALOMBE = (malombe_poly[:, 1].min() + malombe_poly[:, 1].max()) / 2, (malombe_poly[:, 0].min() + malombe_poly[:, 0].max()) / 2
CM['Lake Malombe (as a place)'] = near(*MALOMBE, 25) & land, near(*MALOMBE, 150) & ~near(*MALOMBE, 50) & land
CM['Lake Chilwa (as a place)'] = near(*CHILWA, 25) & land, near(*CHILWA, 150) & ~near(*CHILWA, 50) & land

print('Lake Malawi: cells with their centre on it', int(L.sum()), '| of them inside Malawi\'s border', int((L & mwb).sum()),
      f'| its area from Natural Earth\'s outline, about {area_ne * 111.19 ** 2 * np.cos(np.radians(-12)):.0f} km2')
print('Lake Malombe: cells with their centre on it', int(shape[None].sum()), f'| outline {malombe_poly[:, 0].min():.2f}-{malombe_poly[:, 0].max():.2f} E, {-malombe_poly[:, 1].max():.2f}-{-malombe_poly[:, 1].min():.2f} S')
HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
for label, G in (('FLASHMAP, ground strokes 2019-2025', FL), ('WGLC (WWLLN network), strokes 2019-2025, same cells', WG)):
    print(f'\n{label}\n' + HEAD)
    for name, (a, b) in list(WM.items()) + list(SH.items()) + list(CM.items()):
        test(name, a, b, G)

# Controls.
rings = [Path(r) for r in BORDERS['MW']['rings']]
lakes = [Path(np.array(outline))]


def points():
    """A point drawn evenly over Malawi's land: inside the border and not on Lake Malawi."""
    while True:
        x, y = RNG.uniform(W[0], W[-1] + .25), RNG.uniform(S[0], S[-1] + .25)
        if any(r.contains_point((x, y)) for r in rings) and not lakes[0].contains_point((x, y)):
            return y, x


def control(make):
    """1,000 random places on Malawi's land, each turned into (place cells, land around) by make(y, x); places with no land cell
    are skipped and drawn again. Returns the "times the land around" of each place, in FLASHMAP and in WGLC."""
    out = []
    while len(out) < 1000:
        a, b = make(*points())
        if a.any() and b.any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(out).T


def disc(km):
    def make(y, x):
        a = near(y, x, km) & land
        return a, within(a, 100) & land & ~a
    return make


def ring(km):
    def make(y, x):
        d = np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y)))
        return land & (d > km) & (d <= km + 25), land & (d > km + 50) & (d <= km + 100)
    return make


CTRL = {'city': control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land))}
P = [2.5, 5, 50, 95, 97.5]
print('\ncity control, 1,000 random places on Malawi\'s land: percentiles 2.5, 5, 50, 95, 97.5 of "times the land around": FLASHMAP',
      np.round(np.percentile(CTRL['city'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['city'][1], P), 2))
for name, (a, _) in WM.items():
    km = np.sqrt(KM2[a].sum() / np.pi)
    CTRL[name] = control(disc(km))
    print(f'water control for {name}: 1,000 random round patches of land, radius {km:.0f} km: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
          np.round(np.percentile(CTRL[name][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[name][1], P), 2))
km = np.sqrt(KM2[L].sum() / np.pi)
CTRL['shore'] = control(ring(km))
print(f'shore control: land 0-25 km outside 1,000 random round patches of radius {km:.0f} km, against 50-100 km outside: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
      np.round(np.percentile(CTRL['shore'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['shore'][1], P), 2))
for name, (a, b) in list(WM.items()) + list(SH.items()) + list(CM.items()):
    if not a.any():
        continue
    c = CTRL.get(name, CTRL['shore'] if name in SH else CTRL['city'])
    out = []
    for k, G in enumerate((FL, WG)):
        v = ratio(G, a, b)
        out.append(f'{v:.2f}, random as far on the same side: {int((c[k] >= v).sum()) if v >= 1 else int((c[k] <= v).sum())} of 1000')
    print(f'{name}: FLASHMAP {out[0]} | WGLC {out[1]}')

# Malawi's border takes in its part of Lake Malawi, so the country's map holds lake cells.
mwl = mwb & L
print(f'\ncells inside Malawi\'s border whose centre is on Lake Malawi: {int(mwl.sum())} of {int(mwb.sum())} | FLASHMAP {FL[:, mwl].sum() / 7 / KM2[mwl].sum():.2f} per km2 a year,'
      f' WGLC {WG[:, mwl].sum() / 7 / KM2[mwl].sum():.2f} | Malawi\'s land cells ({int(mw.sum())}): FLASHMAP {FL[:, mw].sum() / 7 / KM2[mw].sum():.2f}, WGLC {WG[:, mw].sum() / 7 / KM2[mw].sum():.2f}')
print(f'share of all strokes inside Malawi\'s border that fall on its lake cells: FLASHMAP {FL[:, mwl].sum() / FL[:, mwb].sum():.3f}, WGLC {WG[:, mwl].sum() / WG[:, mwb].sum():.3f}'
      f' | share of the area: {KM2[mwl].sum() / KM2[mwb].sum():.3f}')
my = Y[mwb]
print(f'cell size: {111.19 * .25:.1f} km north-south; east-west {111.19 * .25 * np.cos(np.radians(my.max())):.1f} km in the far north and {111.19 * .25 * np.cos(np.radians(my.min())):.1f} km in the far south')
