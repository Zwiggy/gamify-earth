"""Panama: does the land get a different amount of lightning from the sea on each side, does the Pacific side get a different
amount from the Caribbean side, and do Gatun Lake, the islands and the biggest cities get a different amount from what is
around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE WGLC_FILE lakes.geojson
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py). Every test is run on it too, with the same controls.
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
The data is a count per day and cell of about 28 km (at Panama's latitudes 28 km north-south, 27.5 km east-west), so masts
cannot be tested. Things 30 km wide or more can. All tests were chosen before any of them was run.
Land is a cell whose centre is inside any country of the project's border file and not on a lake; sea is every other cell, split
into the Pacific and the Caribbean by sides.py. Sea cells that a line of Panama's border passes through are left out of the
sea, as they hold some land.
Land against sea: Panama's mainland cells within 50 km of a Pacific sea cell (the Pacific coast strip), against the Pacific sea
cells within 100 km of that strip; the same for the Caribbean.
Pacific side against Caribbean side: all of Panama's cells, split by sides.py (nearer ocean). The same for Costa Rica, as a
comparison, not a control.
Gatun Lake: the cells whose centre is on the lake (Natural Earth), against the land cells within 100 km. No cell centre is on it,
so the cell holding the largest part of the lake is used. (This rule was settled before the first run, but written into the
script only after that run stopped on the empty lake.)
Islands: the cells whose centre is on one of Panama's islands (every ring of the border but the mainland), against the sea within
100 km. An island with no cell centre on it is not tested.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
"Times the area around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only.
Controls decide the reading. Land against sea: made-up land, the coast strip's own shape of cells moved by whole cells to
1,000 places in the same ocean where all its cells are open sea (50 km or more from land), tested the same way. Islands: the
same with the islands' shape, in the Pacific. Gatun Lake: its shape moved to 1,000 places where all its cells are land in Panama,
Costa Rica or Colombia. Cities: the city test on 1,000 random places on Panama's mainland (points drawn evenly). If an ocean has
fewer than 1,000 places where a shape fits, places are drawn again with repeats, and the number of different places is printed.
The Pacific side against the Caribbean side has no random copies: its only checks are the years and the second network, a
weak control."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import sides
import wglc
BOX = -92.0, 1.0, -72.0, 15.0   # the same wide grid as sides.py in check.py: open sea on both sides, land 150 km around Panama
RNG = np.random.default_rng(1)
np.set_printoptions(suppress=True)
CITIES = [('Panama City', 8.98, -79.52), ('Colon', 9.36, -79.90), ('David', 8.43, -82.43)]

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
GF = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
del n
lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
GW = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))[2019 - months[0][0]:2026 - months[0][0]]
del w
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings, pts=PTS):
    m = np.zeros(len(pts), bool)
    for r in rings:
        m |= Path(r).contains_points(pts)
    return m.reshape(-1)


def grid(m):
    return m.reshape(X.shape)


def touched(rings):
    """Cells of this 0.25 degree grid that a ring's line passes through (steps of 0.005 degrees along each edge)."""
    m = np.zeros(X.shape, bool)
    for r in rings:
        p = np.array(r, float)
        for (x1, y1), (x2, y2) in zip(p, np.roll(p, -1, 0)):
            t = np.linspace(0, 1, int(max(abs(x2 - x1), abs(y2 - y1)) / .005) + 2)
            i = np.floor((y1 + t * (y2 - y1) - S[0]) * 4).astype(int)
            j = np.floor((x1 + t * (x2 - x1) - W[0]) * 4).astype(int)
            ok = (i >= 0) & (i < len(S)) & (j >= 0) & (j < len(W))
            m[i[ok], j[ok]] = True
    return m


allland = sides.land_mask(X, Y, BORDERS)
pac, car = sides.oceans(X, Y, allland)
lakes, gatun_poly = {}, None
for f in json.load(open(sys.argv[3]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] + .25 and S[0] < p[0][0][1] < S[-1] + .25 for p in polys):
        lakes[f['properties'].get('name') or 'unnamed'] = grid(inside([p[0] for p in polys]))
        if f['properties'].get('name') == 'Lago Gatun':
            gatun_poly = [p[0] for p in polys]
