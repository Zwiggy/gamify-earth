"""Nicaragua: do the two big lakes, the two coasts and the biggest cities get a different amount of lightning from the land around
them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (see wglc.py); everything is run in it
                 too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Cities: the land cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
Lakes: the cells whose centre is on the lake, against the land cells within 100 km.
Coasts: Nicaraguan land cells whose centre is within 50 km of a Pacific sea cell's centre (the Pacific coast) or of a Caribbean
sea cell's centre (the Caribbean coast), each against the Nicaraguan land cells more than 50 km from any sea. A coast cell can be
partly sea, so the coasts are also tested with only the cells whose four corners are inside Nicaragua's border.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. How much a place differs from the land
around it when there is no city or lake is shown by the controls, and they decide the reading:
- for the cities, the same test on 1,000 random places in Nicaragua (points drawn evenly over the country);
- for each lake, the same test on 1,000 round patches of land as large as the lake, centred on random places in Nicaragua.
For each row the control says how many random places are as far from 1 on the same side.
Land means cells whose centre is inside Nicaragua, Honduras, El Salvador or Costa Rica and not on a lake: the land around a
place near the border lies partly in the next country. Sea is every other cell; sea cells are never land. The project's border
of Nicaragua has no holes, so this script takes the lakes from Natural Earth."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = -89.0, 9.25, -82.0, 16.25   # wider than fetch.py's box, so that the land 150 km around every place in Nicaragua is read
RNG = np.random.default_rng(1)
CITIES = [('Managua', 12.13, -86.25), ('León', 12.43, -86.88), ('Bluefields', 12.01, -83.76)]
LAKES = [('Lake Nicaragua (Cocibolca)', 'Lago de Nicaragua'), ('Lake Managua (Xolotlán)', 'Lago de Managua')]   # shown, in Natural Earth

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
    return m.reshape(X.shape) if pts is PTS else m


ni = inside(BORDERS['NI']['rings'])
land = ni.copy()
for c in ('HN', 'SV', 'CR'):
    land |= inside(BORDERS[c]['rings'])
sea = ~land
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
ni &= ~water
# Sea cells on each side. The Pacific lies south-west of the land, the Caribbean east of it; in this box no sea cell of one lies
# near the other, so a line at 84.75 W splits them. A sea cell with land on all four sides would be a gap between two borders.
gap = sea[1:-1, 1:-1] & land[:-2, 1:-1] & land[2:, 1:-1] & land[1:-1, :-2] & land[1:-1, 2:]
print('sea cells with land on all four sides (gaps between borders):', int(gap.sum()), 'at', [(round(float(Y[1:-1, 1:-1][gap][k]), 3), round(float(X[1:-1, 1:-1][gap][k]), 3)) for k in range(int(gap.sum()))])
pacific, caribbean = sea & (X < -84.75), sea & (X >= -84.75)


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
    SETS[name] = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    ca |= SETS[name][0]
    cb |= SETS[name][1]
SETS['All three cities together'] = ca, cb & ~ca
for name, key in LAKES:
    SETS[name] = shape[key], within(shape[key], 100) & land
pc, cc = within(pacific, 50) & ni, within(caribbean, 50) & ni
deep = ni & ~pc & ~cc
whole = np.ones(X.shape, bool)
for dx in (-.125, .125):
    for dy in (-.125, .125):
        whole &= inside(BORDERS['NI']['rings'], np.c_[X.ravel() + dx, Y.ravel() + dy]).reshape(X.shape)
SETS['Pacific coast (land within 50 km of the Pacific)'] = pc, deep
SETS['Caribbean coast (land within 50 km of the Caribbean)'] = cc, deep
SETS['Pacific coast, cells wholly on land'] = pc & whole, deep
SETS['Caribbean coast, cells wholly on land'] = cc & whole, deep
# The north-west Pacific plain is the brightest part of the country (see quality.md). The Pacific coast again, without it.
SETS['Pacific coast south of 12.25 N'] = pc & (Y < 12.25), deep
print('Nicaraguan land cells: Pacific coast', int(pc.sum()), '| Caribbean coast', int(cc.sum()), '| both', int((pc & cc).sum()), '| inland', int(deep.sum()))

HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
for title, G in (('FLASHMAP, ground strokes 2019-2025', FL), ('WGLC (WWLLN network), strokes 2019-2025, same cells', WG)):
    print('\n' + title + '\n' + HEAD)
    for name, (a, b) in SETS.items():
        test(name, a, b, G)

# Controls. The ranges above only cover the difference between years, not how much any place differs from the land around it.
rings = [Path(p) for p in BORDERS['NI']['rings']]


def control(make):
    """1,000 random places in Nicaragua, each turned into (place cells, land around) by make(y, x); places with no land cell
    are skipped and drawn again. Returns the "times the land around" of each place, in FLASHMAP and in WGLC."""
    out = []
    while len(out) < 1000:
        x, y = RNG.uniform(-87.75, -83.0), RNG.uniform(10.5, 15.25)
        if not any(p.contains_point((x, y)) for p in rings):
            continue
        a, b = make(y, x)
        if a.any() and b.any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(out).T


def disc(km):
    def make(y, x):
        a = near(y, x, km) & land
        return a, within(a, 100) & land & ~a
    return make


P = [2.5, 5, 50, 95, 97.5]
CTRL = {'city': control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land))}
print('\ncity control, 1,000 random places in Nicaragua: percentiles 2.5, 5, 50, 95, 97.5 of "times the land around": FLASHMAP',
      np.round(np.percentile(CTRL['city'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['city'][1], P), 2))
for name, key in LAKES:
    km = np.sqrt(KM2[shape[key]].sum() / np.pi)
    CTRL[name] = control(disc(km))
    print(f'lake control for {name}: 1,000 round patches of land, radius {km:.0f} km, centred on random places in Nicaragua: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
          np.round(np.percentile(CTRL[name][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[name][1], P), 2))
for name, (a, b) in SETS.items():
    if 'coast' in name or not a.any():
        continue
    out = []
    for k, G in enumerate((FL, WG)):
        v, c = ratio(G, a, b), CTRL.get(name, CTRL['city'])[k]
        out.append(f'{v:.2f}, random {"patches" if name in dict(LAKES) else "places"} as far on the same side: {int((c >= v).sum()) if v >= 1 else int((c <= v).sum())} of 1000')
    print(f'{name}: FLASHMAP {out[0]} | WGLC {out[1]}')
# Coast control: is the coast strip more different from the inland than any patch of Nicaraguan land as large as the strip?
# 1,000 round patches of land in Nicaragua, of the strip's area, each against the inland cells outside the patch.
for name in ('Pacific coast (land within 50 km of the Pacific)', 'Caribbean coast (land within 50 km of the Caribbean)'):
    a, b = SETS[name]
    km = np.sqrt(KM2[a].sum() / np.pi)
    c = control(lambda y, x: (near(y, x, km) & ni, deep & ~near(y, x, km)))
    out = []
    for k, G in enumerate((FL, WG)):
        v = ratio(G, a, b)
        out.append(f'{v:.2f}, patches as far on the same side: {int((c[k] >= v).sum()) if v >= 1 else int((c[k] <= v).sum())} of 1000, percentiles 2.5, 50, 97.5: {np.round(np.percentile(c[k], [2.5, 50, 97.5]), 2)}')
    print(f'coast control for {name}, round patches of radius {km:.0f} km: FLASHMAP {out[0]} | WGLC {out[1]}')
