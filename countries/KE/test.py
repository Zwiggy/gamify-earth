"""Kenya: do Lakes Victoria and Turkana, Lake Victoria's shore, the west, the coast, Mount Kenya and the biggest cities get a
different amount of lightning from what is around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); everything is run in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Every split below was chosen before its result was seen.
Lakes: the cells whose centre is on the water, against the land cells within 100 km. Lake Victoria is taken whole, with its
parts in Uganda and Tanzania (as in the Tanzania pull request, countries/TZ), and also with only Kenya's part (the lake cells
inside Kenya's border) against the land within 100 km of it. Lake Turkana is taken whole (all its cells are inside Kenya's border).
Shore: the land cells whose centre is within 25 km of Lake Victoria's outline, against the land cells 50 to 100 km from it;
for the whole lake and for Kenya's land alone.
The west: Kenya's land west of 35.5 E and south of 1.5 N (the Lake Victoria basin, as in check.py; a box drawn by hand with
straight lines), against the rest of Kenya's land; and, without a control, against the dry north and east (Kenya's land north
of 1.5 N west of 38 E, and east of 38 E north of 1 S, as in check.py).
Coast: Kenya's land cells whose centre is within 50 km of a sea cell's centre, against Kenya's land 50 to 150 km from the sea;
north and south of 3 S. Its control is the same test moved inland: the land 50 to 100 km from the sea against the land 100 to
200 km from it. Also the sea within 50 km of Kenya's coast against that coast, and strokes per km2 in bands of distance from the sea.
Mount Kenya and the cities: the cells whose centre is within 25 km of the summit or the city centre, against the land cells
50 to 150 km away.
"Times what is around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. The controls decide the reading:
- for Mount Kenya and the cities, the same test on 1,000 random places on Kenya's land (points drawn evenly over it);
- for each lake, the same test on 1,000 random round patches of land with as many km2 as the lake, centred on points drawn
  evenly over Kenya's land; and for Lake Turkana and Kenya's part of Lake Victoria also the lake's own shape (its cells) moved
  to 1,000 such points, kept only where every moved cell is land;
- for the shore, around 1,000 random round patches of land with as many km2 as the lake (the whole lake, or Kenya's part for
  the Kenyan side): the land 0 to 25 km outside the patch against the land 50 to 100 km outside it. A round patch has far less
  shore than the lake, so this control is rough;
- for the west, 1,000 random round patches of Kenya's land with as many km2 as the west, each against the rest of Kenya's land.
For each row the control says how many random places are as far from 1 on the same side.
Land means cells whose centre is inside any country's border in the project and not on a lake; sea cells are never land."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 29.5, -6.5, 44.0, 8.0   # wider than fetch.py's box: the land 150 km around every place, all of Lake Victoria, and sea
RNG = np.random.default_rng(1)
CITIES = [('Nairobi', -1.29, 36.82), ('Mombasa', -4.04, 39.67), ('Kisumu', -0.09, 34.77), ('Nakuru', -0.30, 36.07),
          ('Eldoret', 0.51, 35.27)]
PLACES = [('Kakamega', 0.28, 34.75), ('Mount Kenya (Batian summit)', -0.15, 37.31)]   # typed in by hand, like the city centres
WATERS = [('Lake Victoria, whole', 'Lake Victoria'), ('Lake Turkana, whole', 'Lake Turkana')]   # name shown, name in Natural Earth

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
            outline[name] = [np.array(p[0]) for p in polys]
land = country & ~water
sea = ~country & ~water
keb = inside(BORDERS['KE']['rings'])
rings = [np.array(r) for r in BORDERS['KE']['rings']]
ke = keb & land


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


# Distance from each cell centre to Lake Victoria's outline, the outline's edges cut into steps of about 1 km.
p = np.vstack(outline['Lake Victoria'])
dense = np.vstack([np.linspace(p[k], p[k + 1], int(np.hypot(*(p[k + 1] - p[k])) / .01) + 2) for k in range(len(p) - 1)])
dlake = np.full(X.shape, 1e9)
for x, y in dense:
    dlake = np.minimum(dlake, np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))))
dsea = dist_to(sea)
WM = {}
for name, key in WATERS:
    WM[name] = shape[key], within(shape[key], 100) & land
V = shape['Lake Victoria']
WM['Lake Victoria, Kenya\'s part'] = V & keb, within(V & keb, 100) & land
SH = {'Shore: land within 25 km of Lake Victoria': (land & (dlake <= 25), land & (dlake > 50) & (dlake <= 100)),
      'Shore, Kenyan side': (ke & (dlake <= 25), ke & (dlake > 50) & (dlake <= 100))}
west = ke & (X < 35.5) & (Y < 1.5)
dry = ke & (((Y > 1.5) & (X < 38)) | ((X >= 38) & (Y > -1)))
RE = {'The west, against the rest of Kenya\'s land': (west, ke & ~west),
      'The west, against the dry north and east (no control)': (west, dry)}
CO = {'Coast: Kenya\'s land within 50 km of the sea, against 50-150 km': (ke & (dsea <= 50), ke & (dsea > 50) & (dsea <= 150)),
      'Coast, north of 3 S': (ke & (dsea <= 50) & (Y > -3), ke & (dsea > 50) & (dsea <= 150) & (Y > -3)),
      'Coast, south of 3 S': (ke & (dsea <= 50) & (Y <= -3), ke & (dsea > 50) & (dsea <= 150) & (Y <= -3)),
      'Coast control: land 50-100 km from the sea, against 100-200 km': (ke & (dsea > 50) & (dsea <= 100), ke & (dsea > 100) & (dsea <= 200)),
      'Sea within 50 km of Kenya\'s coast, against Kenya\'s land within 50 km of the sea': (sea & within(ke & (dsea <= 50), 50), ke & (dsea <= 50))}
CM = {}
for name, y, x in PLACES:
    CM[name] = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for name, y, x in CITIES:
    CM[name] = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    ca |= CM[name][0]
    cb |= CM[name][1]
CM['All five cities together'] = ca, cb & ~ca

for name, key in WATERS:
    print(f'{name}: cells with their centre on it {int(shape[key].sum())} | of them inside Kenya\'s border {int((shape[key] & keb).sum())}')
HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times what is around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
ALL = list(WM.items()) + list(SH.items()) + list(RE.items()) + list(CO.items()) + list(CM.items())
for label, G in (('FLASHMAP, ground strokes 2019-2025', FL), ('WGLC (WWLLN network), strokes 2019-2025, same cells', WG)):
    print(f'\n{label}\n' + HEAD)
    for name, (a, b) in ALL:
        test(name, a, b, G)
print('\nKenya\'s land by distance from the sea, strokes per km2 a year:')
for lo, hi in ((0, 25), (25, 50), (50, 100), (100, 150), (150, 200), (200, 300), (300, 450)):
    m = ke & (dsea > lo) & (dsea <= hi)
    if not m.any():                                # a land cell centre is never nearer than about 28 km to a sea cell centre
        print(f'{lo}-{hi} km: no cell')
        continue
    per = lambda G, k: f'{G[:, k].sum() / 7 / KM2[k].sum():.2f}' if k.any() else 'no cell'
    print(f'{lo}-{hi} km: {int(m.sum())} cells | FLASHMAP {per(FL, m)} | WGLC {WG[:, m].sum() / 7 / KM2[m].sum():.3f}'
          f' | north of 3 S: FLASHMAP {per(FL, m & (Y > -3))}, south of 3 S: {per(FL, m & (Y <= -3))}')

# Controls.
paths = [Path(r) for r in rings]
lakepaths = [Path(q) for k in shape for q in outline[k]]


def points():
    """A point drawn evenly over Kenya's land: inside the border and not on a lake."""
    while True:
        x, y = RNG.uniform(33.9, 41.9), RNG.uniform(-4.7, 5.5)
        if any(r.contains_point((x, y)) for r in paths) and not any(q.contains_point((x, y)) for q in lakepaths):
            return y, x


