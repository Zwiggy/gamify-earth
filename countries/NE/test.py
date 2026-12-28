"""Niger: how does lightning change from the Sahara to the Sahel, and do the Air mountains, Lake Chad and the biggest cities get
a different amount from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); everything is run in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Part 1, the gradient: strokes per km2 in bands of one degree of latitude, in Niger and, as a control, in the neighbours' land
at the same latitudes inside the box read. If the neighbours show the same fall to the north, it belongs to the region and
the climate, not to Niger's border or to how the network sees Niger. A second control: in each band, Niger's west half against
its east half, which shows how much places differ at the same latitude.
Part 2, places: cities are the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km
away. Lake Chad and the Air mountains are the cells whose centre is inside their outline, against the land cells within
100 km. Lake Chad's outline is Natural Earth's (the open water of the southern pool only), and it lies outside Niger: Niger's
part of the lake, the northern pool, is not water in Natural Earth. The Air outline is DRAWN BY HAND, roughly, from general
knowledge of where the massif is (from south of Mont Bagzane to north of Mont Greboun); no elevation data was used.
Because the lake lies outside Niger, Niger's corner by the lake is tested too: Niger's cells within 200 km of the lake's open
water, a SIMPLE DISTANCE RULE, not an outline. And because Niger's north is much brighter in the west than in the east, the
Air is also compared with the land around it on each side of its middle longitude.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only.
The controls decide the reading. Lightning falls steeply to the north here, so a place is compared only with random places at
the same latitude: for each place, the same test on 1,000 points drawn evenly over Niger within 1.5 degrees of latitude of the
place's centre (for a city, the city test; for a lake or mountain area, a round patch of land as large as it, against the land
within 100 km). A random place whose cells or land around touch the place tested is drawn again. For each row the control
says how many random places are as far from 1 on the same side.
Land means cells whose centre is inside Niger or a neighbour and not on a lake: the land around a border place lies partly in
the next country."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = -1.75, 9.75, 17.75, 25.25   # wider than fetch.py's box: the land 150 km around every place in Niger
RNG = np.random.default_rng(1)
CITIES = [('Niamey', 13.51, 2.11), ('Zinder', 13.81, 8.99), ('Maradi', 13.50, 7.10)]
# Hand-drawn outline (lon, lat), rough: the Air massif, from south of Mont Bagzane (north-east of Agadez) to north of Mont Greboun.
HAND = {'Air mountains (outlined by hand)': [(8.0, 17.3), (7.6, 18.3), (7.9, 19.5), (8.4, 20.3), (9.0, 20.4), (9.4, 19.6), (9.8, 18.6), (9.5, 17.6), (8.8, 17.0)]}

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


ne = inside(BORDERS['NE']['rings'])
land = np.zeros(X.shape, bool)
for c in ('NE', 'ML', 'DZ', 'LY', 'TD', 'NG', 'CM', 'BJ', 'BF'):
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
nb = land & ~ne                                                           # the neighbours' land


def dens(G, m):
    return G[:, m].sum() / KM2[m].sum() / 7


print('PART 1. Strokes per km2 a year by band of latitude, 2019-2025 (band = cell centres from its first to its last degree)')
print('| Band | Niger cells | FLASHMAP Niger | WGLC Niger | WGLC share | Neighbours\' land cells | FLASHMAP neighbours | WGLC neighbours | Niger west half / east half, FLASHMAP | the same, WGLC | Years above the band to the north |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
rows = []
for b in range(11, 24):
    band = (Y >= b) & (Y < b + 1)
    c, o = band & ne, band & nb
    if not c.any():
        continue
    mid = np.median(X[c])
    we, ea = c & (X < mid), c & (X >= mid)
    up = (Y >= b + 1) & (Y < b + 2) & ne
    yrs = '-' if not up.any() else f'{int(((FL[:, c].sum(1) / KM2[c].sum()) > (FL[:, up].sum(1) / KM2[up].sum())).sum())} of 7'
    no = f'{int(o.sum())} | {dens(FL, o):.3f} | {dens(WG, o):.4f}' if o.sum() >= 5 else f'{int(o.sum())} | - | -'
    print(f'| {b}-{b + 1} N | {int(c.sum())} | {dens(FL, c):.3f} | {dens(WG, c):.4f} | {dens(WG, c) / dens(FL, c):.3f} | {no} | {dens(FL, we) / dens(FL, ea):.2f} | {dens(WG, we) / dens(WG, ea):.2f} | {yrs} |')
    rows.append((b + .5, dens(FL, c), dens(WG, c), dens(FL, o) if o.sum() >= 5 else np.nan, dens(WG, o) if o.sum() >= 5 else np.nan))
r = np.array(rows)
for lab, a, b in (('12-20 N', 12, 20), ('12-16 N', 12, 16), ('16-20 N', 16, 20)):
    k = (r[:, 0] > a) & (r[:, 0] < b)
    out = []
    for col in (1, 2, 3, 4):
        kk = k & np.isfinite(r[:, col])
        s = np.polyfit(r[kk, 0], np.log(r[kk, col]), 1)[0]
        out.append(f'{np.exp(s):.2f} ({int(kk.sum())} bands)')
    print(f'fall per degree north, {lab} (strokes per km2 in one band over the band south of it, from a straight line through the logarithms): '
          f'FLASHMAP Niger {out[0]}, WGLC Niger {out[1]}, FLASHMAP neighbours {out[2]}, WGLC neighbours {out[3]}')
s9, n9 = (Y < 13) & ne, (Y >= 20) & ne
print('the south of 13 N against the north of 20 N, by year, FLASHMAP:', np.round(FL[:, s9].sum(1) / KM2[s9].sum() / (FL[:, n9].sum(1) / KM2[n9].sum()), 0),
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
print('\nPART 2. FLASHMAP, ground strokes 2019-2025\n' + HEAD)
PL = {}
for name, y, x in CITIES:
    PL[name] = ('city', y, test(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land))
L = shape['Lake Chad']
PL['Lake Chad (open water, Natural Earth)'] = ('area', float(Y[L].mean()), test('Lake Chad (open water, Natural Earth)', L, within(L, 100) & land))
for name, poly in HAND.items():
    a = inside([poly]) & land
    PL[name] = ('area', float(Y[a].mean()), test(name, a, within(a, 100) & land & ~a))
print('\nWGLC (WWLLN network), strokes 2019-2025, same cells\n' + HEAD)
for name, (_, _, (a, b)) in PL.items():
    test(name, a, b, G=WG)
print('\nthe land cells around, by latitude: their mean latitude against the place\'s (a ring in a steep gradient is not centred on the place\'s density)')
for name, (_, y, (a, b)) in PL.items():
    print(f'{name}: place cells at {Y[a].mean():.2f} N, land around at {Y[b].mean():.2f} N (from {Y[b].min():.2f} to {Y[b].max():.2f})'
          f' | strokes per cell in seven years, fewest in the place: {int(FL[:, a].sum(0).min())}')

rings = [Path(p) for p in BORDERS['NE']['rings']]


def points(k, y0):
    out = []
    while len(out) < k:
        x, y = RNG.uniform(W[0], W[-1] + .25), RNG.uniform(max(S[0], y0 - 1.5), min(S[-1] + .25, y0 + 1.5))
        if any(p.contains_point((x, y)) for p in rings):
            out.append((y, x))
    return out


def control(make, y0, avoid):
    """1,000 random places in Niger within 1.5 degrees of latitude of y0, each turned into (place cells, land around) by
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


