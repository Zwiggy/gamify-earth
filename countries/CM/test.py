"""Cameroon: does lightning change from the wet south to the dry far north, does the coast (and Mount Cameroon) get a different
amount from the land further in, does Lake Chad, and do the biggest cities? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); everything is run in it too, as a second opinion
The data is a count per day and cell of about 28 km (0.25 degrees: 27.8 km north-south, 27.1 to 27.8 km east-west in Cameroon),
so masts cannot be tested. Things 30 km wide or more can.
1. South to north: strokes per km2 in bands of one degree of latitude (simple straight lines, not drawn from anything), in
   Cameroon and, as a control, in the land at the same latitudes west of Cameroon (west of 8.5 E: Nigeria, Niger, Benin; it has no land south of 4 N) and
   east of it (east of 16.25 E: Chad, the Central African Republic). If the neighbours show the same slope, it is not Cameroon's.
   Second control: 1,000 random places drawn evenly over Cameroon, the cell under each, grouped by latitude, to show how much
   places in one band differ among themselves.
2. The coast: Cameroonian land cells within 50 km of a sea cell, against Cameroonian land further in, then bands by distance from
   the sea against the land more than 300 km in; only south of 7 N (north of it every cell is more than 300 km from the sea).
   Sea: a cell whose centre is inside no country's border. Sea cells are never land. Control: the place test below on 1,000
   random places in Cameroon within 50 km of the sea, and on 1,000 more than 300 km from it.
3. Places (Mount Cameroon and six cities): the cells whose centre is within 25 km of the place, against the land cells 50 to 150 km
   away (land of any country, never sea or lake; for Mount Cameroon this takes in part of Bioko, Equatorial Guinea). Controls: the
   same test on 1,000 random places drawn evenly over Cameroon; on 1,000 random places in Cameroon at about the same distance from
   the sea (within 50 km of the place's); and on 1,000 within one degree of latitude of the place.
4. Waters: the cells whose centre is on the lake, against the land cells within 100 km. Lake Chad's Natural Earth outline is only
   the open water of its southern pool, on the borders of Cameroon, Chad and Nigeria. Control: the lake's own cells moved to
   1,000 random places where every moved cell is land and, for Lake Chad, between 11.5 and 14.5 N (the same dry belt), for the
   M'Bakaou reservoir anywhere in Cameroon.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. The controls decide the reading."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 2.0, 0.0, 24.0, 16.0   # wider than fetch.py's box: land 150 km around Cameroon, and the dry belt east and west of Lake Chad
RNG = np.random.default_rng(1)
PLACES = [('Mount Cameroon (summit)', 4.20, 9.17), ('Douala', 4.05, 9.70), ('Yaounde', 3.87, 11.52), ('Bamenda', 5.96, 10.15),
          ('Bafoussam', 5.48, 10.42), ('Garoua', 9.30, 13.40), ('Maroua', 10.59, 14.32)]
WATERS = [('Lake Chad', 'Lake Chad', (11.5, 14.5)), ("M'Bakaou reservoir", "M'Bakaou Reservoir", None)]

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
FL = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
del n
lat, lon, months, w, _ = wglc.read(sys.argv[3], box=BOX)
assert abs(lat[0] - S[0] - 1 / 24) < 1e-6 and abs(lon[0] - W[0] - 1 / 24) < 1e-6   # three by three WGLC cells make one cell here
WG = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))[2019 - months[0][0]:2026 - months[0][0]]
del w
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings):
    m = np.zeros(len(PTS), bool)
    for r in rings:
        m |= Path(r).contains_points(PTS)
    return m.reshape(X.shape)


ALL = [r for b in BORDERS.values() for r in b['rings'] if (lambda a: a[:, 0].max() > BOX[0] and a[:, 0].min() < BOX[2]
       and a[:, 1].max() > BOX[1] and a[:, 1].min() < BOX[3])(np.array(r))]
countries = inside(ALL)
sea = ~countries
cm = inside(BORDERS['CM']['rings'])
shape, water = {}, np.zeros(X.shape, bool)
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(BOX[0] < p[0][0][0] < BOX[2] and BOX[1] < p[0][0][1] < BOX[3] for p in polys):
        m = inside([p[0] for p in polys])
        water |= m
        key = f['properties'].get('name') or 'unnamed'
        shape[key] = shape.get(key, np.zeros(X.shape, bool)) | m
land = countries & ~water
cml = cm & land
sy, sx = Y[sea], X[sea]


def seadist(y, x):
    return np.hypot((sy - y) * 111.19, (sx - x) * 111.19 * np.cos(np.radians(y))).min()


KM = np.array([seadist(y, x) for x, y in PTS]).reshape(X.shape)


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
    if not a.any() or not b.any():
        print(f'| {name} | {a.sum()} | - | {b.sum()} | - | - | - | - |', flush=True)
        return None
    A, B = G[:, a].sum(1), G[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    t = (A.sum() / ka) / (B.sum() / kb)
    d = 3 if G is WG else 2
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.{d}f} | {b.sum()} | {B.sum() / kb / 7:.{d}f} | {t:.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return t


HEAD = '| Place | Cells | Strokes per km2 a year | Cells it is set against | Strokes per km2 a year | Times the other set | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'

# 1. South to north
west, east = land & (X < 8.5) & ~cm, land & (X > 16.25) & ~cm
for G, net in ((FL, 'FLASHMAP'), (WG, 'WGLC')):
    print(f'\n1. SOUTH TO NORTH, {net}: strokes per km2 a year by band of latitude (cells), and the band over its own area\'s mean')
    print('| Band | Cameroon | West of Cameroon (west of 8.5 E) | East of Cameroon (east of 16.25 E) |\n|---|---|---|---|')
    d = 3 if G is WG else 2
    for a in range(2, 13):
        row = []
        for m0 in (cml, west, east):
            m = m0 & (Y > a) & (Y <= a + 1)
            row.append(f'{G[:, m].sum() / 7 / KM2[m].sum():.{d}f} ({int(m.sum())})' if m.any() else '-')
        print(f'| {a}-{a + 1} N | ' + ' | '.join(row) + ' |')
    print(HEAD)
    for lab, m0 in (('Cameroon', cml), ('west of Cameroon', west), ('east of Cameroon', east)):
        n_, s_ = m0 & (Y > 10) & (Y <= 13), m0 & (Y > 2) & (Y <= 4)
        test(f'{lab}: 10-13 N against 2-4 N', n_, s_, G)
        test(f'{lab}: 6-8 N against 2-4 N', m0 & (Y > 6) & (Y <= 8), s_, G)
        test(f'{lab}: 10-13 N against 6-8 N', n_, m0 & (Y > 6) & (Y <= 8), G)
RINGS = [Path(p) for p in BORDERS['CM']['rings']]


def points(k, keep=lambda y, x: True):
    """k random points drawn evenly by area over Cameroon (a point is kept with a chance in proportion to cos(latitude))."""
    out = []
    while len(out) < k:
        x, y = RNG.uniform(8.4, 16.3), RNG.uniform(1.6, 13.2)
        if RNG.uniform() <= np.cos(np.radians(y)) / np.cos(np.radians(1.6)) and any(p.contains_point((x, y)) for p in RINGS) and keep(y, x):
            out.append((y, x))
    return out


P = np.array(points(1000))
iy, ix = ((P[:, 0] - S[0]) // .25).astype(int), ((P[:, 1] - W[0]) // .25).astype(int)
for G, net in ((FL, 'FLASHMAP'), (WG, 'WGLC')):
    v = G.sum(0)[iy, ix] / 7 / KM2[iy, ix]
    print(f'control, 1,000 random places in Cameroon, {net}: the cell under each, strokes per km2 a year, percentiles 5, 25, 50, 75, 95, by band:')
    for a, b in ((2, 4), (4, 6), (6, 8), (8, 10), (10, 13)):
        k = (P[:, 0] > a) & (P[:, 0] <= b)
        print(f'    {a}-{b} N: {int(k.sum())} places:', np.round(np.percentile(v[k], [5, 25, 50, 75, 95]), 3 if G is WG else 2))
    vn, vs = v[P[:, 0] > 10], v[P[:, 0] <= 4]
    print(f'    random places north of 10 N above the middle place south of 4 N: {int((vn > np.median(vs)).sum())} of {len(vn)};'
          f' above the lowest 5 % south of 4 N: {int((vn > np.percentile(vs, 5)).sum())} of {len(vn)}')

# 2. The coast, south of 7 N, Cameroonian land only
nl = cml & (Y <= 7)
far = nl & (KM > 300)
COASTS = [('coast, land within 50 km of the sea, against all land further in', nl & (KM <= 50), nl & (KM > 50)),
          ('coast, 0-50 km, against the next band, 50-100 km', nl & (KM <= 50), nl & (KM > 50) & (KM <= 100))]
for a, b in ((0, 50), (50, 100), (100, 200), (200, 300)):
    COASTS.append((f'band {a}-{b} km from the sea, against land more than 300 km in', nl & (KM > a) & (KM <= b), far))
COASTS.append(('coast 0-50 km without the cells within 50 km of Mount Cameroon, against all land further in',
               nl & (KM <= 50) & ~near(4.20, 9.17, 50), nl & (KM > 50)))
for G, net in ((FL, 'FLASHMAP'), (WG, 'WGLC')):
    print(f'\n2. THE COAST, south of 7 N, {net}\n' + HEAD)
    for name, a, b in COASTS:
        test(name, a, b, G)
print('cells within 50 km of Mount Cameroon in the coast band:', int((nl & (KM <= 50) & near(4.20, 9.17, 50)).sum()))


# 3. Places
def place(y, x):
    return near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land


got = {}
for G, net in ((FL, 'FLASHMAP'), (WG, 'WGLC')):
    print(f'\n3. PLACES, {net}\n' + HEAD)
    for name, y, x in PLACES:
        got[name, net] = test(name, *place(y, x), G)
for name, y, x in PLACES:
    print(f'    {name} is {seadist(y, x):.0f} km from the nearest sea cell centre')


def control(keep):
    """The place test on 1,000 random places; a place with no land cell in its circle or its ring is drawn again."""
    r = []
    while len(r) < 1000:
        a, b = place(*points(1, keep)[0])
        if a.any() and b.any():
            r.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(r).T


def far_side(r, t):
    return int((r >= round(t, 2) - 1e-9).sum()) if t >= 1 else int((r <= round(t, 2) + 1e-9).sum())


def show(label, r, names):
    print(f'\ncontrol, {label}: percentiles 2.5, 5, 25, 50, 75, 95, 97.5 of "times the land around": FLASHMAP',
          np.round(np.percentile(r[0], [2.5, 5, 25, 50, 75, 95, 97.5]), 2), '| WGLC', np.round(np.percentile(r[1], [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
    for name in names:
        print(f'    {name}: FLASHMAP {got[name, "FLASHMAP"]:.2f}, random places as far from 1 on the same side {far_side(r[0], got[name, "FLASHMAP"])} of {len(r[0])}'
              f' | WGLC {got[name, "WGLC"]:.2f}, {far_side(r[1], got[name, "WGLC"])} of {len(r[1])}')


show('1,000 random places in Cameroon', control(lambda y, x: True), [p[0] for p in PLACES])
for name, py, px in PLACES:
    dc = seadist(py, px)
    show(f'1,000 random places in Cameroon {max(0, dc - 50):.0f}-{dc + 50:.0f} km from the sea (for {name})',
         control(lambda y, x: abs(seadist(y, x) - dc) <= 50), [name])
    show(f'1,000 random places in Cameroon at {py - 1:.2f}-{py + 1:.2f} N (for {name})', control(lambda y, x: abs(y - py) <= 1), [name])
for label, keep in (('within 50 km of the sea', lambda y, x: seadist(y, x) <= 50), ('more than 300 km from the sea', lambda y, x: seadist(y, x) > 300)):
    r = control(keep)
    print(f'\ncontrol, 1,000 random places in Cameroon {label}: percentiles 2.5, 5, 25, 50, 75, 95, 97.5: FLASHMAP',
          np.round(np.percentile(r[0], [2.5, 5, 25, 50, 75, 95, 97.5]), 2), '| WGLC', np.round(np.percentile(r[1], [2.5, 5, 25, 50, 75, 95, 97.5]), 2))

# 4. Waters
print('\n4. WATERS\n' + HEAD)
WM = {}
for name, key, _ in WATERS:
    L = shape[key]
    WM[name] = L, within(L, 100) & land
    for G in (FL, WG):
        got[name, 'FLASHMAP' if G is FL else 'WGLC'] = test(name + ('' if G is FL else ' (WGLC)'), *WM[name], G)
    print(f'    {name}: cells {[(float(a), float(b)) for a, b in zip(Y[L], X[L])]}, of them inside Cameroon: {int((L & cm).sum())}')
    b = WM[name][1]
    print(f'    {name}, times the land around by year, FLASHMAP:', np.round((FL[:, L].sum(1) / KM2[L].sum()) / (FL[:, b].sum(1) / KM2[b].sum()), 2),
          '| WGLC:', np.round((WG[:, L].sum(1) / KM2[L].sum()) / (WG[:, b].sum(1) / KM2[b].sum()), 2))
for name, key, band in WATERS:
    L, _ = WM[name]
    li, lj = np.nonzero(L)
    r, tries = [], 0
    while len(r) < 1000 and tries < 200000:
        tries += 1
        di, dj = RNG.integers(-li.min(), len(S) - li.max()), RNG.integers(-lj.min(), len(W) - lj.max())
        a = np.zeros(X.shape, bool)
        a[li + di, lj + dj] = True
        if not land[a].all() or (di, dj) == (0, 0):
            continue
        if band and not band[0] <= Y[a].mean() <= band[1]:
            continue
        if not band and not cm[a].all():
            continue
        b = within(a, 100) & land & ~a
        if b.any():
            r.append((ratio(FL, a, b), ratio(WG, a, b)))
    r = np.array(r).T
    where = f'between {band[0]} and {band[1]} N, on land of any country' if band else 'in Cameroon'
    show(f'{name}\'s cells moved to {r.shape[1]} random places {where}', r, [name])
