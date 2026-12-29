"""Somalia: is the coast darker than the inland, the sea darker than the coast, the south brighter than the north, and do the
biggest towns get a different amount of lightning from what is around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see check.py); everything is run in it too, as a second opinion
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Every split below was chosen before its result was seen (after the map had been looked at).
Somalia here is Somalia inside the project's border, which leaves out Somaliland. Somaliland's cells (somaliland.py, a rough
outline) are neither land nor sea: never the land around anything, never sea.
Coast: Somalia's land cells whose centre is within 50 km of a sea cell's centre, against Somalia's land 50 to 150 km from the
sea; also south and north of 5 N. Its controls are MADE-UP COASTS: the same test moved inland, the land D to D+50 km from the
sea against the land D+50 to D+150 km, for D = 50, 100, 150, 200 and 250 km.
Sea: the sea within 50 km of Somalia's coast, and the sea 50 to 150 km out, each against Somalia's land within 50 km of the
sea. Its control: on land, every step from one 50 km band of distance from the sea to the next one further in (from 50 km
on), both ways; the sea is one such step from the coast, so it should be compared with how much land changes in one step.
The south: Somalia's land south of 4.5 N (the Juba and Shabelle valleys and the land between them; a box drawn by hand with a
straight line of latitude, as in check.py), against the rest of Somalia's land; and, without a control, against the land
north of 8 N.
Towns: the cells whose centre is within 25 km of the town centre, against the land cells 50 to 150 km away. For the three
towns on the coast (Mogadishu, Kismayo, Bosaso) also against only the coast land (Somalia's land within 50 km of the sea)
50 to 150 km away, as the coast is darker than the inland.
"Times what is around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. The controls decide the reading:
- for the towns, the same test on 1,000 random places on Somalia's land (points drawn evenly over it); for the coast-only
  version, 1,000 random places drawn evenly over Somalia's land within 50 km of the sea;
- for the south, 1,000 random round patches of Somalia's land with as many km2 as the south, against the rest of the land.
For each row the control says how many random places are as far from 1 on the same side.
Land means cells whose centre is inside any country's border in the project; sea cells are never land."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import somaliland
import wglc
BOX = 38.75, -4.0, 53.5, 13.5   # wider than fetch.py's box: the land 150 km around every place, and sea 150 km out
RNG = np.random.default_rng(1)
TOWNS = [('Mogadishu', 2.04, 45.34), ('Kismayo', -0.36, 42.55), ('Baidoa', 3.11, 43.65), ('Beledweyne', 4.74, 45.20),
         ('Galkayo', 6.77, 47.43), ('Garowe', 8.40, 48.48), ('Bosaso', 11.28, 49.18)]   # typed in by hand
COASTAL = ('Mogadishu', 'Kismayo', 'Bosaso')

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
FL = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
del n
lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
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


land = np.any([inside(b['rings']) for c, b in BORDERS.items() if c != 'XS'], axis=0)
sl = inside([somaliland.ring()]) & ~land
sea = ~land & ~sl
so = inside(BORDERS['SO']['rings'])
print('cells in the box:', X.size, '| land:', int(land.sum()), '| sea:', int(sea.sum()), '| Somaliland (neither):', int(sl.sum()), '| Somalia:', int(so.sum()))


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


dsea = np.full(X.shape, 1e9)
for y, x in zip(Y[sea], X[sea]):
    dsea = np.minimum(dsea, np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))))


def ratio(G, a, b):
    return (G[:, a].sum() / KM2[a].sum()) / (G[:, b].sum() / KM2[b].sum())


def test(name, a, b, G=FL):
    if not a.any() or not b.any():
        print(f'| {name} | {int(a.sum())} | - | {int(b.sum())} | - | - | - | - |')
        return
    A, B = G[:, a].sum(1), G[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)


band = lambda lo, hi: so & (dsea > lo) & (dsea <= hi)
coast = band(0, 50)
CO = {'Coast: Somalia\'s land within 50 km of the sea, against 50-150 km': (coast, band(50, 150)),
      'Coast, south of 5 N': (coast & (Y < 5), band(50, 150) & (Y < 5)),
      'Coast, north of 5 N': (coast & (Y >= 5), band(50, 150) & (Y >= 5))}
for D in (50, 100, 150, 200, 250):
    CO[f'Made-up coast {D} km inland: land {D}-{D + 50} km from the sea, against {D + 50}-{D + 150} km'] = (band(D, D + 50), band(D + 50, D + 150))
offshore1 = sea & within(coast, 50)
offshore2 = sea & within(coast, 150) & ~offshore1
SE = {'Sea within 50 km of Somalia\'s coast, against Somalia\'s land within 50 km of the sea': (offshore1, coast),
      'Sea 50-150 km out, against the same coast land': (offshore2, coast),
      'Sea within 50 km, south of 5 N, against the coast land south of 5 N': (offshore1 & (Y < 5), coast & (Y < 5)),
      'Sea within 50 km, north of 5 N, against the coast land north of 5 N': (offshore1 & (Y >= 5), coast & (Y >= 5))}
south = so & (Y < 4.5)
RE = {'The south (south of 4.5 N), against the rest of Somalia\'s land': (south, so & ~south),
      'The south, against the land north of 8 N (no control)': (south, so & (Y >= 8))}
CM = {}
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for name, y, x in TOWNS:
    CM[name] = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    ca |= CM[name][0]
    cb |= CM[name][1]
CM['All seven towns together'] = ca, cb & ~ca
CC = {}
for name, y, x in TOWNS:
    if name in COASTAL:
        CC[name + ', against coast land only'] = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & coast

HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times what is around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
ALL = list(CO.items()) + list(SE.items()) + list(RE.items()) + list(CM.items()) + list(CC.items())
for label, G in (('FLASHMAP, ground strokes 2019-2025', FL), ('WGLC (WWLLN network), strokes 2019-2025, same cells', WG)):
    print(f'\n{label}\n' + HEAD)
    for name, (a, b) in ALL:
        test(name, a, b, G)

print('\nSomalia\'s land, and the sea off it, by distance from the sea, strokes per km2 a year:')
print(f'sea 50-150 km out: {int(offshore2.sum())} cells | FLASHMAP {FL[:, offshore2].sum() / 7 / KM2[offshore2].sum():.3f} | WGLC {WG[:, offshore2].sum() / 7 / KM2[offshore2].sum():.4f}')
print(f'sea within 50 km: {int(offshore1.sum())} cells | FLASHMAP {FL[:, offshore1].sum() / 7 / KM2[offshore1].sum():.3f} | WGLC {WG[:, offshore1].sum() / 7 / KM2[offshore1].sum():.4f}')
BANDS = [(0, 50), (50, 100), (100, 150), (150, 200), (200, 250), (250, 300), (300, 350), (350, 500)]
per = {}
for lo, hi in BANDS:
    m = band(lo, hi)
    per[lo] = (FL[:, m].sum() / 7 / KM2[m].sum(), WG[:, m].sum() / 7 / KM2[m].sum())
    s5 = lambda G, k: f'{G[:, k].sum() / 7 / KM2[k].sum():.2f}' if k.any() else 'no cell'
    print(f'land {lo}-{hi} km: {int(m.sum())} cells | FLASHMAP {per[lo][0]:.3f} | WGLC {per[lo][1]:.4f} | south of 5 N: FLASHMAP {s5(FL, m & (Y < 5))}, north of 5 N: {s5(FL, m & (Y >= 5))}')
# Control for the sea: how much does land change from one 50 km band to the next, from 50 km inland on?
steps = [(per[a][k] / per[b][k]) for k in (0, 1) for a, b in ((50, 100), (100, 150), (150, 200), (200, 250), (250, 300))]
fs, ws = np.array(steps[:5]), np.array(steps[5:])
print('steps between neighbouring 50 km bands on land, from 50 km on (outer band over the next band in), FLASHMAP:', np.round(fs, 2), '| WGLC:', np.round(ws, 2))
print('the same as far from 1 either way (the larger of x and 1/x): FLASHMAP largest', round(float(np.max(np.maximum(fs, 1 / fs))), 2), '| WGLC largest', round(float(np.max(np.maximum(ws, 1 / ws))), 2))

# Controls.
paths = [Path(r) for r in BORDERS['SO']['rings']]
xs, ys = np.vstack(BORDERS['SO']['rings']).T


def points():
    """A point drawn evenly over Somalia inside the project's border."""
    while True:
        x, y = RNG.uniform(xs.min(), xs.max()), RNG.uniform(ys.min(), ys.max())
        if any(r.contains_point((x, y)) for r in paths):
            return y, x