print()
res = []
for name, (kind, y0, (a, b)) in PL.items():
    if kind == 'city':
        c = control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land), y0, a)
        what = 'city test on 1,000 random places'
    else:
        km = np.sqrt(KM2[a].sum() / np.pi)
        c = control(disc(km), y0, a)
        what = f'1,000 random round patches of land, radius {km:.0f} km,'
    print(f'control for {name}: {what} in Niger at {y0 - 1.5:.1f}-{y0 + 1.5:.1f} N: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
          np.round(np.percentile(c[0], [2.5, 5, 50, 95, 97.5]), 2), '| WGLC', np.round(np.percentile(c[1], [2.5, 5, 50, 95, 97.5]), 2))
    out = []
    for k, G in enumerate((FL, WG)):
        v = ratio(G, a, b)
        out.append(f'{v:.2f}, random places as far on the same side: {int((c[k] >= v).sum()) if v >= 1 else int((c[k] <= v).sum())} of 1000')
    res.append(f'{name}: FLASHMAP {out[0]} | WGLC {out[1]}')
print('\n'.join(res))

# Lake Chad's water lies outside Niger. How far is it, and how much of the land around it is Niger's?
L = shape['Lake Chad']
b = within(L, 100) & land
print('\nLake Chad: lake cells inside Niger', int((L & ne).sum()), '| land cells within 100 km', int(b.sum()), 'of them in Niger', int((b & ne).sum()),
      '| nearest lake cell centre to a Niger cell centre, km', round(float(min(np.hypot((Y[ne] - y) * 111.19, (X[ne] - x) * 111.19 * np.cos(np.radians(y))).min() for y, x in zip(Y[L], X[L]))), 0))
