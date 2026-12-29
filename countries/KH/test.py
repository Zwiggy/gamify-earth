"""Cambodia: do the Tonle Sap, the coast and the biggest cities get a different amount of lightning from the land around them?
Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); everything is run in it too, as a second opinion
The data is a count per day and cell of about 28 km (0.25 degrees: 27 km east-west at Cambodia's latitude, 28 km north-south),
so masts cannot be tested. Things 30 km wide or more can.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
The Tonle Sap: its size changes with the season. Natural Earth's outline is used; the script prints its area. The cells whose
centre is on it are compared with the land cells within 100 km. Because the lake spreads far in the wet season, it is done again
with a larger area: the cells within 25 km of the outline (lake and the land around its shore), against land 50 to 150 km
from the outline.
The coast: land cells in Cambodia whose centre is within 50 km of a sea cell, against land cells in Cambodia 50 to 150 km from
the sea. The same on the Thai and Vietnamese coasts of the same gulf, nearby, as a check: is a coast here different from the
coasts beside it? Then strokes per km2 by distance from the sea, in steps of 25 km, to see a step or a slope.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. The controls decide the reading:
- for the cities, the same test on 1,000 random places in Cambodia (points drawn evenly over the country);
- for the lake, its own shape on the grid moved to 1,000 random places where every cell of it is land (in Cambodia or a
  neighbour) and its first cell is in Cambodia, tested the same way; the larger lake area likewise, against land 25 to 125 km
  from the moved shape;
- for the coast there is no random control: the neighbouring coasts and the second network are the check.
For each row the control says how many random places are as far from 1 on the same side.
Land means cells whose centre is inside Cambodia, Thailand, Laos or Vietnam and not on a lake. Sea means cells whose centre is
inside no country. Sea cells are never land."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 100.5, 8.5, 109.5, 16.5   # wider than fetch.py's box, so that the land 150 km around every place in Cambodia is read
RNG = np.random.default_rng(1)
CITIES = [('Phnom Penh', 11.56, 104.92), ('Siem Reap', 13.36, 103.86), ('Battambang', 13.10, 103.20)]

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


C = {c: inside(BORDERS[c]['rings']) for c in ('KH', 'TH', 'LA', 'VN')}
kh = C['KH']
anyland = np.zeros(X.shape, bool)
for c, b in BORDERS.items():                           # every country that reaches into the box, for the sea
    if any(BOX[0] - 1 < x < BOX[2] + 1 and BOX[1] - 1 < y < BOX[3] + 1 for r in b['rings'] for x, y in r[::5]):
        anyland |= C[c] if c in C else inside(b['rings'])
sea = ~anyland
land = C['KH'] | C['TH'] | C['LA'] | C['VN']
lake = None
for f in json.load(open(sys.argv[2]))['features']:
    if f['properties'].get('name') == 'Tonlé Sap':
        ring = np.array(f['geometry']['coordinates'][0], float)
        lake = inside([ring])
assert lake is not None
land &= ~lake
x_, y_ = (ring[:, 0] - ring[:, 0].mean()) * 111.19 * np.cos(np.radians(ring[:, 1].mean())), ring[:, 1] * 111.19
print(f'Tonle Sap, Natural Earth outline: {abs(.5 * np.sum(x_ * np.roll(y_, -1) - np.roll(x_, -1) * y_)):.0f} km2, '
      f'{ring[:, 0].min():.2f}-{ring[:, 0].max():.2f} E, {ring[:, 1].min():.2f}-{ring[:, 1].max():.2f} N; cells with their centre on it: {int(lake.sum())}')


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def km_to(pts):
    """Distance in km from every cell centre to the nearest of the points (lon, lat)."""
    d = np.full(X.shape, np.inf)
    for x, y in pts:
        d = np.minimum(d, np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(Y))))
    return d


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
        return
    A, B = G[:, a].sum(1), G[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)


SETS = {}
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for name, y, x in CITIES:
    a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    SETS[name] = a, b
    ca |= a
    cb |= b
SETS['All three cities together'] = ca, cb & ~ca
SETS['Tonle Sap (Natural Earth outline)'] = lake, within(lake, 100) & land
edge = km_to(ring[::2])                                 # km from the lake's outline
big = (lake | (edge <= 25)) & (lake | land)
SETS['Tonle Sap and the land within 25 km of its outline'] = big, (edge >= 50) & (edge <= 150) & land
print(f'(the larger lake area: {int(big.sum())} cells, {KM2[big].sum():.0f} km2)')
ds = km_to(np.c_[X[sea], Y[sea]])                       # km from the nearest sea cell centre
COAST = {}
for c, nm in (('KH', 'Cambodia'), ('TH', 'Thailand, south-east (east of 101 E, south of 13.5 N)'), ('VN', 'Vietnam, west coast (west of 105.5 E)')):
    m = C[c] & ~lake
    if c == 'TH':
        m &= (X > 101) & (Y < 13.5)
    if c == 'VN':
        m &= X < 105.5
    COAST[f'Coast of {nm}: land within 50 km of the sea'] = m & (ds <= 50), m & (ds > 50) & (ds <= 150)
SETS.update(COAST)

HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
for lab, G in (('FLASHMAP, ground strokes 2019-2025', FL), ('WGLC (WWLLN network), strokes 2019-2025, same cells', WG)):
    print(f'\n{lab}\n{HEAD}')
    for name, (a, b) in SETS.items():
        test(name, a, b, G)

print('\nStrokes per km2 a year by distance from the sea, land in Cambodia:')
print('| Distance from the sea, km | Cells | FLASHMAP | WGLC | WGLC share |\n|---|---|---|---|---|')
for d0 in range(0, 250, 25):
    m = kh & ~lake & (ds > d0) & (ds <= d0 + 25) if d0 else kh & ~lake & (ds <= 25)
    if m.any():
        print(f'| {d0}-{d0 + 25} | {int(m.sum())} | {FL[:, m].sum() / 7 / KM2[m].sum():.2f} | {WG[:, m].sum() / 7 / KM2[m].sum():.2f} | {WG[:, m].sum() / FL[:, m].sum():.3f} |')

# Controls. The ranges above only cover the difference between years, not how much any place differs from the land around it.
rings = [Path(p) for p in BORDERS['KH']['rings']]


def point():
    while True:
        x, y = RNG.uniform(102.25, 107.75), RNG.uniform(10.25, 14.75)
        if any(p.contains_point((x, y)) for p in rings):
            return y, x


r = []
while len(r) < 1000:
    y, x = point()
    a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    if a.any() and b.any():
        r.append((ratio(FL, a, b), ratio(WG, a, b)))
CITY = np.array(r).T
# The lake's own shape moved: shift its cells by whole cells so that its first cell lands on a random cell of Cambodia, keep the
# move if every moved cell is land, and compare with the land around the moved shape, as for the lake. The same for the larger
# lake area (lake and shore); its land around is taken as the land 25 to 125 km from the moved shape, which is about what 50 to
# 150 km from the lake's outline is for the real one.
def moved(shape, around):
    li, lj = np.nonzero(shape)
    cand = np.argwhere(kh & land)
    r, tries = [], 0
    while len(r) < 1000 and tries < 100000:
        tries += 1
        i0, j0 = cand[RNG.integers(len(cand))]
        i, j = li - li[0] + i0, lj - lj[0] + j0
        if i.min() < 0 or j.min() < 0 or i.max() >= X.shape[0] or j.max() >= X.shape[1] or not land[i, j].all():
            continue
        a = np.zeros(X.shape, bool)
        a[i, j] = True
        b = around(a)
        r.append((ratio(FL, a, b), ratio(WG, a, b)))
    print(f'{len(r)} moves of a shape of {int(shape.sum())} cells kept, out of {tries} tried')
    return np.array(r).T


print()
LAKE = moved(lake, lambda a: within(a, 100) & land & ~a)
BIG = moved(big, lambda a: within(a, 125) & ~within(a, 25) & land)
for lab, c in (('city control, 1,000 random places in Cambodia', CITY), ('lake control, the shape moved', LAKE), ('lake and shore control, the shape moved', BIG)):
    print(f'{lab}: percentiles 2.5, 5, 25, 50, 75, 95, 97.5 of "times the land around": FLASHMAP', np.round(np.percentile(c[0], [2.5, 5, 25, 50, 75, 95, 97.5]), 2),
          '| WGLC', np.round(np.percentile(c[1], [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
CTRL = {'Tonle Sap (Natural Earth outline)': (LAKE, 'lake control'), 'Tonle Sap and the land within 25 km of its outline': (BIG, 'lake and shore control')}
for name in list(SETS)[:6]:
    a, b = SETS[name]
    c, cl = CTRL.get(name, (CITY, 'city control'))
    out = []
    for k, G in enumerate((FL, WG)):
        v = ratio(G, a, b)
        out.append(f'{v:.2f}, random as far on the same side: {int((c[k] >= v).sum()) if v >= 1 else int((c[k] <= v).sum())} of {c.shape[1]}')
    print(f'{name} ({cl}): FLASHMAP {out[0]} | WGLC {out[1]}')