def coast_points():
    """A point drawn evenly over Somalia's land within 50 km of the sea (the point falls in a coast cell)."""
    while True:
        y, x = points()
        i, j = int((y - S[0]) / .25), int((x - W[0]) / .25)
        if coast[i, j]:
            return y, x


def control(make, where=points):
    out = []
    while len(out) < 1000:
        y, x = where()
        a, b = make(y, x)
        if a.any() and b.any():
            out.append((ratio(FL, a, b), ratio(WG, a, b)))
    return np.array(out).T


P = [2.5, 5, 50, 95, 97.5]
CTRL = {}
CTRL['town'] = control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land))
print('\ntown control, 1,000 random places in Somalia: percentiles 2.5, 5, 50, 95, 97.5 of "times what is around": FLASHMAP',
      np.round(np.percentile(CTRL['town'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['town'][1], P), 2))
CTRL['coast town'] = control(lambda y, x: (near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & coast), coast_points)
print('coast-town control, 1,000 random places on Somalia\'s land within 50 km of the sea, against coast land 50-150 km away: FLASHMAP',
      np.round(np.percentile(CTRL['coast town'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['coast town'][1], P), 2))
km = np.sqrt(KM2[south].sum() / np.pi)
CTRL['south'] = control(lambda y, x: (near(y, x, km) & so, so & ~near(y, x, km)))
print(f'control for the south: 1,000 random round patches of Somalia of radius {km:.0f} km, against the rest of Somalia: percentiles 2.5, 5, 50, 95, 97.5: FLASHMAP',
      np.round(np.percentile(CTRL['south'][0], P), 2), '| WGLC', np.round(np.percentile(CTRL['south'][1], P), 2))


def against(v, c):
    return f'{v:.2f}, random as far on the same side: {int((c >= v).sum()) if v >= 1 else int((c <= v).sum())} of 1000'


for name, (a, b) in list(RE.items())[:1] + list(CM.items()) + list(CC.items()):
    c = CTRL['south'] if name in RE else CTRL['coast town'] if name in CC else CTRL['town']
    print(f'{name}: FLASHMAP {against(ratio(FL, a, b), c[0])} | WGLC {against(ratio(WG, a, b), c[1])}')
print(f'\ncell size: {111.19 * .25:.1f} km north-south; east-west {111.19 * .25 * np.cos(np.radians(12)):.1f} km at 12 N and {111.19 * .25:.1f} km at the equator')
