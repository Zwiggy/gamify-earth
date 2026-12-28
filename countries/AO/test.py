"""Angola: does the coast, north and south, and do the three biggest cities get a different amount of lightning from the land
around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); used only to see whether a second network finds the same
The data is a count per day and cell of about 28 km (0.25 degrees: 27.8 km north-south, 26.5 to 27.7 km east-west in Angola),
so masts cannot be tested. Things 30 km wide or more can. Natural Earth's lakes (1:10 million) hold no lake in this box, so
no water is tested.
Coast: Angolan land cells whose centre is within 50 km of a sea cell's centre, against Angolan land cells further in; then bands
by distance from the sea, each against the Angolan land more than 300 km from the sea; then the same with only the cells whose
four corners are all on land. All of it twice: north of 12 S (Cabinda, Luanda, Kwanza Sul) and south of 12 S (Benguela, Namibe,
whose coast is desert, like Namibia's next door). Sea: a cell whose centre is inside no country's border. Sea cells are never land.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away. Land here may be in
a neighbouring country but never sea.
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. How much a place with no city differs from
the land around it is shown by the controls: the city test on 1,000 random places drawn evenly over Angola, and, for each city,
on 1,000 random places in Angola at about the same distance from the sea (within 50 km of the city's distance). The coast bands
are compared with the controls too: random places near the sea, north and south, against random places far from it."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 10.0, -19.75, 25.75, -2.75   # wider than fetch.py's box, so that the land 150 km around every place in Angola is read
RNG = np.random.default_rng(1)
CITIES = [('Luanda', -8.84, 13.23), ('Huambo', -12.78, 15.74), ('Lubango', -14.92, 13.49)]

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
G = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings, pts=PTS):
    m = np.zeros(len(pts), bool)
    for r in rings:
        m |= Path(r).contains_points(pts)
    return m.reshape(X.shape) if pts is PTS else m


ALL = [r for b in BORDERS.values() for r in b['rings'] if (lambda a: a[:, 0].max() > BOX[0] and a[:, 0].min() < BOX[2]
       and a[:, 1].max() > BOX[1] and a[:, 1].min() < BOX[3])(np.array(r))]
land = inside(ALL)
sea = ~land
ao = inside(BORDERS['AO']['rings'])
sy, sx = Y[sea], X[sea]


def seadist(y, x):
    return np.hypot((sy - y) * 111.19, (sx - x) * 111.19 * np.cos(np.radians(y))).min()


KM = np.array([seadist(y, x) for x, y in PTS]).reshape(X.shape)


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def test(name, a, b, g=G):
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


HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
# The coast. Only Angolan land cells. A cell is "wholly on land" when its four corners are inside some country's border.
whole = np.ones(X.shape, bool)
for dx in (-.125, .125):
    for dy in (-.125, .125):
        whole &= inside(ALL, np.c_[X.ravel() + dx, Y.ravel() + dy]).reshape(X.shape)
COASTS = []
for lab, half in (('north of 12 S', Y > -12), ('south of 12 S', Y <= -12)):
    nl = ao & land & half
    far = nl & (KM > 300)
    COASTS += [(f'{lab}: coast, land within 50 km of the sea, against all land further in', nl & (KM <= 50), nl & (KM > 50)),
               (f'{lab}: coast, 0-50 km, against the next band, 50-100 km', nl & (KM <= 50), nl & (KM > 50) & (KM <= 100))]
    for a, b in ((0, 50), (50, 100), (100, 200), (200, 300)):
        COASTS.append((f'{lab}: band {a}-{b} km from the sea, against land more than 300 km in', nl & (KM > a) & (KM <= b), far))
    COASTS += [(f'{lab}: coast, cells wholly on land, against all land further in', nl & (KM <= 50) & whole, nl & (KM > 50)),
               (f'{lab}: band 0-50 km, cells wholly on land, against land more than 300 km in', nl & (KM <= 50) & whole, far)]
print('THE COAST (FLASHMAP)\n' + HEAD)
for name, a, b in COASTS:
    test(name, a, b)

print('\nCITIES (FLASHMAP)\n' + HEAD)
got = {}
for name, y, x in CITIES:
    got[name] = test(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land)
    print(f'    ({name} is {seadist(y, x):.0f} km from the nearest sea cell centre)')


# Controls: the city test on random places. Points are drawn evenly by area (a point is kept with a chance in proportion to the
# cosine of its latitude).
RINGS = [Path(p) for p in BORDERS['AO']['rings']]


def control(keep):
    c0 = np.cos(np.radians(4.4))
    r = []
    while len(r) < 1000:
        x, y = RNG.uniform(11.7, 24.1), RNG.uniform(-18.05, -4.4)
        if RNG.uniform() > np.cos(np.radians(y)) / c0 or not any(p.contains_point((x, y)) for p in RINGS) or not keep(y, x):
            continue
        a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
        if a.sum() and b.sum():
            r.append((G[:, a].sum() / KM2[a].sum()) / (G[:, b].sum() / KM2[b].sum()))
    return np.array(r)


def show(label, r, names):
    print(f'\ncontrol, {label}: percentiles 2.5, 5, 25, 50, 75, 95, 97.5 of "times the land around":', np.round(np.percentile(r, [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
    for name in names:
        t = got[name]
        k = int((r >= round(t, 2) - 1e-9).sum()) if t >= 1 else int((r <= round(t, 2) + 1e-9).sum())
        print(f'    {name} {t:.2f}: random places {"at or above" if t >= 1 else "at or below"} it: {k} of 1000')


show('1,000 random places in Angola', control(lambda y, x: True), got)
for name, cy, cx in CITIES:
    dc = seadist(cy, cx)
    show(f'1,000 random places in Angola {max(0, dc - 50):.0f}-{dc + 50:.0f} km from the sea (for {name})',
         control(lambda y, x: abs(seadist(y, x) - dc) <= 50), [name])
for label, keep in (('within 50 km of the sea, north of 12 S', lambda y, x: y > -12 and seadist(y, x) <= 50),
                    ('within 50 km of the sea, south of 12 S', lambda y, x: y <= -12 and seadist(y, x) <= 50),
                    ('more than 300 km from the sea', lambda y, x: seadist(y, x) > 300)):
    r = control(keep)
    print(f'\ncontrol, 1,000 random places in Angola {label}: percentiles 2.5, 5, 25, 50, 75, 95, 97.5:', np.round(np.percentile(r, [2.5, 5, 25, 50, 75, 95, 97.5]), 2))

# The same coast and the same places seen by a second network, WGLC (WWLLN): same cells, same years.
lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
Gw = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))[2019 - months[0][0]:2026 - months[0][0]]
print('\nTHE SAME IN WGLC\n' + HEAD)
for name, a, b in COASTS:
    test(name, a, b, Gw)
for name, y, x in CITIES:
    test(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land, Gw)
print('WGLC strokes in seven years: coast 0-50 km north of 12 S', int(Gw[:, ao & land & (Y > -12) & (KM <= 50)].sum()),
      '| south of 12 S', int(Gw[:, ao & land & (Y <= -12) & (KM <= 50)].sum()))
