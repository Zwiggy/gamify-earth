"""Sudan: how does lightning change from the wet south to the desert north, and do the Marrah mountains, the Red Sea coast and
hills, two reservoirs and the biggest cities get a different amount from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); everything is run in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Part 1, the gradient: strokes per km2 in bands of one degree of latitude, in Sudan and, as a control, in the land of the
neighbours that share a land border with Sudan (Libya, Egypt, Eritrea, Ethiopia, South Sudan, the Central African Republic,
Chad) at the same latitudes inside the box read. If they show the same fall to the north, it belongs to the region and its
climate, not to Sudan's border or to how the network sees Sudan. A second control: in each band, Sudan's west half against its
east half, which shows how much places differ at the same latitude.
Part 2, the Red Sea coast: in each row of cells from 18 to 22 N, the coast strip is Sudan's land cells within 50 km west of the
easternmost land cell of the row, and the inland is Sudan's land cells 50 to 200 km west of it. Also with only coast cells
whose four corners are on land. Control: the same strip and inland band moved west by 1 to 11 degrees in steps of a quarter
degree, row by row (41 places, which overlap a lot, so this control is weak).
Part 3, places: cities are the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km
away. The Marrah mountains and the Red Sea hills are the cells whose centre is inside an outline DRAWN BY HAND, roughly, from
the map and general knowledge of where the mountains are (no elevation data was used), against the land cells within 100 km.
Reservoirs are the cells whose centre is on Natural Earth's outline, against the land cells within 100 km.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only.
The controls decide the reading. Lightning falls steeply to the north here, so a place is compared only with random places at
the same latitude: for each place, the same test on 1,000 points drawn evenly over Sudan within 1.5 degrees of latitude of the
place's centre (for a city, the city test; for a mountain area, a round patch of land as large as it, against the land within
100 km; for a reservoir, its own shape moved there, against the land within 100 km). A random place whose cells or land around
touch the place tested is drawn again. For each row the control says how many random places are as far from 1 on the same side.
Land means cells whose centre is inside Sudan or another country (Saudi Arabia too) and not on a lake: the land around a border
place lies partly in the next country. Sea cells are never land."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 19.75, 6.75, 40.25, 23.75   # wider than fetch.py's box: the land 150 km around every place in Sudan
RNG = np.random.default_rng(1)
CITIES = [('Khartoum (with Omdurman)', 15.59, 32.53), ('Nyala', 12.05, 24.88), ('El Obeid', 13.18, 30.22), ('Port Sudan', 19.62, 37.22), ('Kassala', 15.45, 36.40)]
# Hand-drawn outlines (lon, lat), rough. Marrah: the volcanic massif of Jebel Marra in Darfur, around Deriba crater (12.95 N 24.27 E).
# Red Sea hills: the range inland of the coast, from the Eritrean border to the 22 N line, around Erkowit and Jebel Oda.
HAND = {'Marrah mountains (outlined by hand)': [(24.0, 12.5), (24.6, 12.5), (24.8, 13.1), (24.6, 13.9), (24.2, 14.0), (23.9, 13.3)],
        'Red Sea hills (outlined by hand)': [(36.0, 22.0), (36.6, 22.0), (36.9, 20.6), (37.0, 19.3), (37.3, 18.4), (36.9, 17.7), (36.3, 18.0), (36.1, 19.2), (35.8, 20.6)]}
WATERS = ['Roseires Reservoir', 'Lake Nasser', 'Khashm el Girba Dam']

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


sd = inside(BORDERS['SD']['rings'])
land = np.zeros(X.shape, bool)
for c, b in BORDERS.items():
    land |= inside(b['rings'])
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
sd &= land
nb = np.zeros(X.shape, bool)
for c in ('LY', 'EG', 'ER', 'ET', 'SS', 'CF', 'TD'):
    nb |= inside(BORDERS[c]['rings'])
nb &= land                                                                # the land of the neighbours across a land border


def dens(G, m):
    return G[:, m].sum() / KM2[m].sum() / 7


print('PART 1. Strokes per km2 a year by band of latitude, 2019-2025 (band = cell centres from its first to its last degree)')
print('| Band | Sudan cells | FLASHMAP Sudan | WGLC Sudan | WGLC share | Neighbours\' land cells | FLASHMAP neighbours | WGLC neighbours | Sudan west half / east half, FLASHMAP | the same, WGLC | Years above the band to the north |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
rows = []
for b in range(8, 23):
    band = (Y >= b) & (Y < b + 1)
    c, o = band & sd, band & nb
    if not c.any():
        continue
    mid = np.median(X[c])
    we, ea = c & (X < mid), c & (X >= mid)
    up = (Y >= b + 1) & (Y < b + 2) & sd
    yrs = '-' if not up.any() else f'{int(((FL[:, c].sum(1) / KM2[c].sum()) > (FL[:, up].sum(1) / KM2[up].sum())).sum())} of 7'
    no = f'{int(o.sum())} | {dens(FL, o):.3f} | {dens(WG, o):.4f}' if o.sum() >= 5 else f'{int(o.sum())} | - | -'
    print(f'| {b}-{b + 1} N | {int(c.sum())} | {dens(FL, c):.3f} | {dens(WG, c):.4f} | {dens(WG, c) / dens(FL, c):.3f} | {no} | {dens(FL, we) / dens(FL, ea):.2f} | {dens(WG, we) / dens(WG, ea):.2f} | {yrs} |')
    rows.append((b + .5, dens(FL, c), dens(WG, c), dens(FL, o) if o.sum() >= 5 else np.nan, dens(WG, o) if o.sum() >= 5 else np.nan))
r = np.array(rows)
for lab, a, b in (('9-20 N', 9, 20), ('9-14 N', 9, 14), ('14-20 N', 14, 20)):
    k = (r[:, 0] > a) & (r[:, 0] < b)
    out = []
    for col in (1, 2, 3, 4):
        kk = k & np.isfinite(r[:, col])
        s = np.polyfit(r[kk, 0], np.log(r[kk, col]), 1)[0]
        out.append(f'{np.exp(s):.2f} ({int(kk.sum())} bands)')
    print(f'fall per degree north, {lab} (strokes per km2 in one band over the band south of it, from a straight line through the logarithms): '
          f'FLASHMAP Sudan {out[0]}, WGLC Sudan {out[1]}, FLASHMAP neighbours {out[2]}, WGLC neighbours {out[3]}')
s9, n9 = (Y < 11) & sd, (Y >= 20) & sd
print('Sudan south of 11 N against Sudan north of 20 N, by year, FLASHMAP:', np.round(FL[:, s9].sum(1) / KM2[s9].sum() / (FL[:, n9].sum(1) / KM2[n9].sum()), 0),
      '| WGLC:', np.round(WG[:, s9].sum(1) / KM2[s9].sum() / (WG[:, n9].sum(1) / KM2[n9].sum()), 0))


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
    f = '.3f' if A.sum() / ka / 7 < .1 else '.2f'
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:{f}} | {b.sum()} | {B.sum() / kb / 7:{f}} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return a, b


HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'

# Part 2: the Red Sea coast, row by row from 18 to 22 N.
rows18 = [i for i in range(len(S)) if 18 <= Y[i, 0] < 22 and sd[i].any()]
corners = np.ones(X.shape, bool)
for dx in (-.125, .125):
    for dy in (-.125, .125):
        corners &= inside(BORDERS['SD']['rings'], np.c_[X.ravel() + dx, Y.ravel() + dy])


def strip(shift):
    """Coast strip and inland band, with the coast moved west by shift degrees. In each row: the easternmost land cell of Sudan
    is the coast; strip = Sudan cells 0-50 km west of the (moved) coast, inland = Sudan cells 50-200 km west of it."""
    a, b = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
    for i in rows18:
        c = X[i][sd[i]].max() - shift
        km = (c - X[i]) * 111.19 * np.cos(np.radians(Y[i, 0]))
        a[i] = sd[i] & (km >= 0) & (km <= 50)
        b[i] = sd[i] & (km > 50) & (km <= 200)
    return a, b


print('\nPART 2. The Red Sea coast, 18-22 N. FLASHMAP, then WGLC\n' + HEAD)
ca, cb = strip(0)
for G in (FL, WG):
    test('Coast strip (Sudan land within 50 km of the sea)', ca, cb, G)
    test('Coast strip, cells wholly on land', ca & corners, cb, G)
print(f'coast strip: {int(ca.sum())} cells, of which {int((ca & corners).sum())} wholly on land; inland: {int(cb.sum())} cells')
shifts = np.arange(1, 11.01, .25)
c = np.array([[ratio(G, *strip(s)) for G in (FL, WG)] for s in shifts]).T
for k, nm in enumerate(('FLASHMAP', 'WGLC')):
    v = ratio((FL, WG)[k], ca, cb)
    print(f'control, the strip moved west by 1 to 11 degrees ({len(shifts)} places), {nm}: percentiles 5, 50, 95:', np.round(np.percentile(c[k], [5, 50, 95]), 2),
          f'| min {c[k].min():.2f} max {c[k].max():.2f} | the coast, {v:.2f}: moved strips as far on the same side: {int((c[k] >= v).sum()) if v >= 1 else int((c[k] <= v).sum())} of {len(shifts)}')

print('\nPART 3. FLASHMAP, ground strokes 2019-2025\n' + HEAD)
PL = {}
for name, y, x in CITIES:
    PL[name] = ('city', y, test(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land))
for name, poly in HAND.items():
    a = inside([poly]) & land
    PL[name] = ('area', float(Y[a].mean()), test(name, a, within(a, 100) & land & ~a))
for name in WATERS:
    L = shape.get(name, np.zeros(X.shape, bool))
    if not L.any():
        print(f'| {name} | 0 | - | - | - | - | - | - |  (no cell has its centre on it)')
        continue
    PL[name] = ('water', float(Y[L].mean()), test(name, L, within(L, 100) & land))
print('\nWGLC (WWLLN network), strokes 2019-2025, same cells\n' + HEAD)
for name, (_, _, (a, b)) in PL.items():
    test(name, a, b, G=WG)
print('\nthe land cells around, by latitude: their mean latitude against the place\'s (a ring in a steep gradient is not centred on the place\'s density)')
for name, (_, y, (a, b)) in PL.items():
    print(f'{name}: place cells at {Y[a].mean():.2f} N, land around at {Y[b].mean():.2f} N (from {Y[b].min():.2f} to {Y[b].max():.2f})'
          f' | strokes per cell in seven years, fewest in the place: {int(FL[:, a].sum(0).min())}, middle: {int(np.median(FL[:, a].sum(0)))}')

rings = [Path(p) for p in BORDERS['SD']['rings']]


def points(k, y0):
    out = []
    while len(out) < k:
        x, y = RNG.uniform(W[0], W[-1] + .25), RNG.uniform(max(S[0], y0 - 1.5), min(S[-1] + .25, y0 + 1.5))
        if any(p.contains_point((x, y)) for p in rings):
            out.append((y, x))
    return out


def control(make, y0, avoid):
    """1,000 random places in Sudan within 1.5 degrees of latitude of y0, each turned into (place cells, land around) by
    make(y, x). A place is skipped and drawn again if it has no land cell, or if its cells or its land around touch the
    cells of the place tested (avoid), so that the control does not hold the thing it is a control for.
    Returns "times the land around" in FLASHMAP and WGLC."""
    out = []
    while len(out) < 1000:
        a, b = make(*points(1, y0)[0])
        if a.any() and b.any() and not (a & avoid).any() and not (b & avoid).any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(out).T


def disc(km):
    def make(y, x):
        a = near(y, x, km) & land
        return a, within(a, 100) & land & ~a
    return make


def moved(L):
    """The reservoir's own cells moved so that their middle lands on the random point; only if every moved cell is land."""
    ii, jj = np.nonzero(L)
    def make(y, x):
        di, dj = int(round((y - Y[L].mean()) * 4)), int(round((x - X[L].mean()) * 4))
        i2, j2 = ii + di, jj + dj
        a = np.zeros(X.shape, bool)
        if i2.min() < 0 or j2.min() < 0 or i2.max() >= X.shape[0] or j2.max() >= X.shape[1]:
            return a, a
        a[i2, j2] = True
        if not land[a].all():
            return a & False, a & False
        return a, within(a, 100) & land & ~a
    return make


print()
res = []
for name, (kind, y0, (a, b)) in PL.items():
    if kind == 'city':
        c = control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land), y0, a)
        what = 'city test on 1,000 random places'
    elif kind == 'area':
        km = np.sqrt(KM2[a].sum() / np.pi)
        c = control(disc(km), y0, a)
        what = f'1,000 random round patches of land, radius {km:.0f} km,'
    else:
        c = control(moved(a), y0, a)
        what = 'its own shape moved to 1,000 random places on land'
    print(f'control for {name}: {what} in Sudan at {y0 - 1.5:.1f}-{y0 + 1.5:.1f} N: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
          np.round(np.percentile(c[0], [2.5, 5, 50, 95, 97.5]), 2), '| WGLC', np.round(np.percentile(c[1], [2.5, 5, 50, 95, 97.5]), 2), flush=True)
    out = []
    for k, G in enumerate((FL, WG)):
        v = ratio(G, a, b)
        out.append(f'{v:.2f}, random places as far on the same side: {int((c[k] >= v).sum()) if v >= 1 else int((c[k] <= v).sum())} of 1000')
    res.append(f'{name}: FLASHMAP {out[0]} | WGLC {out[1]}')
print('\n'.join(res))