# Niger's corner by the lake, by a SIMPLE RULE, not an outline: Niger's cells whose centre is within 200 km of a lake cell centre.
# They hold Niger's part of the old lake bed (the northern pool, not water in Natural Earth) and the land west of it.
C = within(L, 200) & ne & land
cb = within(C, 100) & land & ~C & ~L
print('\nNiger\'s corner by Lake Chad (Niger cells within 200 km of the lake\'s open water): cells', int(C.sum()), '| from', Y[C].min() - .125, 'to', Y[C].max() + .125, 'N and',
      X[C].min() - .125, 'to', X[C].max() + .125, 'E | land cells within 100 km of it', int(cb.sum()), 'of them in Niger', int((cb & ne).sum()))
print(HEAD)
test("Niger's corner by Lake Chad (simple rule)", C, cb)
test("Niger's corner by Lake Chad (simple rule), WGLC", C, cb, G=WG)
km = np.sqrt(KM2[C].sum() / np.pi)
c = control(disc(km), float(Y[C].mean()), C)
print(f'control: 1,000 random round patches of land, radius {km:.0f} km, in Niger within 1.5 degrees of {Y[C].mean():.2f} N: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
      np.round(np.percentile(c[0], [2.5, 5, 50, 95, 97.5]), 2), '| WGLC', np.round(np.percentile(c[1], [2.5, 5, 50, 95, 97.5]), 2))
for k, G in enumerate((FL, WG)):
    v = ratio(G, C, cb)
    print(('FLASHMAP' if k == 0 else 'WGLC'), round(v, 2), 'random places as far on the same side:', int((c[k] >= v).sum()) if v >= 1 else int((c[k] <= v).sum()), 'of 1000')
print('the corner\'s land around, by side: west of', round(float(X[C].mean()), 2), 'E, FLASHMAP', round(dens(FL, cb & (X < X[C].mean())), 3), '| east of it', round(dens(FL, cb & (X >= X[C].mean())), 3),
      '| WGLC west', round(dens(WG, cb & (X < X[C].mean())), 4), 'east', round(dens(WG, cb & (X >= X[C].mean())), 4))

# The Air: the land around split into its west and east sides, since at this latitude Niger's west is much brighter than its east.
a, b = PL['Air mountains (outlined by hand)'][2]
mid = float(X[a].mean())
print('\nAir outline: cells', int(a.sum()), '| from', Y[a].min() - .125, 'to', Y[a].max() + .125, 'N and', X[a].min() - .125, 'to', X[a].max() + .125, 'E'
      ' | strokes per cell in seven years, fewest', int(FL[:, a].sum(0).min()), 'middle', int(np.median(FL[:, a].sum(0))),
      '| share of its seven-year strokes in its busiest year', round(float(FL[:, a].sum(1).max() / FL[:, a].sum()), 2))
for G, lab in ((FL, 'FLASHMAP'), (WG, 'WGLC')):
    w_, e_ = b & (X < mid), b & (X >= mid)
    print(f'{lab}: Air {dens(G, a):.3f} per km2 a year | land around west of {mid:.2f} E ({int(w_.sum())} cells) {dens(G, w_):.3f}, times {ratio(G, a, w_):.2f}, years above 1 {int((G[:, a].sum(1) / KM2[a].sum() > G[:, w_].sum(1) / KM2[w_].sum()).sum())} of 7'
          f' | east of it ({int(e_.sum())} cells) {dens(G, e_):.3f}, times {ratio(G, a, e_):.2f}, years above 1 {int((G[:, a].sum(1) / KM2[a].sum() > G[:, e_].sum(1) / KM2[e_].sum()).sum())} of 7')
# Where did the Air's control patches land? Drawn again with the same rule, only to count them by side.
km = np.sqrt(KM2[a].sum() / np.pi)
xs = []
while len(xs) < 1000:
    y, x = points(1, float(Y[a].mean()))[0]
    p_, q_ = disc(km)(y, x)
    if p_.any() and q_.any() and not (p_ & a).any() and not (q_ & a).any():
        xs.append(x)
xs = np.array(xs)
print('the Air control patches: centres west of the Air', int((xs < mid).sum()), '| east of it', int((xs >= mid).sum()), '| distinct longitudes of the centres, to 0.25 degrees:', len(set(np.round(xs * 4))))
