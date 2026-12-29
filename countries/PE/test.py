"""Peru: does the coast, Lake Titicaca, or a big city get a different amount of lightning from the land around it? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py). Every test is run on it too, with the same controls.
The data is a count per day and cell of about 28 km (at Peru's latitudes 28 km north-south and 26 to 28 km east-west), so masts
cannot be tested. Things 30 km wide or more can.
Coast: land cells whose centre is within 50 km of a sea cell's centre, against the land cells 50 to 150 km from the sea (the next
strip in, the western slope of the Andes), and against all land in Peru further in. North and south of 8 S are also taken apart.
Lake Titicaca: the cells whose centre is on the lake (taken whole, with Bolivia's part), against the land cells within 100 km.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only.
Controls decide the reading. Cities: the same test on 1,000 random places in Peru (points drawn evenly over the country), and,
for a city on the coast, on 1,000 random places in the coast strip. The lake: its own shape of cells moved by whole cells to 1,000
random places whose centre is in Peru and whose cells are all land, with the same test. The coast is one strip along the whole
country, so it has no random copies: the check for it is whether the second network finds the same.
Land means cells whose centre is inside Peru, Ecuador, Colombia, Brazil, Bolivia or Chile and not on a lake: the land around a
border place lies partly in the next country. Sea cells are never land."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = -83.0, -20.0, -67.0, 1.75   # wider than fetch.py's box, so that the land 150 km around every place in Peru is read
RNG = np.random.default_rng(1)
np.set_printoptions(suppress=True)
CITIES = [('Lima', -12.05, -77.04, True), ('Arequipa', -16.40, -71.54, False), ('Cusco', -13.53, -71.97, False),
          ('Iquitos', -3.75, -73.25, False), ('Pucallpa', -8.38, -74.55, False)]   # name, lat, lon, on the coast
LAKE = 'Lago Titicaca'

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
GF = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
del n
lat, lon, months, w, _ = wglc.read(sys.argv[3], box=BOX)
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


land = np.zeros(X.shape, bool)
for c in ('PE', 'EC', 'CO', 'BR', 'BO', 'CL'):
    land |= grid(inside(BORDERS[c]['rings']))
sea = ~land
pe = grid(inside(BORDERS['PE']['rings']))
water = np.zeros(X.shape, bool)
L = np.zeros(X.shape, bool)
for f in json.load(open(sys.argv[2], encoding='utf-8'))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        m = grid(inside([p[0] for p in polys]))
        water |= m
        if f['properties'].get('name') == LAKE:
            L |= m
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


def test(name, a, b, g):
    if not a.sum():
        print(f'| {name} | 0 | - | - | - | - | - | - |', flush=True)
        return None
    A, B = g[:, a].sum(1), g[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    t = (A.sum() / ka) / (B.sum() / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.3f} | {b.sum()} | {B.sum() / kb / 7:.3f} | {t:.3f} | {lo:.3f}-{hi:.3f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return t


# The coast. A coast cell can be partly sea, so the coast also with only the cells whose four corners are all on land.
from_sea = within(sea, 50)
coast = from_sea & land & pe
slope = within(sea, 150) & ~from_sea & land & pe
deep = land & pe & ~from_sea
whole = np.ones(X.shape, bool)
for dx in (-.125, .125):
    for dy in (-.125, .125):
        lc = np.zeros(len(PTS), bool)
        for c in ('PE', 'EC', 'CO', 'BR', 'BO', 'CL'):
            lc |= inside(BORDERS[c]['rings'], np.c_[X.ravel() + dx, Y.ravel() + dy])
        whole &= grid(lc)
north = Y > -8
COASTS = [('Coast (land within 50 km of the sea) against land 50-150 km from the sea', coast, slope),
          ('Coast against all land in Peru further in', coast, deep),
          ('Coast north of 8 S against land 50-150 km from the sea north of 8 S', coast & north, slope & north),
          ('Coast south of 8 S against land 50-150 km from the sea south of 8 S', coast & ~north, slope & ~north),
          ('Coast, cells wholly on land, against land 50-150 km from the sea', coast & whole, slope)]
lake_ring = within(L, 100) & land
city = {}
for name, y, x, _ in CITIES:
    city[name] = (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land)
ca = np.any([a for a, b in city.values()], 0)
cb = np.any([b for a, b in city.values()], 0) & ~ca

HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
rng_pts = []                       # the same random places for both networks
while len(rng_pts) < 1000:
    x, y = RNG.uniform(W[0], W[-1] + .25), RNG.uniform(S[0], S[-1] + .25)
    if inside(BORDERS['PE']['rings'], np.array([[x, y]]))[0]:
        a = near(y, x, 25) & land
        if a.any():
            rng_pts.append((y, x))
coast_pts = []
sea_pts = np.c_[Y[sea], X[sea]]
while len(coast_pts) < 1000:
    x, y = RNG.uniform(W[0], W[-1] + .25), RNG.uniform(S[0], S[-1] + .25)
    if inside(BORDERS['PE']['rings'], np.array([[x, y]]))[0] and \
            (np.hypot((sea_pts[:, 0] - y) * 111.19, (sea_pts[:, 1] - x) * 111.19 * np.cos(np.radians(y))) <= 50).any():
        if (near(y, x, 25) & land).any():
            coast_pts.append((y, x))
ii, jj = np.nonzero(L)
ci, cj = int(round(ii.mean())), int(round(jj.mean()))


def shapes(where):
    """Lake Titicaca's shape of cells moved to 1,000 random places whose centre cell is in `where` and whose cells are all land."""
    out = []
    centres = np.argwhere(where)
    while len(out) < 1000:
        i0, j0 = centres[RNG.integers(len(centres))]
        i, j = ii - ci + i0, jj - cj + j0
        if i.min() < 0 or j.min() < 0 or i.max() >= X.shape[0] or j.max() >= X.shape[1]:
            continue
        a = np.zeros(X.shape, bool)
        a[i, j] = True
        if land[a].all():
            out.append(a)
    return out


