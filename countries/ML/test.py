"""Mali: does ground lightning follow the step from the Sahara in the north to the wet south, and do the Inner Niger Delta and
Bamako get a different amount of lightning from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); used only to see whether a second network finds the same
The data is a count per day and cell of about 28 km (0.25 degrees: 27.8 km north-south, 25.2 to 27.3 km east-west in Mali),
so masts cannot be tested. Things 30 km wide or more can.
1. North to south: strokes per km2 in bands of one degree of latitude, Malian cells only. Then a control that decides whether
   the change is with latitude: at 1,000 random places in Mali, a circle of 25 km against the same circle moved 100 km north,
   south, east and west. If lightning changes with latitude and not with longitude, north and south differ and east and west
   do not.
2. The Inner Niger Delta, the floodplain of the Niger between Ke-Macina and Timbuktu. Natural Earth (1:10 million) holds only one
   lake in it, Lake Debo (about 30 km), so the Delta is OUTLINED BY HAND as a polygon of seven corners (DELTA below), typed in
   from a general map of the Delta; it is not drawn from flood data. Its cells (centre inside the polygon) against the land cells
   30 to 130 km from them. Controls: the same patch of cells moved to 1,000 random places in Mali, and to 1,000 random places at
   the Delta's latitude (its middle within half a degree of the Delta's middle), because lightning changes so much with latitude.
   The Delta floods from about September to December, so the test is also run on June-August and on September-November.
3. Bamako: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away. Controls: the
   same on 1,000 random places in Mali, and on 1,000 random places in Mali within half a degree of Bamako's latitude.
Land here may be in a neighbouring country but never sea (a cell whose centre is inside no country's border).
"Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. Random places are drawn evenly by area."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
np.set_printoptions(linewidth=250)
BOX = -15.0, 7.5, 7.0, 27.75   # wider than fetch.py's box, so that the land 150 km around every place in Mali is read
RNG = np.random.default_rng(1)
BAMAKO = 12.65, -8.0
# The Inner Niger Delta, outlined by hand (lon, lat): from south of Ke-Macina along the floodplain to south of Timbuktu.
DELTA = [(-5.4, 13.9), (-4.5, 13.9), (-3.5, 15.0), (-3.0, 16.4), (-3.8, 16.6), (-4.6, 15.8), (-5.5, 14.6)]

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days]); mo = np.array([d.month for d in days])
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]
FL = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)                       # strokes per year and cell
JJA = np.array([n[(yr == y) & (mo >= 6) & (mo <= 8)].sum(0) for y in range(2019, 2026)], float)
SON = np.array([n[(yr == y) & (mo >= 9) & (mo <= 11)].sum(0) for y in range(2019, 2026)], float)
lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
first = months[0][0]
Wm = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))[2019 - first:2026 - first]   # year x month x cell
WG = Wm.sum(1)


def inside(rings, pts=PTS):
    m = np.zeros(len(pts), bool)
    for r in rings:
        m |= Path(r).contains_points(pts)
    return m.reshape(X.shape) if pts is PTS else m


ALL = [r for b in BORDERS.values() for r in b['rings'] if (lambda a: a[:, 0].max() > BOX[0] and a[:, 0].min() < BOX[2]
       and a[:, 1].max() > BOX[1] and a[:, 1].min() < BOX[3])(np.array(r))]
land = inside(ALL)
ml = inside(BORDERS['ML']['rings'])
RINGS = [Path(p) for p in BORDERS['ML']['rings']]


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, a, b):
    """Cells whose centre is more than a and at most b km from the centre of a cell in mask."""
    my, mx = Y[mask], X[mask]
    dist = np.array([np.hypot((my - y) * 111.19, (mx - x) * 111.19 * np.cos(np.radians(y))).min() for x, y in PTS]).reshape(X.shape)
    return (dist > a) & (dist <= b)


def ratio(g, a, b):
    return (g[:, a].sum() / KM2[a].sum()) / (g[:, b].sum() / KM2[b].sum())


def test(name, a, b, g=FL):
    A, B = g[:, a].sum(1), g[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / np.maximum(pick @ B / kb, 1e-12), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    t = (A.sum() / ka) / (B.sum() / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.3f} | {b.sum()} | {B.sum() / kb / 7:.3f} | {t:.3f} | {lo:.3f}-{hi:.3f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return t


def place(lat_band=None):
    """A random point in Mali, drawn evenly by area; with lat_band (lo, hi) only within those latitudes."""
    c0 = np.cos(np.radians(10.1))
    while True:
        x, y = RNG.uniform(-12.3, 4.3), RNG.uniform(*(lat_band or (10.1, 25.0)))
        if RNG.uniform() <= np.cos(np.radians(y)) / c0 and any(p.contains_point((x, y)) for p in RINGS):
            return y, x


def pct(r):
    return np.round(np.percentile(r, [2.5, 5, 25, 50, 75, 95, 97.5]), 2)


def where(t, r):
    k = int((r >= round(t, 2) - 1e-9).sum()) if t >= 1 else int((r <= round(t, 2) + 1e-9).sum())
    return f'random places {"at or above" if t >= 1 else "at or below"} {t:.2f}: {k} of {len(r)}'


HEAD = '| Place | Cells | Strokes per km2 a year | Land cells around | Strokes per km2 a year | Times the land around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'

# 1. North to south, Malian cells by band of latitude (cell centre).
print('1. NORTH TO SOUTH, Malian cells in bands of one degree of latitude')
print('| Band | Cells | FLASHMAP per km2 a year | range of the years (lowest-highest) | strokes per cell a year (middle cell) | WGLC per km2 a year | WGLC strokes per cell a year (middle cell) | WGLC share |\n|---|---|---|---|---|---|---|---|')
prev = None
for a in range(10, 25):
    m = ml & (Y >= a) & (Y < a + 1)
    if not m.any():
        continue
    k = KM2[m].sum()
    f, g = FL[:, m].sum() / 7 / k, WG[:, m].sum() / 7 / k
    fy = FL[:, m].sum(1) / k
    print(f'| {a}-{a + 1} N | {int(m.sum())} | {f:.3f} | {fy.min():.2f}-{fy.max():.2f} | {np.median(FL[:, m].sum(0) / 7):.0f} | {g:.4f} | {np.median(WG[:, m].sum(0) / 7):.1f} | {g / f:.3f} |')
sb, nb = ml & (Y < 13), ml & (Y >= 20)
print('north of 20 N as a share of south of 13 N, FLASHMAP:', round(ratio(FL, nb, sb), 4), '| WGLC:', round(ratio(WG, nb, sb), 4),
      '| by year, FLASHMAP:', np.round((FL[:, nb].sum(1) / KM2[nb].sum()) / (FL[:, sb].sum(1) / KM2[sb].sum()), 3),
      '| WGLC:', np.round((WG[:, nb].sum(1) / KM2[nb].sum()) / (WG[:, sb].sum(1) / KM2[sb].sum()), 3))
cc = ml & (FL.sum(0) > 0) & (WG.sum(0) > 0)
dens = FL.sum(0) / 7 / KM2
print('over the Malian cells, correlation of log10 strokes per km2 a year with latitude, FLASHMAP:', round(float(np.corrcoef(np.log10(dens[cc]), Y[cc])[0, 1]), 2),
      '| WGLC:', round(float(np.corrcoef(np.log10(WG.sum(0)[cc] / 7 / KM2[cc]), Y[cc])[0, 1]), 2),
      '| with longitude, FLASHMAP:', round(float(np.corrcoef(np.log10(dens[cc]), X[cc])[0, 1]), 2), '| WGLC:', round(float(np.corrcoef(np.log10(WG.sum(0)[cc] / 7 / KM2[cc]), X[cc])[0, 1]), 2))
# Control: circles of 25 km moved 100 km. Only places where all five circles have land cells.
STEP = 100 / 111.19
out = {k: [] for k in ('north', 'south', 'east', 'west')}
outw = {k: [] for k in out}
while len(out['north']) < 1000:
    y, x = place()
    dx = STEP / np.cos(np.radians(y))
    c = {'here': (y, x), 'north': (y + STEP, x), 'south': (y - STEP, x), 'east': (y, x + dx), 'west': (y, x - dx)}
    m = {k: near(cy, cx, 25) & land for k, (cy, cx) in c.items()}
    if not all(v.any() for v in m.values()) or FL[:, m['here']].sum() == 0 or WG[:, m['here']].sum() == 0:
        continue
    for k in out:
        out[k].append(ratio(FL, m[k], m['here']))
        outw[k].append(ratio(WG, m[k], m['here']))
print('\ncontrol: 1,000 random places in Mali, a circle of 25 km moved 100 km, over the circle at the place. Percentiles 2.5, 5, 25, 50, 75, 95, 97.5:')
for k in out:
    r, rw = np.array(out[k]), np.array(outw[k])
    print(f'  moved {k}: FLASHMAP {pct(r)} | share above 1: {np.mean(r > 1):.3f} || WGLC {pct(rw)} | share above 1: {np.mean(rw > 1):.3f}')

# 2. The Inner Niger Delta.
delta = inside([DELTA]) & land
around = within(delta, 30, 130) & land & ~delta
print('\n2. THE INNER NIGER DELTA (outlined by hand), cells:', int(delta.sum()), '| area, km2:', round(float(KM2[delta].sum())),
      '| its middle:', round(float(Y[delta].mean()), 2), 'N', round(float(X[delta].mean()), 2), 'E | land cells 30-130 km around:', int(around.sum()))
print('of the land around, cells in Mali:', int((around & ml).sum()))
print(HEAD)
got = {}
got['all'] = test('Inner Niger Delta, all months', delta, around)
got['jja'] = test('Inner Niger Delta, June-August (before the flood)', delta, around, JJA)
got['son'] = test('Inner Niger Delta, September-November (the flood)', delta, around, SON)
WJJA, WSON = Wm[:, 5:8].sum(1), Wm[:, 8:11].sum(1)
print('THE SAME IN WGLC')
gw = {'all': test('Inner Niger Delta, all months (WGLC)', delta, around, WG),
      'jja': test('Inner Niger Delta, June-August (WGLC)', delta, around, WJJA),
      'son': test('Inner Niger Delta, September-November (WGLC)', delta, around, WSON)}
print('(Lake Debo, 30 by 35 km, lies inside the Delta outline; it is about one cell, so it is not tested alone.)')
# The patch moved: shift the Delta's cells by whole cells so that its middle lands on a random place.
iy, ix = np.nonzero(delta)
cy, cx = iy.mean(), ix.mean()


def moved(y, x):
    i0, j0 = int(round((y - S[0] - .125) * 4 - cy)), int(round((x - W[0] - .125) * 4 - cx))
    a, b = iy + i0, ix + j0
    if a.min() < 0 or b.min() < 0 or a.max() >= X.shape[0] or b.max() >= X.shape[1]:
        return None
    m = np.zeros(X.shape, bool)
    m[a, b] = True
    if not land[m].all():
        return None
    return m


ring_cache = {}


def control_patch(lat_band=None):
    r = {k: [] for k in ('all', 'jja', 'son', 'wall', 'wjja', 'wson')}
    while len(r['all']) < 1000:
        y, x = place(lat_band)
        m = moved(y, x)
        if m is None:
            continue
        key = m.tobytes()
        b = ring_cache.get(key)
        if b is None:
            b = ring_cache[key] = within(m, 30, 130) & land & ~m
        if not b.any() or FL[:, b].sum() == 0 or WG[:, b].sum() == 0 or SON[:, b].sum() == 0 or WSON[:, b].sum() == 0:
            continue
        for k, g in (('all', FL), ('jja', JJA), ('son', SON), ('wall', WG), ('wjja', WJJA), ('wson', WSON)):
            r[k].append(ratio(g, m, b))
    return {k: np.array(v) for k, v in r.items()}


my = float(Y[delta].mean())
for label, band in (('1,000 random places in Mali', None), (f'1,000 random places in Mali at the Delta\'s latitude ({my - .5:.2f}-{my + .5:.2f} N)', (my - .5, my + .5))):
    r = control_patch(band)
    print(f'\ncontrol, the Delta\'s patch moved to {label}: percentiles 2.5, 5, 25, 50, 75, 95, 97.5 of "times the land around"')
    for k, lab, t in (('all', 'all months', got['all']), ('jja', 'June-August', got['jja']), ('son', 'September-November', got['son']),
                      ('wall', 'WGLC, all months', gw['all']), ('wjja', 'WGLC, June-August', gw['jja']), ('wson', 'WGLC, September-November', gw['son'])):
        print(f'  {lab}: {pct(r[k])} | the Delta, {where(t, r[k])}')

# 3. Bamako.
print('\n3. BAMAKO\n' + HEAD)
a, b = near(*BAMAKO, 25) & land, near(*BAMAKO, 150) & ~near(*BAMAKO, 50) & land
tb = test('Bamako', a, b)
tbw = test('Bamako (WGLC)', a, b, WG)


def control_city(lat_band=None):
    r, rw = [], []
    while len(r) < 1000:
        y, x = place(lat_band)
        a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
        if a.any() and b.any() and FL[:, b].sum() and WG[:, b].sum():
            r.append(ratio(FL, a, b))
            rw.append(ratio(WG, a, b))
    return np.array(r), np.array(rw)


for label, band in (('1,000 random places in Mali', None), (f'1,000 random places in Mali within half a degree of Bamako\'s latitude', (BAMAKO[0] - .5, BAMAKO[0] + .5))):
    r, rw = control_city(band)
    print(f'control, {label}: FLASHMAP {pct(r)} | Bamako, {where(tb, r)}')
    print(f'    WGLC {pct(rw)} | Bamako, {where(tbw, rw)}')
