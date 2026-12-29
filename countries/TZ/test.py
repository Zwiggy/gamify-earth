"""Tanzania: do the big lakes, the coast, the islands, Kilimanjaro and the biggest cities get a different amount of lightning
from what is around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); everything is run in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Waters: the cells whose centre is on the water, against the land cells within 100 km. Each lake is taken whole, with its parts
in other countries (Lakes Tanganyika and Malawi as in the Zambia and Malawi pull requests, countries/ZM and countries/MW), and
Lake Victoria also with only Tanzania's part (the lake cells inside Tanzania's border) against the land within 100 km of it.
Shore: the land cells whose centre is within 25 km of Lake Victoria's outline, against the land cells 50 to 100 km from it.
Coast: the land cells whose centre is within 50 km of a sea cell's centre, against the land cells 50 to 150 km from the sea.
Its control is the same test moved inland: the land 50 to 100 km from the sea against the land 100 to 200 km from it. If that
shows as much, the contrast is a slow change across the country, not something of the shore.
Islands (Unguja or Zanzibar, Pemba, Mafia): too small for whole cells of their own (one quarter-degree centre on Unguja, none
on the others), so each is tested as a place: the cells whose centre is within 25 km of the middle of the island's outline and
not on the mainland, against the sea cells 50 to 150 km from that middle. These cells are mostly sea.
Kilimanjaro and the cities: the cells whose centre is within 25 km of the summit or the city centre, against the land cells
50 to 150 km away.
"Times what is around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. The controls decide the reading:
- for Kilimanjaro and the cities, the same test on 1,000 random places on Tanzania's land (points drawn evenly over it);
- for each water, the same test on 1,000 random round patches of land with as many km2 as the water, centred on points drawn
  evenly over Tanzania's land;
- for the shore, around 1,000 random round patches of land with as many km2 as Lake Victoria: the land 0 to 25 km outside the
  patch against the land 50 to 100 km outside it. A round patch has far less shore than the lake, so this control is rough;
- for the islands, 1,000 made-up islands: random points at sea about as far from the mainland's cells as the real islands' middles
  are (30 to 80 km from the nearest land cell centre) and not within 50 km of a real island, with the same test.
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
BOX = 28.0, -15.5, 42.5, 2.5   # wider than fetch.py's box: the land 150 km around every place, all of the big lakes, and sea
RNG = np.random.default_rng(1)
CITIES = [('Dar es Salaam', -6.80, 39.28), ('Dodoma', -6.17, 35.74), ('Mwanza', -2.52, 32.90), ('Arusha', -3.37, 36.68),
          ('Mbeya', -8.90, 33.46)]
KILI = ('Kilimanjaro (Kibo summit)', -3.07, 37.35)   # typed in by hand, like the city centres
WATERS = [('Lake Victoria, whole', 'Lake Victoria'), ('Lake Tanganyika, whole', 'Lake Tanganyika'),
          ('Lake Malawi (Nyasa), whole', 'Lake Malawi'), ('Lake Rukwa', 'Lake Rukwa')]   # name shown, name in Natural Earth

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
tzb = inside(BORDERS['TZ']['rings'])
rings = [np.array(r) for r in BORDERS['TZ']['rings']]
main_ring = max(rings, key=len)
tz = tzb & land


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
WM['Lake Victoria, Tanzania\'s part'] = V & tzb, within(V & tzb, 100) & land
SH = {'Shore: land within 25 km of Lake Victoria': (land & (dlake <= 25), land & (dlake > 50) & (dlake <= 100)),
      'Shore, Tanzanian side': (tz & (dlake <= 25), tz & (dlake > 50) & (dlake <= 100))}
CO = {'Coast: Tanzania\'s land within 50 km of the sea, against 50-150 km': (tz & (dsea <= 50), tz & (dsea > 50) & (dsea <= 150)),
      'Coast, north of 7 S': (tz & (dsea <= 50) & (Y > -7), tz & (dsea > 50) & (dsea <= 150) & (Y > -7)),
      'Coast, south of 7 S': (tz & (dsea <= 50) & (Y <= -7), tz & (dsea > 50) & (dsea <= 150) & (Y <= -7)),
      'Coast control: land 50-100 km from the sea, against 100-200 km': (tz & (dsea > 50) & (dsea <= 100), tz & (dsea > 100) & (dsea <= 200)),
      'Sea within 50 km of Tanzania\'s coast, against Tanzania\'s land within 50 km of the sea': (sea & within(tz & (dsea <= 50), 50) & (X < 41.5), tz & (dsea <= 50))}
ISL = {}
isl = inside([r for r in rings if r is not main_ring])     # cells whose centre is on one of the three islands
named = []
for r in rings:
    if r is main_ring:
        continue
    cy, cx = (r[:, 1].min() + r[:, 1].max()) / 2, (r[:, 0].min() + r[:, 0].max()) / 2
    name = 'Unguja (Zanzibar)' if cy < -5.6 and cy > -6.6 else 'Pemba' if cy > -5.6 else 'Mafia'
    named.append((name, cy, cx))
    ISL[name] = near(cy, cx, 25) & (sea | isl), near(cy, cx, 150) & ~near(cy, cx, 50) & sea
    print(f'{name}: middle of the outline {cy:.2f} N {cx:.2f} E | cells within 25 km and not on the mainland {int(ISL[name][0].sum())}'
          f', of them with the centre on the island {int((ISL[name][0] & inside([r])).sum())} | km from the middle to the nearest mainland land cell centre {float(np.min(np.hypot((Y[land & ~isl] - cy) * 111.19, (X[land & ~isl] - cx) * 111.19 * np.cos(np.radians(cy))))):.0f}')
CM = {KILI[0]: (near(KILI[1], KILI[2], 25) & land, near(KILI[1], KILI[2], 150) & ~near(KILI[1], KILI[2], 50) & land)}
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for name, y, x in CITIES:
    CM[name] = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    ca |= CM[name][0]
    cb |= CM[name][1]
CM['All five cities together'] = ca, cb & ~ca

for name, key in WATERS:
    print(f'{name}: cells with their centre on it {int(shape[key].sum())} | of them inside Tanzania\'s border {int((shape[key] & tzb).sum())}')
HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times what is around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
ALL = list(WM.items()) + list(SH.items()) + list(CO.items()) + list(ISL.items()) + list(CM.items())
for label, G in (('FLASHMAP, ground strokes 2019-2025', FL), ('WGLC (WWLLN network), strokes 2019-2025, same cells', WG)):
    print(f'\n{label}\n' + HEAD)
    for name, (a, b) in ALL:
        test(name, a, b, G)

# Controls.
paths = [Path(r) for r in rings]
lakepaths = [Path(q) for k in shape for q in outline[k]]


def points():
    """A point drawn evenly over Tanzania's land: inside the border and not on a lake."""
    while True:
        x, y = RNG.uniform(29.25, 40.5), RNG.uniform(-11.75, -1.0)
        if any(r.contains_point((x, y)) for r in paths) and not any(q.contains_point((x, y)) for q in lakepaths):
            return y, x


