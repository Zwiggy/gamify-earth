"""Gabon: does the coast get a different amount of lightning from the land further in, does the sea just offshore get a different
amount from the land on the coast, and do the biggest towns get a different amount from the land around them?
Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE WGLC_FILE lakes.geojson
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); used to see whether a second network finds the same
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
The data is a count per day and cell of about 28 km (0.25 degrees: 27.8 km north-south and 27.7 to 27.8 km east-west in Gabon,
which lies on the equator), so masts cannot be tested. Things 30 km wide or more can.
Sea: a cell whose centre is inside no country's border. Sea cells are never land. Distance from the sea is from a cell centre to
the nearest sea cell centre.
Coast: Gabonese land cells within 50 km of the sea against Gabonese land further in, north and south of 1 S and together; bands
by distance from the sea, each against the Gabonese land more than 300 km from the sea and against the band 200-300 km; and the
first band with only the cells whose four corners are all on land.
Offshore: sea cells whose nearest land cell is in Gabon, in bands by distance from that land (0-50, 50-100, 100-200 km), each
against the Gabonese land within 50 km of the sea.
Towns: the cells whose centre is within 25 km of the town centre, against the land cells 50 to 150 km away. Land here may be in a
neighbouring country but never sea. Lac Onangue, the one Natural Earth lake in the box: the cells whose centre is on it, against
the land cells within 100 km; but no cell has its centre on it, so it cannot be tested (the script says so).
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. The controls decide the reading:
  - the town test on 1,000 random places drawn evenly over Gabon, and for each town on 1,000 random places at about the same
    distance from the sea (within 50 km of the town's), and for Franceville also on 1,000 random places in the south-east;
  - for the lake, its own shape moved to 1,000 random places in Gabon, on land;
  - for the coast bands, the town test on random places near the sea and far from it;
  - for the step from land to sea, a made-up coast: at 1,000 random places in Gabon more than 100 km from the sea, a straight line
    through the place at a random angle; the cells within 50 km on one side against those on the other side. The same test at
    1,000 random points of the real coast (sea cells within 50 km of the point against land cells within 50 km) shows the real step.
All of it is run again on WGLC (WWLLN network), on the same cells and years."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 6.5, -5.5, 16.25, 4.0   # wider than fetch.py's box: the land 150 km around every place in Gabon, and 200 km of sea
RNG = np.random.default_rng(1)
TOWNS = [('Libreville', 0.39, 9.45), ('Port-Gentil', -0.72, 8.78), ('Franceville', -1.63, 13.58), ('Oyem', 1.60, 11.58)]

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
GF = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
GW = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))[2019 - months[0][0]:2026 - months[0][0]]
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings, pts=PTS):
    m = np.zeros(len(pts), bool)
    for r in rings:
        m |= Path(r).contains_points(pts)
    return m.reshape(X.shape) if pts is PTS else m


ALL = [r for b in BORDERS.values() for r in b['rings'] if (lambda a: a[:, 0].max() > BOX[0] and a[:, 0].min() < BOX[2]
       and a[:, 1].max() > BOX[1] and a[:, 1].min() < BOX[3])(np.array(r))]
land = inside(ALL)
sea = ~land
ga = inside(BORDERS['GA']['rings'])
sy, sx = Y[sea], X[sea]


def dist(y, x, my, mx):
    return np.hypot((my - y) * 111.19, (mx - x) * 111.19 * np.cos(np.radians(y)))


def seadist(y, x):
    return dist(y, x, sy, sx).min()


KM = np.array([seadist(y, x) for x, y in PTS]).reshape(X.shape)
ly, lx, lga = Y[land], X[land], ga[land]
OFF = np.full(X.shape, np.inf)          # for a sea cell: distance to the nearest land cell, if that land cell is in Gabon
for i, j in zip(*np.nonzero(sea)):
    dd = dist(Y[i, j], X[i, j], ly, lx)
    if lga[dd.argmin()]:
        OFF[i, j] = dd.min()


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


lakes = {}
for f in json.load(open(sys.argv[3]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(BOX[0] < p[0][0][0] < BOX[2] and BOX[1] < p[0][0][1] < BOX[3] for p in polys):
        lakes[f['properties'].get('name') or 'unnamed'] = [np.array(p[0]) for p in polys]
print('Natural Earth lakes in the box:', {k: int(inside(v).sum()) for k, v in lakes.items()}, '(cells whose centre is on the lake)')
water = np.zeros(X.shape, bool)
for v in lakes.values():
    water |= inside(v)
land &= ~water


def ratio(a, b, g):
    return (g[:, a].sum() / KM2[a].sum()) / (g[:, b].sum() / KM2[b].sum())


def test(name, a, b, g):
    if not a.sum() or not b.sum():
        print(f'| {name} | {a.sum()} | - | {b.sum()} | - | - | - | - |', flush=True)
        return None
    A, B = g[:, a].sum(1), g[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    t = (A.sum() / ka) / (B.sum() / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.3f} | {b.sum()} | {B.sum() / kb / 7:.3f} | {t:.3f} | {lo:.3f}-{hi:.3f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return t


HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times the cells around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
whole = np.ones(X.shape, bool)          # a cell is wholly on land when its four corners are inside some country's border
for dx in (-.125, .125):
    for dy in (-.125, .125):
        whole &= inside(ALL, np.c_[X.ravel() + dx, Y.ravel() + dy]).reshape(X.shape)
gl = ga & land
far, mid = gl & (KM > 300), gl & (KM > 200) & (KM <= 300)
coast = gl & (KM <= 50)
ROWS = [('Coast, land within 50 km of the sea, against all land further in', coast, gl & (KM > 50)),
        ('North of 1 S: coast, against all land further in north of 1 S', coast & (Y > -1), gl & (KM > 50) & (Y > -1)),
        ('South of 1 S: coast, against all land further in south of 1 S', coast & (Y <= -1), gl & (KM > 50) & (Y <= -1)),
        ('Coast, cells wholly on land, against all land further in', coast & whole, gl & (KM > 50))]
for a, b in ((0, 50), (50, 100), (100, 200), (200, 300)):
    ROWS.append((f'Band {a}-{b} km from the sea, against land more than 300 km in', gl & (KM > a) & (KM <= b), far))
for a, b in ((0, 50), (50, 100), (100, 200)):
    ROWS.append((f'Band {a}-{b} km from the sea, against the band 200-300 km', gl & (KM > a) & (KM <= b), mid))
for a, b in ((0, 50), (50, 100), (100, 200)):
    ROWS.append((f'Sea {a}-{b} km off the Gabonese coast, against the coast (land within 50 km of the sea)', sea & (OFF > a) & (OFF <= b), coast))
TROWS = [(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land) for name, y, x in TOWNS]
LROWS = []
for k, v in lakes.items():
    L = inside(v)
    if L.any():
        LROWS.append((k, L, np.array([near(y, x, 100) for y, x in zip(Y[L], X[L])]).any(0) & land))

got = {}
for label, g in (('FLASHMAP', GF), ('WGLC', GW)):
    print(f'\nTHE COAST AND THE SEA ({label})\n' + HEAD)
    for name, a, b in ROWS:
        got[label, name] = test(name, a, b, g)
    print(f'\nTOWNS AND THE LAKE ({label})\n' + HEAD)
    for name, a, b in TROWS + LROWS:
        got[label, name] = test(name, a, b, g)
for name, y, x in TOWNS:
    print(f'{name} is {seadist(y, x):.0f} km from the nearest sea cell centre')
print('WGLC as a share of FLASHMAP, seven years:', {k: round(float(GW[:, m].sum() / GF[:, m].sum()), 3) for k, m in (
    ('sea 100-200 km off', sea & (OFF > 100) & (OFF <= 200)), ('sea 50-100 km off', sea & (OFF > 50) & (OFF <= 100)),
    ('sea 0-50 km off', sea & (OFF <= 50)), ('coast, land 0-50 km', coast), ('land 200-300 km in', mid), ('land more than 300 km in', far))})

# Controls. Points are drawn evenly by area (kept with a chance in proportion to the cosine of the latitude; at the equator that
# makes almost no difference).
RINGS = [Path(p) for p in BORDERS['GA']['rings']]
gw0, gs0, ge0, gn0 = 8.7, -3.92, 14.48, 2.3


def points(keep, k=1000):
    out = []
    while len(out) < k:
        x, y = RNG.uniform(gw0, ge0), RNG.uniform(gs0, gn0)
        if RNG.uniform() > np.cos(np.radians(y)) or not any(p.contains_point((x, y)) for p in RINGS) or not keep(y, x):
            continue
        out.append((y, x))
    return out


def town_control(keep):
    r = {'FLASHMAP': [], 'WGLC': []}
    while len(r['WGLC']) < 1000:
        for y, x in points(keep, 1000 - len(r['WGLC'])):
            a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
            if a.sum() and b.sum():
                r['FLASHMAP'].append(ratio(a, b, GF))
                r['WGLC'].append(ratio(a, b, GW))
    return {k: np.array(v) for k, v in r.items()}


def show(label, r, names):
    for net in ('FLASHMAP', 'WGLC'):
        print(f'\ncontrol ({net}), {label}: percentiles 2.5, 5, 25, 50, 75, 95, 97.5 of "times the land around":', np.round(np.percentile(r[net], [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
        for name in names:
            t = got[net, name]
            if t is None:
                continue
            k = int((r[net] >= round(t, 2) - 1e-9).sum()) if t >= 1 else int((r[net] <= round(t, 2) + 1e-9).sum())
            print(f'    {name} {t:.2f}: random places {"at or above" if t >= 1 else "at or below"} it: {k} of 1000')


show('1,000 random places in Gabon', town_control(lambda y, x: True), [t[0] for t in TOWNS])
for name, cy, cx in TOWNS:
    dc = seadist(cy, cx)
    show(f'1,000 random places in Gabon {max(0, dc - 50):.0f}-{dc + 50:.0f} km from the sea (for {name})',
         town_control(lambda y, x: abs(seadist(y, x) - dc) <= 50), [name])
show('1,000 random places in the south-east, south of 0.5 S and east of 12.5 E (for Franceville)',
     town_control(lambda y, x: y < -.5 and x > 12.5), ['Franceville'])
for label, keep in (('within 50 km of the sea', lambda y, x: seadist(y, x) <= 50),
                    ('more than 300 km from the sea', lambda y, x: seadist(y, x) > 300)):
    r = town_control(keep)
    for net in ('FLASHMAP', 'WGLC'):
        print(f'\ncontrol ({net}), 1,000 random places in Gabon {label}: percentiles 2.5, 5, 25, 50, 75, 95, 97.5:', np.round(np.percentile(r[net], [2.5, 5, 25, 50, 75, 95, 97.5]), 2))

# The lake's own shape moved to 1,000 random places on land in Gabon.
for name, L, _ in LROWS:
    ci, cj = np.nonzero(L)
    r = {'FLASHMAP': [], 'WGLC': []}
    while len(r['WGLC']) < 1000:
        (y, x), = points(lambda y, x: True, 1)
        di, dj = int(round((y - Y[L].mean()) / .25)), int(round((x - X[L].mean()) / .25))
        i, j = ci + di, cj + dj
        if i.min() < 0 or j.min() < 0 or i.max() >= X.shape[0] or j.max() >= X.shape[1]:
            continue
        a = np.zeros(X.shape, bool)
        a[i, j] = True
        if not (a & land).all() or not (a & ga).any():
            continue
        b = np.array([near(Y[p, q], X[p, q], 100) for p, q in zip(i, j)]).any(0) & land & ~a
        for net, g in (('FLASHMAP', GF), ('WGLC', GW)):
            r[net].append(ratio(a, b, g))
    show(f'{name}, its shape moved to 1,000 random places on land in Gabon', {k: np.array(v) for k, v in r.items()}, [name])

# The step from land to sea. Real coast: at 1,000 random sea cells within 50 km of the Gabonese coast (OFF <= 50), the sea cells
# within 50 km of that point against the land cells within 50 km. Made-up coast: at 1,000 random places more than 100 km from the
# sea, a straight line at a random angle; the cells within 50 km on one side against the other side. A real coast is "sea over
# land"; a made-up one has no side that should be darker, so it is shown as far from 1 on either side.
cand = list(zip(*np.nonzero(sea & (OFF <= 50))))
real = {'FLASHMAP': [], 'WGLC': []}
while len(real['WGLC']) < 1000:
    i, j = cand[RNG.integers(len(cand))]
    y, x = Y[i, j] + RNG.uniform(-.125, .125), X[i, j] + RNG.uniform(-.125, .125)
    c = near(y, x, 50)
    a, b = c & sea, c & land
    if a.sum() and b.sum():
        for net, g in (('FLASHMAP', GF), ('WGLC', GW)):
            real[net].append(ratio(a, b, g))
fake = {'FLASHMAP': [], 'WGLC': []}
for y, x in points(lambda y, x: seadist(y, x) > 100):
    t = RNG.uniform(0, 2 * np.pi)
    side = (X - x) * np.cos(np.radians(y)) * np.cos(t) + (Y - y) * np.sin(t) > 0
    c = near(y, x, 50) & land
    a, b = c & side, c & ~side
    for net, g in (('FLASHMAP', GF), ('WGLC', GW)):
        fake[net].append(ratio(a, b, g) if a.sum() and b.sum() else 1.0)
for net in ('FLASHMAP', 'WGLC'):
    rr, ff = np.array(real[net]), np.array(fake[net])
    lf = np.abs(np.log(ff))
    print(f'\nLAND TO SEA ({net}): real coast, sea within 50 km over land within 50 km, at 1,000 points: percentiles 2.5, 5, 25, 50, 75, 95, 97.5:', np.round(np.percentile(rr, [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
    print(f'    made-up coast inland, one side over the other: percentiles 2.5, 5, 25, 50, 75, 95, 97.5:', np.round(np.percentile(ff, [2.5, 5, 25, 50, 75, 95, 97.5]), 2),
          '| as far from 1 (either side) as the real median:', int((lf >= abs(np.log(np.median(rr)))).sum()), 'of 1000',
          '| as far from 1 as the 95th percentile of the made-up coasts, among the real points:', int((np.abs(np.log(rr)) >= np.percentile(lf, 95)).sum()), 'of 1000',
          '| real points with sea brighter than land:', int((rr > 1).sum()), 'of 1000')
