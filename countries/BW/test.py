"""Botswana: do the Makgadikgadi salt pans, and the biggest towns, get a different amount of lightning from the land around them?
Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson playas.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
  playas.geojson Natural Earth's dry lake beds, 1:10 million (public domain); the Makgadikgadi pans are in it, not in the lakes:
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_playas.geojson
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); everything is run in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Pans: the cells whose centre is on the pan, against the land cells within 100 km. Natural Earth has two Makgadikgadi polygons, the
western one (Ntwetwe) and the eastern one (Sua); each is tested, and the two together. Lake Xau, the only lake inside Botswana in
Natural Earth's lakes, is tried too.
Towns: the cells whose centre is within 25 km of the town centre, against the land cells 50 to 150 km away.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. How much a place differs from the land
around it when there is no town or pan is shown by the controls at the end, and they decide the reading:
- for the towns, the same test on 1,000 random places in Botswana (points drawn evenly over the country);
- for each pan, the same test on 1,000 random round patches of land in Botswana with the same area as the pan's cells.
For each row the control says how many random places are as far from 1 on the same side.
Land means cells whose centre is inside Botswana or a neighbour (South Africa, Namibia, Zimbabwe, Zambia, Angola) and not on a
lake or a dry lake bed: the land around a border town lies partly in the next country. The Okavango delta is in neither Natural
Earth file used here, so it is not tested and its cells count as land."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 17.75, -28.75, 31.25, -15.75   # wider than fetch.py's box, so that the land 150 km around every place in Botswana is read
RNG = np.random.default_rng(1)
TOWNS = [('Gaborone', -24.65, 25.91), ('Francistown', -21.17, 27.51), ('Maun', -19.98, 23.42)]

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
FL = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
del n
lat, lon, months, w, _ = wglc.read(sys.argv[4], box=BOX)
assert abs(lat[0] - S[0] - 1 / 24) < 1e-6 and abs(lon[0] - W[0] - 1 / 24) < 1e-6   # three by three WGLC cells make one cell here
first = months[0][0]
WG = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))[2019 - first:2026 - first]
del w
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]
print(f'a cell is {111.19 * .25:.1f} km north to south; east to west {111.19 * .25 * np.cos(np.radians(17.8)):.1f} km at 17.8 S and {111.19 * .25 * np.cos(np.radians(26.9)):.1f} km at 26.9 S')


def inside(rings):
    m = np.zeros(len(PTS), bool)
    for r in rings:
        m |= Path(r).contains_points(PTS)
    return m.reshape(X.shape)


land = np.zeros(X.shape, bool)
for c in ('BW', 'ZA', 'NA', 'ZW', 'ZM', 'AO'):
    land |= inside(BORDERS[c]['rings'])
bw = inside(BORDERS['BW']['rings'])


def shapes(path):
    out = {}
    for f in json.load(open(path))['features']:
        geo = f['geometry']
        polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
        if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
            for p in polys:   # one key per polygon, named by its west edge, so the two Makgadikgadi pans stay apart
                key = f"{f['properties'].get('name') or 'unnamed'}, from {min(q[0] for q in p[0]):.2f} E"
                out[key] = inside([p[0]])
    return out


lakes, playas = shapes(sys.argv[2]), shapes(sys.argv[3])
print('dry lake beds in the box:', {k: int(v.sum()) for k, v in playas.items()}, '| lakes:', {k: int(v.sum()) for k, v in lakes.items()})
for m in list(lakes.values()) + list(playas.values()):
    land &= ~m
west, east = playas['Makgadikgadi Pans, from 24.87 E'], playas['Makgadikgadi Pans, from 25.80 E']
WATERS = [('Makgadikgadi, western pan (Ntwetwe)', west), ('Makgadikgadi, eastern pan (Sua)', east),
          ('Makgadikgadi, both pans together', west | east), ('Lake Xau', lakes['Lake Xau, from 24.68 E'])]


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
    dig = 2 if G is FL else 3
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.{dig}f} | {b.sum()} | {B.sum() / kb / 7:.{dig}f} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)


HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
TM = {name: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land) for name, y, x in TOWNS}
ca = np.any([a for a, _ in TM.values()], 0)
TM['All three towns together'] = ca, np.any([b for _, b in TM.values()], 0) & ~ca
WM = {name: (L, within(L, 100) & land) for name, L in WATERS}
for label, G in (('FLASHMAP, ground strokes 2019-2025', FL), ('WGLC (WWLLN network), strokes 2019-2025, same cells', WG)):
    print(f'\n{label}\n' + HEAD)
    for name, (a, b) in list(WM.items()) + list(TM.items()):
        test(name, a, b, G)
print('\nFLASHMAP, 2019-2024 only (leaving out 2025, whose end looks short in the source):')
for name, (a, b) in list(WM.items()) + list(TM.items()):
    if a.any():
        print(f'    {name}: {ratio(FL[:6], a, b):.2f}')

# Controls. The ranges above only cover the difference between years, not how much any place differs from the land around it.
rings = [Path(p) for p in BORDERS['BW']['rings']]


def point():
    while True:
        x, y = RNG.uniform(19.75, 29.5), RNG.uniform(-27.0, -17.5)
        if any(p.contains_point((x, y)) for p in rings):
            return y, x


def control(make):
    """1,000 random places in Botswana, each turned into (place cells, land around) by make(y, x); places with no land cell are
    skipped and drawn again. Returns the "times the land around" of each place, in FLASHMAP and in WGLC."""
    out = []
    while len(out) < 1000:
        a, b = make(*point())
        if a.any() and b.any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(out).T


def disc(km):
    def make(y, x):
        a = near(y, x, km) & land
        return a, within(a, 100) & land & ~a
    return make


P = [2.5, 5, 50, 95, 97.5]
CTRL = {'town': control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land))}
print('\ntown control, 1,000 random places in Botswana: percentiles 2.5, 5, 50, 95, 97.5 of "times the land around": FLASHMAP',
      np.round(np.percentile(CTRL['town'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['town'][1], P), 2))
for name, (L, _) in WM.items():                    # the pan test, on random round patches of land as large as the pan's cells
    if L.any():
        km = np.sqrt(KM2[L].sum() / np.pi)
        CTRL[name] = control(disc(km))
        print(f'control for {name}: 1,000 random round patches of land in Botswana, radius {km:.0f} km: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
              np.round(np.percentile(CTRL[name][0], P), 2), '| WGLC', np.round(np.percentile(CTRL[name][1], P), 2))
for name, (a, b) in list(WM.items()) + list(TM.items()):
    if not a.any():
        continue
    out = []
    for k, G in enumerate((FL, WG)):
        v, c = round(ratio(G, a, b), 2), CTRL.get(name, CTRL['town'])[k]
        out.append(f'{v:.2f}, random {"patches" if name in WM else "places"} as far on the same side: {int((c >= v - 1e-9).sum()) if v >= 1 else int((c <= v + 1e-9).sum())} of 1000')
    print(f'{name}: FLASHMAP {out[0]} | WGLC {out[1]}')