def control(make, where=points):
    """1,000 random places, each turned into (place cells, cells around) by make(y, x); places with no cell in either set
    (or that make() turns down) are skipped and drawn again. Returns the "times what is around" of each place, in FLASHMAP and
    in WGLC, and the number of points drawn."""
    out, tries = [], 0
    CENTRES.clear()
    while len(out) < 1000:
        tries += 1
        y, x = where()
        a, b = make(y, x)
        if a.any() and b.any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
            CENTRES.append((y, x))
    return np.array(out).T, tries


CENTRES = []                                       # the points of the last control run, kept for the follow-up below


def disc(km):
    def make(y, x):
        a = near(y, x, km) & land
        return a, within(a, 100) & land & ~a
    return make


def moved(mask):
    """The lake's own cells moved so that the cell nearest their middle lands on the random point. Turned down unless every
    moved cell is inside the box and on land."""
    ii, jj = np.nonzero(mask)
    ci, cj = ii.mean(), jj.mean()
    k = int(np.argmin((ii - ci) ** 2 + (jj - cj) ** 2))
    def make(y, x):
        i0, j0 = int((y - S[0]) / .25), int((x - W[0]) / .25)
        a2, b2 = ii - ii[k] + i0, jj - jj[k] + j0
        none = np.zeros(X.shape, bool)
        if a2.min() < 0 or b2.min() < 0 or a2.max() >= X.shape[0] or b2.max() >= X.shape[1]:
            return none, none
        a = none.copy()
        a[a2, b2] = True
        if not land[a].all():
            return none, none
        return a, within(a, 100) & land & ~a
    return make