lake = np.any(list(lakes.values()), 0)
land = allland & ~lake
line = touched(BORDERS['PA']['rings'])
pac_sea, car_sea = pac & ~line, car & ~line
rings = sorted(BORDERS['PA']['rings'], key=len, reverse=True)
pa = grid(inside(rings))
mainland = grid(inside(rings[:1]))
isles = pa & ~mainland
pcr = np.zeros(X.shape, bool)
for c in ('PA', 'CR', 'CO'):
    pcr |= grid(inside(BORDERS[c]['rings']))
pcr &= ~lake
pside, cside = sides.side(X, Y, pa, pac, car)
cr = grid(inside(BORDERS['CR']['rings']))
crp, crc = sides.side(X, Y, cr, pac, car)


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


def ratio(g, a, b):
    return (g[:, a].sum() / KM2[a].sum()) / (g[:, b].sum() / KM2[b].sum())


def test(name, a, b, g):
    A, B = g[:, a].sum(1), g[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    t = (A.sum() / ka) / (B.sum() / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.3f} | {b.sum()} | {B.sum() / kb / 7:.3f} | {t:.3f} | {lo:.3f}-{hi:.3f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return t


pstrip = mainland & within(pac, 50)
cstrip = mainland & within(car, 50)
ROWS = [('Pacific coast strip (land within 50 km of the Pacific) against the Pacific within 100 km', pstrip, within(pstrip, 100) & pac_sea, 'pac'),
        ('Caribbean coast strip (land within 50 km of the Caribbean) against the Caribbean within 100 km', cstrip, within(cstrip, 100) & car_sea, 'car'),
        ('Pacific side of Panama against the Caribbean side', pside, cside, None),
        ('Comparison: Pacific side of Costa Rica against its Caribbean side', crp, crc, None)]
# Gatun Lake has no cell centre on it at 0.25 degrees. Then the test takes the one cell holding the largest part of the lake,
# found by laying points 0.005 degrees apart over the lake and counting them per cell. That cell holds land too (printed below).
gatun = lakes['Lago Gatun'].copy()
if not gatun.any():
    a = np.vstack(gatun_poly)
    gx, gy = np.meshgrid(np.arange(a[:, 0].min(), a[:, 0].max(), .005), np.arange(a[:, 1].min(), a[:, 1].max(), .005))
    on = inside(gatun_poly, np.c_[gx.ravel(), gy.ravel()])
    ci = np.floor((gy.ravel()[on] - S[0]) * 4).astype(int) * X.shape[1] + np.floor((gx.ravel()[on] - W[0]) * 4).astype(int)
    k = np.bincount(ci, minlength=X.size)
    gatun.ravel()[int(k.argmax())] = True
    i, j = divmod(int(k.argmax()), X.shape[1])
    print(f'Gatun Lake: no cell centre on it; the cell centred {Y[i, j]:.3f} N {X[i, j]:.3f} E holds {k.max() / on.sum():.0%} of the lake, and the lake is'
          f' {k.max() * .005 ** 2 / .25 ** 2:.0%} of that cell (in degrees squared)')
ROWS.append(('Gatun Lake (the cell holding most of it) against land within 100 km', gatun, within(gatun, 100) & land & ~gatun, 'lake'))
if isles.any():
    ROWS.append(("Panama's islands against the sea within 100 km", isles, within(isles, 100) & (pac_sea | car_sea) & ~isles, 'isle'))
city = {name: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land) for name, y, x in CITIES}
ca = np.any([a for a, b in city.values()], 0)
cb = np.any([b for a, b in city.values()], 0) & ~ca
print('cells: Panama', int(pa.sum()), '| mainland', int(mainland.sum()), '| islands', int(isles.sum()), '| Pacific side', int(pside.sum()), '| Caribbean side', int(cside.sum()),
      '| Pacific strip', int(pstrip.sum()), '| Caribbean strip', int(cstrip.sum()), '| Gatun Lake', int(gatun.sum()), '| Costa Rica Pacific / Caribbean side', int(crp.sum()), int(crc.sum()))
for r in rings[1:]:
    a = np.array(r)
    print(f'island ring around {a[:, 1].mean():.2f} N {a[:, 0].mean():.2f} E: cells with their centre on it {int(grid(inside([r])).sum())}')
print('lakes from Natural Earth in the box:', sorted(lakes), '| their cells', int(lake.sum()))


def moved(shape, where, k=1000):
    """The shape moved by whole cells to k places where all its cells are in where. Returns the masks and the number of different places."""
    ii, jj = np.nonzero(shape)
    ci, cj = int(round(ii.mean())), int(round(jj.mean()))
    ok = []
    for i0, j0 in np.argwhere(where):
        i, j = ii - ci + i0, jj - cj + j0
        if i.min() < 0 or j.min() < 0 or i.max() >= X.shape[0] or j.max() >= X.shape[1]:
            continue
        if where[i, j].all():
            ok.append((i, j))
    if not ok:
        return [], 0
    out = []
    for t in RNG.choice(len(ok), k, replace=len(ok) < k):
        a = np.zeros(X.shape, bool)
        a[ok[t]] = True
        out.append(a)
    return out, len(ok)


open_pac, open_car = pac_sea & ~within(allland, 50), car_sea & ~within(allland, 50)
ctrl = {}
for name, a, b, kind in ROWS:
    if kind == 'pac':
        ctrl[name] = ('pac', *moved(a, open_pac))
    elif kind == 'car':
        ctrl[name] = ('car', *moved(a, open_car))
    elif kind == 'isle':
        ctrl[name] = ('pac', *moved(a, open_pac))
    elif kind == 'lake':
        ctrl[name] = ('lake', *moved(a, pcr & land))
for name, (kind, ms, k) in ctrl.items():
    print(f'control for "{name}": {len(ms)} moved shapes, {k} different places')
pts = []
while len(pts) < 1000:
    y, x = RNG.uniform(7.0, 9.75), RNG.uniform(-83.25, -77.0)
    if inside(rings[:1], np.array([[x, y]]))[0] and (near(y, x, 25) & land).any():
        pts.append((y, x))


def side(c, v):
    return int((c >= v).sum()) if v >= 1 else int((c <= v).sum())


HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times the area around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
for label, g in (('FLASHMAP', GF), ('WGLC', GW)):
    print(f'\n{label}\n{HEAD}')
    got = {}
    for name, a, b, _ in ROWS:
        got[name] = test(name, a, b, g)
    for name, _, _ in CITIES:
        got[name] = test(name, *city[name], g)
    got['All three cities together'] = test('All three cities together', ca, cb, g)
    print(f'{label} open Pacific (50 km or more from land): {g[:, open_pac].sum() / KM2[open_pac].sum() / 7:.3f} per km2 a year | open Caribbean: {g[:, open_car].sum() / KM2[open_car].sum() / 7:.3f}'
          f' | all land cells in the box: {g[:, land].sum() / KM2[land].sum() / 7:.3f}')
    for name, (kind, ms, k) in ctrl.items():
        if not ms:
            continue
        around = {'pac': pac_sea, 'car': car_sea, 'lake': land}[kind]
        c = np.array([ratio(g, a, within(a, 100) & around & ~a) for a in ms])
        v = got[name]
        print(f'{label} control for "{name}" ({v:.3f}): percentiles 2.5, 5, 50, 95, 97.5:', np.round(np.percentile(c, [2.5, 5, 50, 95, 97.5]), 3),
              '| lowest', round(float(c.min()), 3), '| highest', round(float(c.max()), 3), f'| {"at or above" if v >= 1 else "at or below"}: {side(c, v)} of 1000')
    r = np.array([ratio(g, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land) for y, x in pts])
    print(f'{label} city control, 1,000 random places on the mainland: percentiles 2.5, 5, 50, 95, 97.5:', np.round(np.percentile(r, [2.5, 5, 50, 95, 97.5]), 3))
    for name in [c[0] for c in CITIES] + ['All three cities together']:
        v = got[name]
        print(f'{label} {name} ({v:.3f}): random places {"at or above" if v >= 1 else "at or below"}: {side(r, v)} of 1000')
