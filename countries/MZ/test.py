"""Mozambique: do the coast, big waters and big cities get a different amount of lightning from the land around them?
Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); everything is run in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Coast: Mozambique's land cells whose centre is within 50 km of a sea cell's centre, against its land cells further in, in three
bands: the north (north of 16 S), the centre (16 S to 21 S) and the south (south of 21 S). A coast cell can be partly sea, so
the coast is also tested with only the cells whose four corners are on land. The control for the coast is the same test moved
inland: the band 50 to 100 km from the sea against the land beyond 100 km. If that band shows as much, the contrast is a slow
change across the country, not something of the shore. The last coast row compares the coast with that band alone.
Waters: the cells whose centre is on the water, against the land cells within 100 km. Lake Malawi (Niassa) is taken whole,
also the parts in Malawi and Tanzania.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. The controls decide the reading:
- for the cities, the same test on 1,000 random places in Mozambique (points drawn evenly over the country);
- for each water, the same test on 1,000 random round patches of land with as many km2 as the water, centred on points drawn
  evenly over Mozambique.
For each row the control says how many random places are as far from 1 on the same side.
Land means cells whose centre is inside Mozambique or a neighbour (and Botswana) and not on a lake; sea cells are never land."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 28.5, -28.5, 42.0, -8.5   # wider than fetch.py's box: the land 150 km around every place in Mozambique, and all of Lake Malawi
RNG = np.random.default_rng(1)
CITIES = [('Maputo and Matola', [(-25.97, 32.57), (-25.96, 32.46)]), ('Beira', [(-19.84, 34.84)]), ('Nampula', [(-15.12, 39.27)]),
          ('Chimoio', [(-19.12, 33.48)]), ('Quelimane', [(-17.88, 36.89)]), ('Tete', [(-16.16, 33.59)])]
WATERS = [('Lake Malawi (Niassa)', 'Lake Malawi'), ('Cahora Bassa', 'Lago de Cahora Bassa')]   # name shown, name in Natural Earth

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


def inside(rings, pts=PTS):
    m = np.zeros(len(pts), bool)
    for r in rings:
        m |= Path(r).contains_points(pts)
    return m.reshape(X.shape) if pts is PTS else m


land = np.zeros(X.shape, bool)
for c in ('MZ', 'MW', 'TZ', 'ZM', 'ZW', 'ZA', 'SZ', 'BW'):
    land |= inside(BORDERS[c]['rings'])
sea = ~np.any([inside(b['rings']) for b in BORDERS.values()], axis=0)     # cells whose centre is in no country
shape, water = {}, np.zeros(X.shape, bool)
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        m = inside([p[0] for p in polys])
        water |= m
        key = f['properties'].get('name') or 'unnamed'
        shape[key] = shape.get(key, np.zeros(X.shape, bool)) | m
land &= ~water & ~sea
mz = inside(BORDERS['MZ']['rings']) & land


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


# The coast. Distance from each cell centre to the nearest sea cell centre.
dist = np.full(X.shape, 1e9)
for y, x in zip(Y[sea], X[sea]):
    dist = np.minimum(dist, np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))))
whole = np.ones(X.shape, bool)                                 # cells whose four corners are all on Mozambican land
for dx in (-.125, .125):
    for dy in (-.125, .125):
        whole &= inside(BORDERS['MZ']['rings'], np.c_[X.ravel() + dx, Y.ravel() + dy]).reshape(X.shape)
BANDS = [('north', Y > -16), ('centre', (Y <= -16) & (Y > -21)), ('south', Y <= -21), ('whole country', np.ones(X.shape, bool))]
COAST = {}
for name, r in BANDS:
    COAST[f'Coast, {name} (land within 50 km of the sea)'] = (mz & r & (dist <= 50), mz & r & (dist > 50))
    COAST[f'Coast, {name}, cells wholly on land'] = (mz & r & (dist <= 50) & whole, mz & r & (dist > 50))
    COAST[f'Control: band 50-100 km from the sea, {name}'] = (mz & r & (dist > 50) & (dist <= 100), mz & r & (dist > 100))
    COAST[f'Coast, {name}, against the band 50-100 km only'] = (mz & r & (dist <= 50), mz & r & (dist > 50) & (dist <= 100))
CM = {}
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for name, centres in CITIES:
    a, b = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
    for y, x in centres:
        a |= near(y, x, 25)
        b |= near(y, x, 150)
    for y, x in centres:
        b &= ~near(y, x, 50)
    CM[name] = a & land, b & land
    ca |= a & land
    cb |= b & land
CM['All six cities together'] = ca, cb & ~ca
WM = {}
for name, key in WATERS:
    L = shape[key]
    WM[name] = L, within(L, 100) & land

HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
for label, G in (('FLASHMAP, ground strokes 2019-2025', FL), ('WGLC (WWLLN network), strokes 2019-2025, same cells', WG)):
    print(f'\n{label}\n' + HEAD)
    for name, (a, b) in list(COAST.items()) + list(WM.items()) + list(CM.items()):
        test(name, a, b, G)

# Lake Malawi by shore: the cells within 50 km of the lake on its Mozambican (east) side and on the other sides, each against
# the land 50 to 150 km from the lake on the same side.
L = shape['Lake Malawi']
d50, d150 = within(L, 50) & land, within(L, 150) & land & ~within(L, 50)
side = inside(BORDERS['MZ']['rings'])
print('\nLake Malawi\'s shores\n' + HEAD)
for G in (FL, WG):
    test('Shore within 50 km, Mozambican side' + (' (WGLC)' if G is WG else ''), d50 & side, d150 & side, G)
    test('Shore within 50 km, Malawian and Tanzanian side' + (' (WGLC)' if G is WG else ''), d50 & ~side, d150 & ~side, G)

# Controls.
rings = [Path(p) for p in BORDERS['MZ']['rings']]


def points():
    while True:
        x, y = RNG.uniform(W[0], W[-1] + .25), RNG.uniform(S[0], S[-1] + .25)
        if any(p.contains_point((x, y)) for p in rings):
            return y, x


def control(make):
    """1,000 random places in Mozambique, each turned into (place cells, land around) by make(y, x); places with no land cell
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


