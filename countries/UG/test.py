"""Uganda: do the big lakes, Lake Victoria's shore and the biggest cities get a different amount of lightning from what is
around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); everything is run in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Waters: the cells whose centre is on the water, against the land cells within 100 km. Lake Victoria is taken whole, with its
parts in Kenya and Tanzania (as in the Tanzania pull request, countries/TZ), and with only Uganda's part (the lake cells inside
Uganda's border). Lakes Albert, Edward and Kyoga (with Lake Kwania, its western arm, which Natural Earth draws apart) are
taken whole. Lake George is not in Natural Earth's 1:10 million lakes and is smaller than a cell, so it is tested as a place:
the cells whose centre is within 20 km of a point typed in by hand, against the land cells 50 to 150 km away.
Shore: the land cells next to a Lake Victoria cell (centres within 30 km of a lake cell's centre), against the land cells
60 to 110 km from the nearest lake cell centre; for the whole lake, and on Uganda's side only.
Cities: the land cells whose centre is within 25 km of the city centre (typed in by hand), against the land cells 50 to 150 km
away. Kampala and Jinja lie on Lake Victoria's shore, so their lake cells are left out, and the land around them holds both
shore and inland.
"Times what is around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. The controls decide the reading:
- for each lake, its own shape (the same lake cells) moved to 1,000 places: the shape's middle put on points drawn evenly over
  Uganda's land, keeping the cells that fall on land (at least half of them must), against the land within 100 km;
- for the shore, the same moved shapes of Lake Victoria (whole, or Uganda's part): the land next to the moved shape against
  the land 60 to 110 km from it. The moved shape is land, not water, so this asks whether being next to any patch that size
  gives the figure; it is a weak control;
- for the cities and Lake George, the same test on 1,000 random places on Uganda's land (points drawn evenly over it);
- for Kampala and Jinja also 1,000 random places on the land around Lake Victoria (any country) about as far from the lake's
  cells as the city (within 10 km of the city's distance), with the same test. That asks whether the city differs from other
  places on the same shore.
For each row the control says how many random places are as far from 1 on the same side.
Land means cells whose centre is inside any country's border in the project and not on a lake. Uganda has no sea."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 26.5, -5.0, 38.25, 7.75   # wider than fetch.py's box: all of Lake Victoria moved anywhere in Uganda, and 100 km around it
RNG = np.random.default_rng(1)
CITIES = [('Kampala', 0.32, 32.58), ('Jinja', 0.44, 33.20), ('Gulu', 2.78, 32.30), ('Mbarara', -0.61, 30.65), ('Mbale', 1.08, 34.18)]
SHORE_CITIES = ('Kampala', 'Jinja')
GEORGE = ('Lake George (a place, 20 km around its middle)', 0.03, 30.20)   # typed in by hand, like the city centres
WATERS = [('Lake Victoria, whole', ('Lake Victoria',)), ('Lake Albert, whole', ('Lake Albert',)),
          ('Lake Edward, whole', ('Lake Edward',)), ('Lake Kyoga with Lake Kwania', ('Lake Kyoga', 'Lake Kwania'))]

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


country = np.any([inside(b['rings']) for b in BORDERS.values()], axis=0)
shape, water, outline = {}, np.zeros(X.shape, bool), {}
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        m = inside([p[0] for p in polys])
        water |= m
        name = f['properties'].get('name')
        if name:
            shape[name] = shape.get(name, np.zeros(X.shape, bool)) | m
            outline[name] = outline.get(name, []) + [np.array(p[0]) for p in polys]
land = country & ~water
ugb = inside(BORDERS['UG']['rings'])
ug = ugb & land
print('cells whose centre is in no country, inside the box read:', int((~country & ~water).sum()), '(none are sea: the nearest sea is east of the box)')


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


def dist_to(mask):
    out = np.full(X.shape, 1e9)
    for y, x in zip(Y[mask], X[mask]):
        out = np.minimum(out, np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))))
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


def shore(lk, keep=None):
    """Land next to the lake cells lk (centres within 30 km of a lake cell centre), and land 60 to 110 km from them."""
    dd = dist_to(lk)
    k = land if keep is None else keep
    return k & (dd <= 30) & ~lk, k & (dd > 60) & (dd <= 110) & ~lk


V = shape['Lake Victoria']
WM = {}
for name, keys in WATERS:
    m = np.any([shape[k] for k in keys], axis=0)
    WM[name] = m, within(m, 100) & land
WM['Lake Victoria, Uganda\'s part'] = V & ugb, within(V & ugb, 100) & land
SH = {'Shore: land next to Lake Victoria, all sides': shore(V), 'Shore, Ugandan side': shore(V, ug)}
CM = {GEORGE[0]: (near(GEORGE[1], GEORGE[2], 20) & land, near(GEORGE[1], GEORGE[2], 150) & ~near(GEORGE[1], GEORGE[2], 50) & land)}
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
dV = dist_to(V)
for name, y, x in CITIES:
    CM[name] = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    ca |= CM[name][0]
    cb |= CM[name][1]
    print(f'{name}: land cells within 25 km {int(CM[name][0].sum())} | lake cells within 25 km left out {int((near(y, x, 25) & water).sum())}'
          f' | km from the city to the nearest Lake Victoria cell centre {float(np.min(np.hypot((Y[V] - y) * 111.19, (X[V] - x) * 111.19 * np.cos(np.radians(y))))):.0f}')
CM['All five cities together'] = ca, cb & ~ca
for name, (a, _) in WM.items():
    print(f'{name}: cells with their centre on it {int(a.sum())} | of them inside Uganda\'s border {int((a & ugb).sum())}')
print('Lake George in Natural Earth\'s lakes read here:', 'Lake George' in shape and bool((shape['Lake George'] & near(GEORGE[1], GEORGE[2], 50)).any()),
      f'| cells within 20 km of the point typed in: {int(CM[GEORGE[0]][0].sum())}, of them on a lake: {int((near(GEORGE[1], GEORGE[2], 20) & water).sum())}')
HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times what is around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
ALL = list(WM.items()) + list(SH.items()) + list(CM.items())
for label, G in (('FLASHMAP, ground strokes 2019-2025', FL), ('WGLC (WWLLN network), strokes 2019-2025, same cells', WG)):
    print(f'\n{label}\n' + HEAD)
    for name, (a, b) in ALL:
        test(name, a, b, G)

# Controls.
paths = [Path(r) for r in BORDERS['UG']['rings']]
lakepaths = [Path(q) for k in outline for q in outline[k]]
around = [Path(r) for c in ('UG', 'KE', 'TZ') for r in BORDERS[c]['rings']]    # the countries on Lake Victoria
iy, ix = np.indices(X.shape)


def points():
    """A point drawn evenly over Uganda's land: inside the border and not on a lake."""
    while True:
        x, y = RNG.uniform(29.5, 35.0), RNG.uniform(-1.5, 4.25)
        if any(r.contains_point((x, y)) for r in paths) and not any(q.contains_point((x, y)) for q in lakepaths):
            return y, x


