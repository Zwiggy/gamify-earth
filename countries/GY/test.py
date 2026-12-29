"""Guyana: does the coast, the Rupununi savannah or Georgetown get a different amount of lightning from the land around it?
Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
                 Guyana has none in it; two lakes in Venezuela and Suriname are taken out of the land.
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); every test is run in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
"Times the land around" is strokes per km2 in the first set of cells over strokes per km2 in the second. The range (95 %)
comes from resampling the seven years 2,000 times; it covers the difference between years only.
1. The coast, in bands. A cell is sea if its centre is in no country (Guyana, Venezuela, Brazil, Suriname). Guyana's cells are
   put in bands by the distance from their centre to the nearest sea cell's centre. Each band is compared with the far inland
   (Guyana's cells 300 km or more from the sea), and the coast band (under 50 km) with the land just behind it (50 to 150 km).
   A coast cell can be partly sea, so that is done again with only the coast cells whose four corners are on land. There is no
   random control for a strip along the whole coast; the coast is also split at 58.5 W, near the Essequibo's mouth, each side
   against the land behind it on the same side; the second network and the single years are the check.
2. The Rupununi savannahs, in the south-west. Natural Earth has no map of savannah, so the savannah is two rough boxes typed in
   by hand, cut by Guyana's border: the north Rupununi, 3.35 to 4.25 N, and the south Rupununi, 1.9 to 2.85 N, both west of
   59.0 W. The forested Kanuku Mountains between them are left out. Compared with Guyana's other cells within 100 km (the
   land across the border in Brazil is savannah too, so it is not used as "around"). Control: 1,000 round patches of Guyana's
   land as large as the savannah, centred on points drawn evenly over Guyana, each against Guyana's land within 100 km.
3. Towns: the cells whose centre is within 25 km of the centre, against the land cells 50 to 150 km away (land in Guyana or a
   neighbour, never sea). Control: the same on 1,000 random points in Guyana. Georgetown and New Amsterdam are on the coast,
   which test 1 shows to differ from the land behind it, so they are also compared with the coast band only: their cells
   against coast-band cells 50 to 200 km along the coast. Control for that: the same on 1,000 random points in the coast band.
   Linden lies in the brightest band, 50 to 150 km from the sea, so it is also compared with that band 50 to 200 km away, with
   1,000 random points in that band as the control."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = -63.5, -0.5, -54.5, 10.0   # wider than fetch.py's box: the land 150 km around every place in Guyana, and the sea off it
RNG = np.random.default_rng(1)
TOWNS = [('Georgetown', 6.80, -58.16), ('New Amsterdam', 6.25, -57.52), ('Linden', 6.00, -58.31)]
SAVANNAH = [(3.35, 4.25, -61.0, -59.0), (1.9, 2.85, -61.0, -59.0)]   # south, north, west, east; cut by the border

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
    return m.reshape(-1) if pts is not PTS else m.reshape(X.shape)


gy = inside(BORDERS['GY']['rings'])
land = np.zeros(X.shape, bool)
for c in ('GY', 'VE', 'BR', 'SR'):
    land |= inside(BORDERS[c]['rings'])
sea = ~land
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        land &= ~inside([p[0] for p in polys])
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
    if not a.any() or not b.any():
        print(f'| {name} | {a.sum()} | - | - | - | - | - | - |')
        return None
    A, B = G[:, a].sum(1), G[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    t = (A.sum() / ka) / (B.sum() / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {t:.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return t


HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
far = gy & (DIST >= 300)
whole = np.ones(X.shape, bool)                       # cells whose four corners are all on land
for dx in (-.125, .125):
    for dy in (-.125, .125):
        whole &= inside([r for c in ('GY', 'VE', 'BR', 'SR') for r in BORDERS[c]['rings']], np.c_[X.ravel() + dx, Y.ravel() + dy]).reshape(X.shape)
coast = gy & (DIST < 50)
behind = gy & (DIST >= 50) & (DIST < 150)
ROWS = [(f'Band {a} to {b} km from the sea, against 300 km or more', gy & (DIST >= a) & (DIST < b), far)
        for a, b in ((0, 50), (50, 100), (100, 150), (150, 200), (200, 300))]
ROWS += [('Coast band (under 50 km) against 50 to 150 km', coast, behind),
         ('Coast band, cells wholly on land, against 50 to 150 km', coast & whole, behind),
         ('Coast band west of 58.5 W against 50 to 150 km west of 58.5 W', coast & (X < -58.5), behind & (X < -58.5)),
         ('Coast band east of 58.5 W against 50 to 150 km east of 58.5 W', coast & (X >= -58.5), behind & (X >= -58.5))]
sav = np.zeros(X.shape, bool)
for s, nn, w_, e in SAVANNAH:
    sav |= (Y > s) & (Y < nn) & (X > w_) & (X < e)
sav &= gy
ROWS += [('Rupununi savannah boxes, against Guyana within 100 km', sav, within(sav, 100) & gy & ~sav)]
TA = {}
for name, y, x in TOWNS:
    a = near(y, x, 25) & land
    ROWS.append((name, a, near(y, x, 150) & ~near(y, x, 50) & land))
    TA[name] = a
for name, y, x in TOWNS[:2]:
    ROWS.append((f'{name}, against the coast band 50 to 200 km away', TA[name], coast & near(y, x, 200) & ~near(y, x, 50)))
band = gy & (DIST >= 50) & (DIST < 150)
ROWS.append(('Linden, against the band 50 to 150 km from the sea, 50 to 200 km away', TA['Linden'], band & near(6.00, -58.31, 200) & ~near(6.00, -58.31, 50)))
GOT = {}
for label, G in (('FLASHMAP, ground strokes 2019-2025', FL), ('WGLC (WWLLN network), strokes 2019-2025, same cells', WG)):
    print(f'\n{label}\n{HEAD}')
    for name, a, b in ROWS:
        GOT.setdefault(name, []).append(test(name, a, b, G))

# Controls. The ranges above only cover the difference between years, not how much any place differs from what is around it.
gyr = [Path(p) for p in BORDERS['GY']['rings']]


def points(k, keep=None):
    out = []
    while len(out) < k:
        x, y = RNG.uniform(-61.5, -56.25), RNG.uniform(1.0, 8.75)
        if any(p.contains_point((x, y)) for p in gyr) and (keep is None or keep(y, x)):
            out.append((y, x))
    return out


def control(make, keep=None):
    """1,000 random points in Guyana (only those keep() accepts), each turned into (cells, cells around) by make(y, x); points
    with no cell are drawn again. Returns the "times the land around" of each, in FLASHMAP and in WGLC."""
    out = []
    while len(out) < 1000:
        a, b = make(*points(1, keep)[0])
        if a.any() and b.any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(out).T


def in_band(y, x):
    i, j = int((y - S[0]) // .25), int((x - W[0]) // .25)
    return bool(band[i, j])


def in_coast(y, x):
    i, j = int((y - S[0]) // .25), int((x - W[0]) // .25)
    return bool(coast[i, j])


km = np.sqrt(KM2[sav].sum() / np.pi)
CTRL = {'town': control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land)),
        'savannah': control(lambda y, x: (near(y, x, km) & gy, within(near(y, x, km) & gy, 100) & gy & ~near(y, x, km))),
        'coast town': control(lambda y, x: (near(y, x, 25) & land, coast & near(y, x, 200) & ~near(y, x, 50)), keep=in_coast),
        'band town': control(lambda y, x: (near(y, x, 25) & land, band & near(y, x, 200) & ~near(y, x, 50)), keep=in_band)}
P = [2.5, 5, 50, 95, 97.5]
print(f'\nsavannah boxes: {int(sav.sum())} cells, {KM2[sav].sum():.0f} km2; control patches have a radius of {km:.0f} km')
for k, what in (('town', '1,000 random points in Guyana, town test'), ('savannah', '1,000 random round patches of Guyana as large as the savannah'),
                ('coast town', '1,000 random points in the coast band, test against the coast band'),
                ('band town', '1,000 random points in the band 50 to 150 km from the sea, test against that band')):
    print(f'control, {what}: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP', np.round(np.percentile(CTRL[k][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[k][1], P), 2))
for name, ctrl in [('Rupununi savannah boxes, against Guyana within 100 km', 'savannah')] + [(t[0], 'town') for t in TOWNS] + \
                  [(f'{t[0]}, against the coast band 50 to 200 km away', 'coast town') for t in TOWNS[:2]] + \
                  [('Linden, against the band 50 to 150 km from the sea, 50 to 200 km away', 'band town')]:
    out = []
    for k, v in enumerate(GOT[name]):
        c = CTRL[ctrl][k]
        out.append(f'{v:.2f}, random as far on the same side: {int((c >= v).sum()) if v >= 1 else int((c <= v).sum())} of 1000')
    print(f'{name}: FLASHMAP {out[0]} | WGLC {out[1]}')