CTRL = {'city': control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land))}
P = [2.5, 5, 50, 95, 97.5]
print('\ncity control, 1,000 random places in Mozambique: percentiles 2.5, 5, 50, 95, 97.5 of "times the land around": FLASHMAP',
      np.round(np.percentile(CTRL['city'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['city'][1], P), 2))
for name, (L, _) in WM.items():
    km = np.sqrt(KM2[L].sum() / np.pi)
    CTRL[name] = control(disc(km))
    print(f'water control for {name}: 1,000 random round patches of land, radius {km:.0f} km: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
          np.round(np.percentile(CTRL[name][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[name][1], P), 2))
for name, (a, b) in list(WM.items()) + list(CM.items()):
    if not a.any():
        continue
    out = []
    for k, G in enumerate((FL, WG)):
        v, c = ratio(G, a, b), CTRL.get(name, CTRL['city'])[k]
        out.append(f'{v:.2f}, random {"patches" if name in WM else "places"} as far on the same side: {int((c >= v).sum()) if v >= 1 else int((c <= v).sum())} of 1000')
    print(f'{name}: FLASHMAP {out[0]} | WGLC {out[1]}')
# Mozambique's border takes in its part of Lake Malawi, so the country's map holds lake cells.
mzl = inside(BORDERS['MZ']['rings']) & shape['Lake Malawi']
print(f'\ncells inside Mozambique\'s border whose centre is on Lake Malawi: {int(mzl.sum())} | FLASHMAP {FL[:, mzl].sum() / 7 / KM2[mzl].sum():.2f} per km2 a year,'
      f' WGLC {WG[:, mzl].sum() / 7 / KM2[mzl].sum():.2f} | Mozambique\'s land cells: FLASHMAP {FL[:, mz].sum() / 7 / KM2[mz].sum():.2f}, WGLC {WG[:, mz].sum() / 7 / KM2[mz].sum():.2f}')
mzy = Y[inside(BORDERS['MZ']['rings'])]
print(f'cell size: {111.19 * .25:.1f} km north-south; east-west {111.19 * .25 * np.cos(np.radians(mzy.max())):.1f} km in the far north and {111.19 * .25 * np.cos(np.radians(mzy.min())):.1f} km in the far south')