def control(make, where=points):
    """1,000 random places, each turned into (place cells, cells around) by make(y, x); places with no cell in either set
    are skipped and drawn again. Returns the "times what is around" of each place, in FLASHMAP and in WGLC."""
    out = []
    while len(out) < 1000:
        a, b = make(*where())
        if a.any() and b.any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(out).T


def disc(km):
    def make(y, x):
        a = near(y, x, km) & land
        return a, within(a, 100) & land & ~a
    return make


def ring(km):
    def make(y, x):
        d = np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y)))
        return land & (d > km) & (d <= km + 25), land & (d > km + 50) & (d <= km + 100)
    return make


def sea_point():
    """A point at sea 30 to 80 km from the nearest land cell centre, not within 50 km of a real island, inside the box."""
    while True:
        x, y = RNG.uniform(38.5, 42.0), RNG.uniform(-11.5, -1.5)
        d = np.min(np.hypot((Y[land & ~isl] - y) * 111.19, (X[land & ~isl] - x) * 111.19 * np.cos(np.radians(y))))
        if 30 <= d <= 80 and not any(p.contains_point((x, y)) for p in paths) and \
                all(np.hypot((y - cy) * 111.19, (x - cx) * 111.19 * np.cos(np.radians(y))) > 50 for _, cy, cx in named):
            return y, x


