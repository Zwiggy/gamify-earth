"""Suriname: does the coast, the Brokopondo reservoir or Paramaribo get a different amount of lightning from the land around it?
Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
                 Suriname has one in it: the Brokopondo reservoir ("Professor Doctor Ingenieur W. J. Van Blommestein Meer").
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); every test is run in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
"Times the land around" is strokes per km2 in the first set of cells over strokes per km2 in the second. The range (95 %)
comes from resampling the seven years 2,000 times; it covers the difference between years only.
1. The coast, in bands. A cell is sea if its centre is in no country (Suriname, Guyana, Venezuela, Brazil, France for French
   Guiana). Suriname's cells are put in bands by the distance from their centre to the nearest sea cell's centre. Each band is
   compared with the far inland (Suriname's cells 300 km or more from the sea), and the coast band (under 50 km) with the land
   just behind it (50 to 150 km). A coast cell can be partly sea, so that is done again with only the coast cells whose four
   corners are on land. There is no random control for a strip along the whole coast; the coast is also split at 55.5 W, near
   Paramaribo, each side against the land behind it on the same side; the second network and the single years are the check.
2. The Brokopondo reservoir: the cells whose centre is on it, against the land cells within 100 km (land in Suriname or a
   neighbour, never sea or a lake). Controls: the reservoir's own set of cells moved, without turning it, to 1,000 places, so
   that its middle falls on a point drawn evenly over Suriname; a moved copy is kept only if every cell of it is land and the
   grid holds it. Then the same with the points kept to the band 100 to 200 km from the sea, where the reservoir lies, as
   lightning changes so much with the distance from the sea.
3. Paramaribo: the cells whose centre is within 25 km of the centre, against the land cells 50 to 150 km away. Control: the
   same on 1,000 random points in Suriname. Paramaribo is on the coast, which test 1 shows to differ from the land behind it,
   so it is also compared with the coast band only: its cells against coast-band cells 50 to 200 km along the coast. Control
   for that: the same on 1,000 random points in the coast band."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = -61.0, 0.0, -50.0, 9.0   # wider than fetch.py's box: the land 150 km around every place in Suriname, and the sea off it
RNG = np.random.default_rng(1)
TOWNS = [('Paramaribo', 5.85, -55.20)]
LAKE = 'Professor Doctor Ingenieur W. J. Van Blommestein Meer'
NB = ('SR', 'GY', 'VE', 'BR', 'FR')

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
    return m.reshape(X.shape)


sr = inside(BORDERS['SR']['rings'])
land = inside([r for c in NB for r in BORDERS[c]['rings']])
sea = ~land
lake = np.zeros(X.shape, bool)
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        m = inside([p[0] for p in polys])
        land &= ~m
        if f['properties'].get('name') == LAKE:
            lake |= m
sy, sx = Y[sea], X[sea]
DIST = np.array([np.hypot((sy - y) * 111.19, (sx - x) * 111.19 * np.cos(np.radians(y))).min() for y, x in PTS[:, ::-1]]).reshape(X.shape)


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


def ratio(G, a, b):
    return (G[:, a].sum() / KM2[a].sum()) / (G[:, b].sum() / KM2[b].sum())


def test(name, a, b, G):
    A, B = G[:, a].sum(1), G[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    t = (A.sum() / ka) / (B.sum() / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {t:.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return t


HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
far = sr & (DIST >= 300)
whole = np.ones(X.shape, bool)                       # cells whose four corners are all on land
for dx in (-.125, .125):
    for dy in (-.125, .125):
        whole &= inside([r for c in NB for r in BORDERS[c]['rings']], np.c_[X.ravel() + dx, Y.ravel() + dy])
coast = sr & (DIST < 50)
behind = sr & (DIST >= 50) & (DIST < 150)
ROWS = [(f'Band {a} to {b} km from the sea, against 300 km or more', sr & (DIST >= a) & (DIST < b), far)
        for a, b in ((0, 50), (50, 100), (100, 150), (150, 200), (200, 300))]
ROWS += [('Coast band (under 50 km) against 50 to 150 km', coast, behind),
         ('Coast band, cells wholly on land, against 50 to 150 km', coast & whole, behind),
         ('Coast band west of 55.5 W against 50 to 150 km west of 55.5 W', coast & (X < -55.5), behind & (X < -55.5)),
         ('Coast band east of 55.5 W against 50 to 150 km east of 55.5 W', coast & (X >= -55.5), behind & (X >= -55.5))]
LAKE_AROUND = within(lake, 100) & land
ROWS += [('Brokopondo reservoir, against the land within 100 km', lake, LAKE_AROUND)]
ROWS += [('Land within 50 km of the reservoir, against land 50 to 100 km from it', within(lake, 50) & land, LAKE_AROUND & ~within(lake, 50)),
         ('Brokopondo reservoir, against the land within 100 km west of 55 W', lake, LAKE_AROUND & (X < -55)),
         ('Brokopondo reservoir, against the land within 100 km east of 55 W', lake, LAKE_AROUND & (X >= -55))]
TA = {}
for name, y, x in TOWNS:
    a = near(y, x, 25) & land
    ROWS.append((name, a, near(y, x, 150) & ~near(y, x, 50) & land))
    TA[name] = a
for name, y, x in TOWNS:
    ROWS.append((f'{name}, against the coast band 50 to 200 km away', TA[name], coast & near(y, x, 200) & ~near(y, x, 50)))
GOT = {}
for label, G in (('FLASHMAP, ground strokes 2019-2025', FL), ('WGLC (WWLLN network), strokes 2019-2025, same cells', WG)):
    print(f'\n{label}\n{HEAD}')
    for name, a, b in ROWS:
        GOT.setdefault(name, []).append(test(name, a, b, G))
li, lj = np.nonzero(lake)
print(f'\nBrokopondo: {lake.sum()} cells, {KM2[lake].sum():.0f} km2, middle {Y[lake].mean():.2f} N {-X[lake].mean():.2f} W, {DIST[lake].mean():.0f} km from the sea on average')

# Controls. The ranges above only cover the difference between years, not how much any place differs from what is around it.
srr = [Path(p) for p in BORDERS['SR']['rings']]


def points(k, keep=None):
    out = []
    while len(out) < k:
        x, y = RNG.uniform(-58.25, -53.75), RNG.uniform(1.75, 6.25)
        if any(p.contains_point((x, y)) for p in srr) and (keep is None or keep(y, x)):
            out.append((y, x))
    return out


def control(make, keep=None):
    """1,000 random points in Suriname (only those keep() accepts), each turned into (cells, cells around) by make(y, x); points
    that give no usable cells are drawn again. Returns the "times the land around" of each, in FLASHMAP and in WGLC."""
    out = []
    while len(out) < 1000:
        a, b = make(*points(1, keep)[0])
        if a is not None and a.any() and b.any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(out).T


def cell(y, x):
    return int((y - S[0]) // .25), int((x - W[0]) // .25)


def in_mask(m):
    return lambda y, x: bool(m[cell(y, x)])


def moved(y, x):
    """The reservoir's cells moved so that their middle falls in the cell of (y, x); None unless every moved cell is land."""
    i, j = cell(y, x)
    di, dj = i - int(round(li.mean())), j - int(round(lj.mean()))
    mi, mj = li + di, lj + dj
    if mi.min() < 0 or mj.min() < 0 or mi.max() >= X.shape[0] or mj.max() >= X.shape[1]:
        return None, None
    a = np.zeros(X.shape, bool)
    a[mi, mj] = True
    if not land[a].all():
        return None, None
    return a, within(a, 100) & land & ~a