# Peru-wide, and only in the southern Andes (the same rough line as in check.py: south of 10 S, west of the foot of the eastern
# slope, not in the coast strip), where the lake is: Peru-wide the shapes land on the dark coast and in the bright lowlands too.
foot = -77.5 + (7.5 / 9) * np.clip(-5 - Y, 0, None)
andes = pe & ~((X > foot) & (Y > -14)) & (Y <= -10) & ~from_sea
moved, moved_andes = shapes(pe), shapes(andes)


def side(c, v):
    return int((c >= v).sum()) if v >= 1 else int((c <= v).sum())


for label, g in (('FLASHMAP', GF), ('WGLC', GW)):
    print(f'\n{label}\n{HEAD}')
    got = {}
    for name, a, b in COASTS:
        test(name, a, b, g)
    got['Lake Titicaca, whole'] = test('Lake Titicaca, whole', L, lake_ring, g)
    got['Lake Titicaca, cells in Peru'] = test('Lake Titicaca, cells in Peru', L & pe, lake_ring, g)
    for name, _, _, _ in CITIES:
        got[name] = test(name, *city[name], g)
    got['All five cities together'] = test('All five cities together', ca, cb, g)
    r = np.array([ratio(g, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land) for y, x in rng_pts])
    rc = np.array([ratio(g, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land) for y, x in coast_pts])
    lc = np.array([ratio(g, a, within(a, 100) & land & ~a) for a in moved])
    la = np.array([ratio(g, a, within(a, 100) & land & ~a) for a in moved_andes])
    print(f'{label} city control, 1,000 random places in Peru: percentiles 2.5, 5, 50, 95, 97.5:', np.round(np.percentile(r, [2.5, 5, 50, 95, 97.5]), 3))
    print(f'{label} coast city control, 1,000 random places in the coast strip: percentiles 2.5, 5, 50, 95, 97.5:', np.round(np.percentile(rc, [2.5, 5, 50, 95, 97.5]), 3))
    print(f'{label} lake control, Lake Titicaca\'s shape ({int(L.sum())} cells) moved to 1,000 random places: percentiles 2.5, 5, 50, 95, 97.5:', np.round(np.percentile(lc, [2.5, 5, 50, 95, 97.5]), 2))
    print(f'{label} lake control in the southern Andes only: percentiles 2.5, 5, 50, 95, 97.5:', np.round(np.percentile(la, [2.5, 5, 50, 95, 97.5]), 2))
    for name, v in got.items():
        if v is None:
            continue
        words = 'at or above' if v >= 1 else 'at or below'
        if name.startswith('Lake'):
            print(f'{label} {name} ({v:.3f}): moved shapes {words}: {side(lc, v)} of 1000 | in the southern Andes only: {side(la, v)} of 1000')
        else:
            extra = f' | random places in the coast strip {words}: {side(rc, v)} of 1000' if name == 'Lima' else ''
            print(f'{label} {name} ({v:.3f}): random places {words}: {side(r, v)} of 1000{extra}')
