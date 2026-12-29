"""Ethiopia: do the big lakes and Addis Ababa get a different amount of lightning from the land around them, and how far apart
are the wet west and the dry east? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); everything is tested in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Regions: drawn by hand with straight lines of latitude and longitude, inside Ethiopia (see REGIONS). Each pair is compared as
strokes per km2 in the first over strokes per km2 in the second.
City: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
Waters: the cells whose centre is on the water, against the land cells within 100 km. Each lake is taken whole, also the
parts in neighbouring countries.
"Times" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from resampling the
seven years 2,000 times; it covers the difference between years only. The controls at the end decide the reading:
- for the city, the same test on 1,000 random places in Ethiopia (points drawn evenly over the country);
- for each water, its own shape moved to 1,000 random places whose centre falls in Ethiopia, kept only where every moved cell
  is on land and on no lake, against the land within 100 km of the moved shape;
- for each pair of regions, 1,000 pairs of random round patches of land in Ethiopia with the same areas as the two regions.
For each row the control says how many random cases are as far from 1 on the same side.
Land means cells whose centre is inside Ethiopia or a neighbour (with Uganda and Yemen) and not on a lake; the sea is never
land. Somaliland is not in data/borders.json (Somalia's border there leaves it out), so its cells are not land either: they are
never used as the land around anything.
The patches for the regions are the cells of Ethiopia nearest to a random point until they reach the area: round inside the
country, cut off at its border."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 31.5, 2.0, 49.5, 16.25   # wider than fetch.py's box: the land 150 km around every place in Ethiopia, and all of Lake Turkana
RNG = np.random.default_rng(1)
CITIES = [('Addis Ababa', 9.03, 38.74)]
WATERS = [('Lake Tana', ['Lake Tana']), ('Lake Abaya and Lake Chamo', ['Lake Abaya', 'Lake Chamo']),
          ('Koka Reservoir', ['Koka Reservoir']), ('Lake Turkana', ['Lake Turkana'])]   # name shown, names in Natural Earth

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


et = inside(BORDERS['ET']['rings'])
land = np.zeros(X.shape, bool)
for c in ('ET', 'ER', 'DJ', 'SO', 'KE', 'SS', 'SD', 'UG', 'YE'):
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
print('cells in the box:', X.size, '| land:', int(land.sum()), '| on a lake:', int(water.sum()), '| neither (the sea, and Somaliland, which has no border in data/borders.json):', int((~land & ~water).sum()))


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


# Regions drawn by hand with straight lines, inside Ethiopia only. The wet west is the north-west region of check.py.
REGIONS = {'the north-west, west of 38 E and north of 9 N': et & (X < 38) & (Y >= 9),
           'the Ogaden, east of 42 E and south of 9 N': et & (X >= 42) & (Y < 9),
           'the Afar lowland, east of 40.5 E and north of 10.5 N': et & (X >= 40.5) & (Y >= 10.5)}
PAIRS = [('the north-west, west of 38 E and north of 9 N', 'the Ogaden, east of 42 E and south of 9 N'),
         ('the north-west, west of 38 E and north of 9 N', 'the Afar lowland, east of 40.5 E and north of 10.5 N')]
HEAD = '| Place | Cells | Strokes per km2 a year | Cells to compare | Strokes per km2 a year | Times | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
TESTS = {}
for a, b in PAIRS:
    TESTS[f'{a} against {b}'] = ('pair', REGIONS[a], REGIONS[b])
for name, y, x in CITIES:
    TESTS[name] = ('city', near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land)
for name, keys in WATERS:
    L = np.zeros(X.shape, bool)
    for k in keys:
        L |= shape[k]
    TESTS[name] = ('water', L, within(L, 100) & land)
for G, lab in ((FL, 'FLASHMAP, ground strokes 2019-2025'), (WG, 'WGLC (WWLLN network), strokes 2019-2025, same cells')):
    print('\n' + lab + '\n' + HEAD)
    for name, (_, a, b) in TESTS.items():
        test(name, a, b, G)

# Controls. The ranges above only cover the difference between years, not how much any place differs from the land around it.
rings = [Path(p) for p in BORDERS['ET']['rings']]


def points(k):
    out = []
    while len(out) < k:
        x, y = RNG.uniform(33.0, 48.0), RNG.uniform(3.4, 14.9)
        if any(p.contains_point((x, y)) for p in rings):
            out.append((y, x))
    return out


def control(make, k=1000):
    """k random cases, each made into (cells, cells to compare) by make(); None means drawn again.
    Returns the "times" of each case, in FLASHMAP and in WGLC, and how many draws were thrown away."""
    out, thrown = [], 0
    while len(out) < k:
        ab = make()
        if ab is None or not ab[0].any() or not ab[1].any():
            thrown += 1
            continue
        out.append((ratio(FL, *ab), ratio(WG, *ab)))
    return np.array(out).T, thrown


def cell(y, x):
    return int(round((y - S[0] - .125) * 4)), int(round((x - W[0] - .125) * 4))


def moved(L):
    """The shape L moved so that its middle cell lands on a random point in Ethiopia; None if any moved cell is off land."""
    ii, jj = np.nonzero(L)
    ci, cj = int(round(ii.mean())), int(round(jj.mean()))
    def make():
        ti, tj = cell(*points(1)[0])
        ni, nj = ii + ti - ci, jj + tj - cj
        if ni.min() < 0 or nj.min() < 0 or ni.max() >= X.shape[0] or nj.max() >= X.shape[1]:
            return None
        m = np.zeros(X.shape, bool)
        m[ni, nj] = True
        if not land[m].all():
            return None
        return m, within(m, 100) & land & ~m
    return make


def disc(y, x, area):
    """Land cells in Ethiopia nearest to (y, x) until they reach the area given."""
    dist = np.where(et, np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))), np.inf).ravel()
    order = np.argsort(dist)
    k = int(np.searchsorted(np.cumsum(KM2.ravel()[order]), area)) + 1
    m = np.zeros(X.size, bool)
    m[order[:k]] = True
    return m.reshape(X.shape)


CTRL = {}
print()
for name, (kind, a, b) in TESTS.items():
    if not a.any():
        continue
    if kind == 'city':
        c, t = control(lambda: (lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land))(*points(1)[0]))
        what = '1,000 random places in Ethiopia'
    elif kind == 'water':
        c, t = control(moved(a))
        what = f'its own shape ({int(a.sum())} cells) moved to 1,000 random places in Ethiopia, {t} draws thrown away as not all on land'
    else:
        ka, kb = KM2[a].sum(), KM2[b].sum()
        c, t = control(lambda: (lambda p, q: (disc(*p, ka), disc(*q, kb)))(*points(2)))
        what = f'1,000 pairs of random round patches of land in Ethiopia, {round(ka)} and {round(kb)} km2'
    CTRL[name] = c
    print(f'control for {name}: {what}: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP', np.round(np.percentile(c[0], [2.5, 5, 50, 95, 97.5]), 2),
          '| WGLC', np.round(np.percentile(c[1], [2.5, 5, 50, 95, 97.5]), 2), flush=True)
print()
for name, (kind, a, b) in TESTS.items():
    if not a.any():
        continue
    out = []
    for k, G in enumerate((FL, WG)):
        v, c = ratio(G, a, b), CTRL[name][k]
        out.append(f'{v:.2f}, random cases as far on the same side: {int((c >= v).sum()) if v >= 1 else int((c <= v).sum())} of 1000')
    print(f'{name}: FLASHMAP {out[0]} | WGLC {out[1]}')