def shore_point(km):
    """A point on land anywhere around Lake Victoria whose distance to the nearest lake cell centre is within 10 km of km."""
    while True:
        x, y = RNG.uniform(31.0, 35.5), RNG.uniform(-3.5, 1.0)
        if any(q.contains_point((x, y)) for q in lakepaths) or not any(r.contains_point((x, y)) for r in around):
            continue
        dd = float(np.min(np.hypot((Y[V] - y) * 111.19, (X[V] - x) * 111.19 * np.cos(np.radians(y)))))
        if abs(dd - km) <= 10:
            return y, x


def control(make, where=points):
    """1,000 random places, each turned into (place cells, cells around) by make(y, x); places with no cell in either set
    are skipped and drawn again. Returns the "times what is around" of each place, in FLASHMAP and in WGLC."""
    out = []
    while len(out) < 1000:
        a, b = make(*where())
        if a.any() and b.any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(out).T


def moved(lk):
    """make(y, x) for the lake cells lk moved so that their middle cell lands on the cell holding (y, x). Keeps the moved
    cells that are land; returns nothing (and the point is drawn again) if fewer than half are."""
    ci, cj = int(round(iy[lk].mean())), int(round(ix[lk].mean()))
    di, dj = iy[lk] - ci, ix[lk] - cj

    def place(y, x):
        i0, j0 = int((y - S[0]) // .25), int((x - W[0]) // .25)
        i, j = di + i0, dj + j0
        ok = (i >= 0) & (i < X.shape[0]) & (j >= 0) & (j < X.shape[1])
        m = np.zeros(X.shape, bool)
        m[i[ok], j[ok]] = True
        m &= land
        return m if m.sum() >= max(1, lk.sum() / 2) else None
    return place


def lake_make(lk):
    place = moved(lk)

    def make(y, x):
        a = place(y, x)
        if a is None:
            return np.zeros(X.shape, bool), np.zeros(X.shape, bool)
        return a, within(a, 100) & land & ~a
    return make


def shore_make(lk, only_ug):
    place = moved(lk)

    def make(y, x):
        a = place(y, x)
        if a is None:
            return np.zeros(X.shape, bool), np.zeros(X.shape, bool)
        dd = dist_to(a)
        k = (ug if only_ug else land) & ~a
        return k & (dd <= 30), k & (dd > 60) & (dd <= 110)
    return make


def city(km):
    return lambda y, x: (near(y, x, km) & land, near(y, x, 150) & ~near(y, x, 50) & land)


P = [2.5, 5, 50, 95, 97.5]
CTRL = {'city': control(city(25)), GEORGE[0]: control(city(20))}
print('\ncity control, 1,000 random places on Uganda\'s land: percentiles 2.5, 5, 50, 95, 97.5 of "times what is around": FLASHMAP',
      np.round(np.percentile(CTRL['city'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['city'][1], P), 2))
print('Lake George control, the same with 20 km: FLASHMAP', np.round(np.percentile(CTRL[GEORGE[0]][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[GEORGE[0]][1], P), 2))
for name, y, x in CITIES:
    if name in SHORE_CITIES:
        km = float(np.min(np.hypot((Y[V] - y) * 111.19, (X[V] - x) * 111.19 * np.cos(np.radians(y)))))
        CTRL[name + ' (shore)'] = control(city(25), lambda km=km: shore_point(km))
        print(f'shore control for {name}: 1,000 random places on land around Lake Victoria {km - 10:.0f}-{km + 10:.0f} km from the nearest lake cell centre: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
              np.round(np.percentile(CTRL[name + ' (shore)'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[name + ' (shore)'][1], P), 2))
for name, (a, _) in WM.items():
    CTRL[name] = control(lake_make(a))
    print(f'water control for {name}: its own {int(a.sum())} cells moved to 1,000 places on Uganda\'s land: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
          np.round(np.percentile(CTRL[name][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[name][1], P), 2))
CTRL['Shore: land next to Lake Victoria, all sides'] = control(shore_make(V, False))
CTRL['Shore, Ugandan side'] = control(shore_make(V & ugb, True))
for name in SH:
    print(f'shore control for {name}: land next to Lake Victoria\'s shape ({"whole" if "all" in name else "Uganda\'s part"}) moved to 1,000 places, against 60-110 km: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
          np.round(np.percentile(CTRL[name][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[name][1], P), 2))
print()
for name, (a, b) in ALL:
    if not a.any():
        continue
    keys = [name] if name in CTRL else ['city']
    if name in SHORE_CITIES:
        keys = ['city', name + ' (shore)']
    for key in keys:
        c = CTRL[key]
        out = []
        for k, G in enumerate((FL, WG)):
            v = ratio(G, a, b)
            out.append(f'{v:.2f}, random as far on the same side: {int((c[k] >= v).sum()) if v >= 1 else int((c[k] <= v).sum())} of 1000')
        print(f'{name} [{"shore control" if "shore)" in key else "control"}]: FLASHMAP {out[0]} | WGLC {out[1]}')

# Uganda's border takes in its parts of Lakes Victoria, Albert and Edward and Lake Kyoga, so the country's map holds lake cells.
ugl = ugb & water
print(f'\ncells inside Uganda\'s border whose centre is on a lake: {int(ugl.sum())} of {int(ugb.sum())} | FLASHMAP {FL[:, ugl].sum() / 7 / KM2[ugl].sum():.2f} per km2 a year,'
      f' WGLC {WG[:, ugl].sum() / 7 / KM2[ugl].sum():.2f} | Uganda\'s land cells ({int(ug.sum())}): FLASHMAP {FL[:, ug].sum() / 7 / KM2[ug].sum():.2f}, WGLC {WG[:, ug].sum() / 7 / KM2[ug].sum():.2f}')
print(f'share of all strokes inside Uganda\'s border that fall on its lake cells: FLASHMAP {FL[:, ugl].sum() / FL[:, ugb].sum():.3f}, WGLC {WG[:, ugl].sum() / WG[:, ugb].sum():.3f}'
      f' | share of the area: {KM2[ugl].sum() / KM2[ugb].sum():.3f}')
ty = Y[ugb]
print(f'cell size: {111.19 * .25:.1f} km north-south; east-west {111.19 * .25 * np.cos(np.radians(ty.max())):.1f} km in the far north and {111.19 * .25 * np.cos(np.radians(ty.min())):.1f} km in the far south')