band = sr & (DIST >= 100) & (DIST < 200)
CTRL = {'town': control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land)),
        'lake': control(moved), 'lake band': control(moved, keep=in_mask(band)),
        'coast town': control(lambda y, x: (near(y, x, 25) & land, coast & near(y, x, 200) & ~near(y, x, 50)), keep=in_mask(coast))}
P = [2.5, 5, 50, 95, 97.5]
for m, what in ((sr, 'Suriname'), (band, 'the band 100 to 200 km from the sea')):
    ok = sum(moved(y, x)[0] is not None for y, x in zip(Y[m], X[m]))
    print(f'the moved reservoir can sit in {ok} different places in {what} ({int(m.sum())} cells there); the 1,000 draws repeat them')
for k, what in (('town', '1,000 random points in Suriname, town test'),
                ('lake', "the reservoir's own cells moved to 1,000 places in Suriname, all on land"),
                ('lake band', "the reservoir's own cells moved to 1,000 places in the band 100 to 200 km from the sea, all on land"),
                ('coast town', '1,000 random points in the coast band, test against the coast band')):
    print(f'control, {what}: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP', np.round(np.percentile(CTRL[k][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[k][1], P), 2))
for name, ctrls in [('Brokopondo reservoir, against the land within 100 km', ('lake', 'lake band'))] + [(t[0], ('town',)) for t in TOWNS] + \
                   [(f'{t[0]}, against the coast band 50 to 200 km away', ('coast town',)) for t in TOWNS]:
    for ctrl in ctrls:
        out = []
        for k, v in enumerate(GOT[name]):
            c = CTRL[ctrl][k]
            out.append(f'{v:.2f}, random as far on the same side: {int((c >= v).sum()) if v >= 1 else int((c <= v).sum())} of 1000')
        print(f'{name} (control: {ctrl}): FLASHMAP {out[0]} | WGLC {out[1]}')
# The reservoir year by year in both networks, as a check that a figure is not one season.
print('Brokopondo against the land within 100 km, by year 2019-2025: FLASHMAP',
      np.round((FL[:, lake].sum(1) / KM2[lake].sum()) / (FL[:, LAKE_AROUND].sum(1) / KM2[LAKE_AROUND].sum()), 2),
      '| WGLC', np.round((WG[:, lake].sum(1) / KM2[lake].sum()) / (WG[:, LAKE_AROUND].sum(1) / KM2[LAKE_AROUND].sum()), 2))