def ring(km):
    def make(y, x):
        d = np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y)))
        return land & (d > km) & (d <= km + 25), land & (d > km + 50) & (d <= km + 100)
    return make


def region(km):
    def make(y, x):
        a = near(y, x, km) & ke
        return a, ke & ~a
    return make


P = [2.5, 5, 50, 95, 97.5]
CTRL = {}
CTRL['city'], t = control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land))
print('\ncity control, 1,000 random places on Kenya\'s land: percentiles 2.5, 5, 50, 95, 97.5 of "times what is around": FLASHMAP',
      np.round(np.percentile(CTRL['city'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['city'][1], P), 2))
for name, (a, _) in WM.items():
    km = np.sqrt(KM2[a].sum() / np.pi)
    CTRL[name], t = control(disc(km))
    print(f'lake control for {name}: 1,000 random round patches of land, radius {km:.0f} km: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
          np.round(np.percentile(CTRL[name][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[name][1], P), 2))
for name in ('Lake Turkana, whole', 'Lake Victoria, Kenya\'s part'):
    CTRL[name + ' moved'], t = control(moved(WM[name][0]))
    print(f'moved-shape control for {name}: its {int(WM[name][0].sum())} cells moved to 1,000 random points on Kenya\'s land ({t} points drawn to keep 1,000 all on land):'
          f' percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP', np.round(np.percentile(CTRL[name + ' moved'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[name + ' moved'][1], P), 2))
for name, key in (('Shore: land within 25 km of Lake Victoria', V), ('Shore, Kenyan side', V & keb)):
    km = np.sqrt(KM2[key].sum() / np.pi)
    CTRL[name], t = control(ring(km))
    print(f'shore control for {name}: land 0-25 km outside 1,000 random round patches of radius {km:.0f} km, against 50-100 km outside: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
          np.round(np.percentile(CTRL[name][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[name][1], P), 2))
km = np.sqrt(KM2[west].sum() / np.pi)
CTRL['The west, against the rest of Kenya\'s land'], t = control(region(km))
print(f'control for the west: 1,000 random round patches of Kenya\'s land of radius {km:.0f} km, against the rest of Kenya\'s land: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
      np.round(np.percentile(CTRL['The west, against the rest of Kenya\'s land'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['The west, against the rest of Kenya\'s land'][1], P), 2))
# FOLLOW-UP, added after the result was seen: are the random patches as bright as the west simply patches on the west?
c, cy, cx = CTRL['The west, against the rest of Kenya\'s land'], *np.array(CENTRES).T
for k, G in enumerate(('FLASHMAP', 'WGLC')):
    v = ratio((FL, WG)[k], *RE['The west, against the rest of Kenya\'s land'])
    hit = c[k] >= v
    print(f'follow-up, {G}: of the {int(hit.sum())} patches as bright as the west, centred inside the west\'s box (west of 35.5 E, south of 1.5 N): {int((hit & (cx < 35.5) & (cy < 1.5)).sum())}'
          f' | patches centred there in all: {int(((cx < 35.5) & (cy < 1.5)).sum())} of 1000')


def against(name, v, c):
    return f'{v:.2f}, random as far on the same side: {int((c >= v).sum()) if v >= 1 else int((c <= v).sum())} of 1000'


for name, (a, b) in list(WM.items()) + list(SH.items()) + list(RE.items())[:1] + list(CM.items()):
    c = CTRL.get(name, CTRL['city'])
    print(f'{name}: FLASHMAP {against(name, ratio(FL, a, b), c[0])} | WGLC {against(name, ratio(WG, a, b), c[1])}')
    if name + ' moved' in CTRL:
        c = CTRL[name + ' moved']
        print(f'{name}, against its own shape moved: FLASHMAP {against(name, ratio(FL, a, b), c[0])} | WGLC {against(name, ratio(WG, a, b), c[1])}')

kel = keb & water
print(f'\ncells inside Kenya\'s border whose centre is on a lake: {int(kel.sum())} of {int(keb.sum())} | FLASHMAP {FL[:, kel].sum() / 7 / KM2[kel].sum():.2f} per km2 a year,'
      f' WGLC {WG[:, kel].sum() / 7 / KM2[kel].sum():.3f} | Kenya\'s land cells ({int(ke.sum())}): FLASHMAP {FL[:, ke].sum() / 7 / KM2[ke].sum():.2f}, WGLC {WG[:, ke].sum() / 7 / KM2[ke].sum():.3f}')
ky = Y[keb]
print(f'cell size: {111.19 * .25:.1f} km north-south; east-west {111.19 * .25 * np.cos(np.radians(np.abs(ky).max())):.1f} km at the far north or south and {111.19 * .25:.1f} km at the equator')
