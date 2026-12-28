"""Bolivia: do big cities and big lakes get a different amount of lightning from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson [WGLC_FILE]
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      optional: wglc_timeseries_05m_monthly.nc (see wglc.py). If given, the lake tests are run on it too.
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
Lakes: the cells whose centre is on the lake, against the land cells within 100 km. Lake Titicaca is taken whole, with Peru's part.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only.
Two controls decide the reading. For the cities: the same test on 1,000 random places in Bolivia (points drawn evenly over the
country). For each lake: the lake's own shape of cells, moved by whole cells to 1,000 random places whose centre is in Bolivia and
whose cells are all land, with the same test. Each control says how many random places are as far from 1 on the same side.
Land means cells whose centre is inside Bolivia, Peru, Brazil, Paraguay, Argentina or Chile and not on a lake: the land around a
border city or lake lies partly in the next country. The salt flats (Uyuni, Coipasa) are not in Natural Earth's lakes, so they
count as land."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
BOX = -71.75, -24.75, -55.75, -8.0   # wider than fetch.py's box, so that the land 150 km around every place in Bolivia is read
RNG = np.random.default_rng(1)
CITIES = [('La Paz and El Alto', -16.50, -68.15), ('Santa Cruz de la Sierra', -17.78, -63.18), ('Cochabamba', -17.39, -66.16),
          ('Sucre', -19.04, -65.26), ('Oruro', -17.97, -67.11), ('Tarija', -21.53, -64.73)]
WATERS = ['Lago Titicaca', 'Lago Poopó']

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
G = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
del n
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings):
    m = np.zeros(len(PTS), bool)
    for r in rings:
        m |= Path(r).contains_points(PTS)
    return m.reshape(X.shape)


land = np.zeros(X.shape, bool)
for c in ('BO', 'PE', 'BR', 'PY', 'AR', 'CL'):
    land |= inside(BORDERS[c]['rings'])
shape, water = {}, np.zeros(X.shape, bool)
for f in json.load(open(sys.argv[2], encoding='utf-8'))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        m = inside([p[0] for p in polys])
        water |= m
        (w, s), (e, nn) = np.vstack([p[0] for p in polys]).min(0), np.vstack([p[0] for p in polys]).max(0)
        key = f['properties'].get('name') or f'Unnamed lake, {-nn:.1f}-{-s:.1f} S {-e:.1f}-{-w:.1f} W'   # Natural Earth gives no name
        shape[key] = shape.get(key, np.zeros(X.shape, bool)) | m
land &= ~water


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


def ratio(g, a, b):
    return (g[:, a].sum() / KM2[a].sum()) / (g[:, b].sum() / KM2[b].sum())


RES = []


def test(name, a, b, g=G):
    A, B = g[:, a].sum(1), g[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    RES.append((name, (A.sum() / ka) / (B.sum() / kb)))
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return a, b


HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
print(HEAD)
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for name, y, x in CITIES:
    a, b = test(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land)
    ca |= a
    cb |= b
test('All six cities together', ca, cb & ~ca)
# Cochabamba lies in a valley near the brightest cells in Bolivia (the Chapare, on the slope where the Andes meet the lowlands).
# How many of the country's ten busiest cells are in its ring of land, and what is the test without them?
bo = inside(BORDERS['BO']['rings'])
dens = np.where(bo, G.sum(0) / 7 / KM2, 0)
top = np.zeros(X.shape, bool)
top.ravel()[np.argsort(dens.ravel())[::-1][:10]] = True
cy, cx = -17.39, -66.16
ring = near(cy, cx, 150) & ~near(cy, cx, 50) & land
dist = np.hypot((Y[top & ring] - cy) * 111.19, (X[top & ring] - cx) * 111.19 * np.cos(np.radians(cy)))
print(f'Cochabamba: {int((top & ring).sum())} of the ten busiest cells in Bolivia are in its ring of land, {dist.min():.0f} to {dist.max():.0f} km from the centre')
test('Cochabamba, ring without the ten busiest cells in Bolivia', near(cy, cx, 25) & land, ring & ~top)
for name in WATERS:
    L = shape[name]
    test(name, L, within(L, 100) & land)

# Control for the cities: the same test on 1,000 random places inside Bolivia. It shows how much a place differs from the land
# around it when there is no city: the ranges above only cover the difference between years, not this.
rings = [Path(p) for p in BORDERS['BO']['rings']]
r = []
while len(r) < 1000:
    x, y = RNG.uniform(W[0], W[-1] + .25), RNG.uniform(S[0], S[-1] + .25)
    if not any(p.contains_point((x, y)) for p in rings):
        continue
    a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    if a.any():
        r.append(ratio(G, a, b))
r = np.array(r)
print('city control, 1,000 random places: percentiles 2.5, 5, 50, 95, 97.5 of "times the land around":', np.round(np.percentile(r, [2.5, 5, 50, 95, 97.5]), 2))
for name, v in RES[:8]:
    side = r >= v if v >= 1 else r <= v
    print(f'{name} ({v:.2f}): random places {"at or above" if v >= 1 else "at or below"}: {int(side.sum())} of 1000')


def moved(L, g):
    """The lake's shape of cells moved to 1,000 random places (centre in Bolivia, all its cells land), tested the same way."""
    ii, jj = np.nonzero(L)
    ci, cj = int(round(ii.mean())), int(round(jj.mean()))
    out = []
    centres = np.argwhere(bo)
    while len(out) < 1000:
        i0, j0 = centres[RNG.integers(len(centres))]
        i, j = ii - ci + i0, jj - cj + j0
        if i.min() < 0 or j.min() < 0 or i.max() >= X.shape[0] or j.max() >= X.shape[1]:
            continue
        a = np.zeros(X.shape, bool)
        a[i, j] = True
        if not land[a].all():
            continue
        out.append(ratio(g, a, within(a, 100) & land & ~a))
    return np.array(out)


def lake_control(g, label):
    for name in WATERS:
        L = shape[name]
        v = ratio(g, L, within(L, 100) & land)
        c = moved(L, g)
        side = c >= v if v >= 1 else c <= v
        print(f'{label} lake control, {name} ({v:.2f}), its shape moved to 1,000 random places: percentiles 2.5, 50, 97.5:',
              np.round(np.percentile(c, [2.5, 50, 97.5]), 2), f'| as far from 1 on the same side: {int(side.sum())} of 1000')


lake_control(G, 'FLASHMAP')

if len(sys.argv) > 3:
    # The second network, WGLC, on the same 0.25 degree cells (three by three of its cells make one) and the same years.
    import wglc
    lat, lon, months, w, _ = wglc.read(sys.argv[3], box=BOX)
    Wm = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))
    Wy = Wm[2019 - months[0][0]:2026 - months[0][0]]
    print('WGLC, the lakes:')
    print(HEAD)
    for name in WATERS:
        L = shape[name]
        test(name + ' (WGLC)', L, within(L, 100) & land, g=Wy)
    lake_control(Wy, 'WGLC')