CTRL = {'city': control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land))}
P = [2.5, 5, 50, 95, 97.5]
print('\ncity control, 1,000 random places on Tanzania\'s land: percentiles 2.5, 5, 50, 95, 97.5 of "times what is around": FLASHMAP',
      np.round(np.percentile(CTRL['city'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['city'][1], P), 2))
for name, (a, _) in WM.items():
    km = np.sqrt(KM2[a].sum() / np.pi)
    CTRL[name] = control(disc(km))
    print(f'water control for {name}: 1,000 random round patches of land, radius {km:.0f} km: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
          np.round(np.percentile(CTRL[name][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[name][1], P), 2))
km = np.sqrt(KM2[V].sum() / np.pi)
CTRL['shore'] = control(ring(km))
print(f'shore control: land 0-25 km outside 1,000 random round patches of radius {km:.0f} km, against 50-100 km outside: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
      np.round(np.percentile(CTRL['shore'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['shore'][1], P), 2))
CTRL['island'] = control(lambda y, x: (near(y, x, 25) & sea, near(y, x, 150) & ~near(y, x, 50) & sea), sea_point)
print('island control, 1,000 made-up islands at sea 30-80 km from land: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
      np.round(np.percentile(CTRL['island'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['island'][1], P), 2))
for name, (a, b) in list(WM.items()) + list(SH.items()) + list(ISL.items()) + list(CM.items()):
    if not a.any():
        continue
    c = CTRL.get(name, CTRL['shore'] if name in SH else CTRL['island'] if name in ISL else CTRL['city'])
    out = []
    for k, G in enumerate((FL, WG)):
        v = ratio(G, a, b)
        out.append(f'{v:.2f}, random as far on the same side: {int((c[k] >= v).sum()) if v >= 1 else int((c[k] <= v).sum())} of 1000')
    print(f'{name}: FLASHMAP {out[0]} | WGLC {out[1]}')

# Tanzania's border takes in its parts of Lakes Victoria and Tanganyika, so the country's map holds lake cells.
tzl = tzb & water
print(f'\ncells inside Tanzania\'s border whose centre is on a lake: {int(tzl.sum())} of {int(tzb.sum())} | FLASHMAP {FL[:, tzl].sum() / 7 / KM2[tzl].sum():.2f} per km2 a year,'
      f' WGLC {WG[:, tzl].sum() / 7 / KM2[tzl].sum():.2f} | Tanzania\'s land cells ({int(tz.sum())}): FLASHMAP {FL[:, tz].sum() / 7 / KM2[tz].sum():.2f}, WGLC {WG[:, tz].sum() / 7 / KM2[tz].sum():.2f}')
print(f'share of all strokes inside Tanzania\'s border that fall on its lake cells: FLASHMAP {FL[:, tzl].sum() / FL[:, tzb].sum():.3f}, WGLC {WG[:, tzl].sum() / WG[:, tzb].sum():.3f}'
      f' | share of the area: {KM2[tzl].sum() / KM2[tzb].sum():.3f}')
ty = Y[tzb]
print(f'cell size: {111.19 * .25:.1f} km north-south; east-west {111.19 * .25 * np.cos(np.radians(ty.max())):.1f} km in the far north and {111.19 * .25 * np.cos(np.radians(ty.min())):.1f} km in the far south')
