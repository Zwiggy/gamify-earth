"""Mauritania: does ground lightning follow the step from the Sahara in the north to the Senegal valley in the south, is the
Atlantic coast different from the inland and from the sea just offshore, and do the Senegal river valley and Nouakchott get a
different amount of lightning from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); used only to see whether a second network finds the same
The data is a count per day and cell of about 28 km (0.25 degrees: 27.8 km north-south, 24.7 to 26.9 km east-west in
Mauritania), so masts cannot be tested. Things 30 km wide or more can. All splits below were chosen before the results were seen.
1. North to south: strokes per km2 in bands of one degree of latitude, Mauritanian cells only, and the change per degree (from a
   straight line fitted to the logarithm of the density against latitude). Then a control that decides whether the change is
   with latitude: at 1,000 random places in Mauritania, a circle of 25 km against the same circle moved 100 km north, south,
   east and west.
2. The Atlantic coast, in bands of latitude (16-18, 18-20, 20-21 N) and as a whole (16-21 N). The coast is where the land ends:
   "coastal" land cells are Mauritanian cells whose centre is at most 30 km from the centre of a sea cell; "inland" cells are
   Mauritanian cells 60 to 160 km from the sea; "offshore" cells are sea cells at most 30 km from a Mauritanian land cell.
   Two comparisons: coastal against inland, and offshore against coastal. Control, made-up coasts: the same two sets of cells
   moved east, whole cells at a time, by every distance that puts all of them on land, and up or down by at most two cells
   (half a degree), so that a made-up coast is a line on land at the same latitude. If the real coast differs from the inland
   (or the sea from the land) no more than a made-up coast on land does, the coast shows nothing.
3. The Senegal river valley: the land cells whose centre is within 20 km of the border with Senegal (which follows the river,
   from its mouth to the Mali border near Bakel), on both banks. Against the land cells 30 to 130 km from them. Controls: the
   same patch of cells moved to 1,000 random places in Mauritania, and to 1,000 random places at the valley's latitude (its
   middle within half a degree of the valley's middle). Also on July-October, the rains, alone.
4. Nouakchott: the land cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
   Controls: the same at 1,000 random places in Mauritania, at 1,000 within half a degree of Nouakchott's latitude, and at
   1,000 on the coast (the place's nearest sea cell within 30 km).
Land here may be in a neighbouring country but never sea (a cell whose centre is inside no country's border). Sea cells are
never land. "Times the land around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %)
comes from resampling the seven years 2,000 times; it covers the difference between years only. Random places are drawn evenly
by area. Natural Earth's lakes (1:10 million) hold no lake in Mauritania, so no lake is tested."""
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
BOX = -19.5, 12.5, -2.25, 29.75   # wider than fetch.py's box, so that the land 160 km around every place and the sea are read
RNG = np.random.default_rng(1)
NOUAKCHOTT = 18.08, -15.98

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days]); mo = np.array([d.month for d in days])
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]
FL = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)                       # strokes per year and cell
RAIN = np.array([n[(yr == y) & (mo >= 7) & (mo <= 10)].sum(0) for y in range(2019, 2026)], float)
lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
first = months[0][0]
Wm = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))[2019 - first:2026 - first]   # year x month x cell
WG = Wm.sum(1)
WRAIN = Wm[:, 6:10].sum(1)


def inside(rings, pts=PTS):
    m = np.zeros(len(pts), bool)
    for r in rings:
        m |= Path(r).contains_points(pts)
    return m.reshape(X.shape) if pts is PTS else m


ALL = [r for b in BORDERS.values() for r in b['rings'] if (lambda a: a[:, 0].max() > BOX[0] and a[:, 0].min() < BOX[2]
       and a[:, 1].max() > BOX[1] and a[:, 1].min() < BOX[3])(np.array(r))]
land = inside(ALL)
sea = ~land
mr = inside(BORDERS['MR']['rings'])
RINGS = [Path(p) for p in BORDERS['MR']['rings']]


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def dist_to(mask):
    """For every cell, the distance in km from its centre to the nearest centre of a cell in mask."""
    my, mx = Y[mask], X[mask]
    return np.array([np.hypot((my - y) * 111.19, (mx - x) * 111.19 * np.cos(np.radians(y))).min() for x, y in PTS]).reshape(X.shape)


def within(mask, a, b):
    """Cells whose centre is more than a and at most b km from the centre of a cell in mask."""
    d = dist_to(mask)
    return (d > a) & (d <= b)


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
    """A random point in Mauritania, drawn evenly by area; with lat_band (lo, hi) only within those latitudes."""
    lo_, hi_ = lat_band or (14.7, 27.3)
    c0 = np.cos(np.radians(max(lo_, 14.7)))
    while True:
        x, y = RNG.uniform(-17.1, -4.8), RNG.uniform(lo_, hi_)
        if RNG.uniform() <= np.cos(np.radians(y)) / c0 and any(p.contains_point((x, y)) for p in RINGS):
            return y, x


def pct(r):
    return np.round(np.percentile(r, [2.5, 5, 25, 50, 75, 95, 97.5]), 2)


def where(t, r):
    k = int((r >= round(t, 2) - 1e-9).sum()) if t >= 1 else int((r <= round(t, 2) + 1e-9).sum())
    return f'{"at or above" if t >= 1 else "at or below"} {t:.2f}: {k} of {len(r)}'


HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times the cells around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'

# 1. North to south, Mauritanian cells by band of latitude (cell centre).
print('1. NORTH TO SOUTH, Mauritanian cells in bands of one degree of latitude')
print('| Band | Cells | FLASHMAP per km2 a year | range of the years (lowest-highest) | strokes per cell a year (middle cell) | WGLC per km2 a year | WGLC strokes per cell a year (middle cell) | WGLC share |\n|---|---|---|---|---|---|---|---|')
for a in range(14, 28):
    m = mr & (Y >= a) & (Y < a + 1)
    if not m.any():
        continue
    k = KM2[m].sum()
    f, g = FL[:, m].sum() / 7 / k, WG[:, m].sum() / 7 / k
    fy = FL[:, m].sum(1) / k
    print(f'| {a}-{a + 1} N | {int(m.sum())} | {f:.3f} | {fy.min():.2f}-{fy.max():.2f} | {np.median(FL[:, m].sum(0) / 7):.0f} | {g:.4f} | {np.median(WG[:, m].sum(0) / 7):.1f} | {g / f:.3f} |')
sb, nb = mr & (Y < 17), mr & (Y >= 22)
print('north of 22 N as a share of south of 17 N, FLASHMAP:', round(ratio(FL, nb, sb), 4), '| WGLC:', round(ratio(WG, nb, sb), 4),
      '| by year, FLASHMAP:', np.round((FL[:, nb].sum(1) / KM2[nb].sum()) / (FL[:, sb].sum(1) / KM2[sb].sum()), 3),
      '| WGLC:', np.round((WG[:, nb].sum(1) / KM2[nb].sum()) / (WG[:, sb].sum(1) / KM2[sb].sum()), 3))
cc = mr & (FL.sum(0) > 0) & (WG.sum(0) > 0)
lf, lg = np.log10(FL.sum(0)[cc] / 7 / KM2[cc]), np.log10(WG.sum(0)[cc] / 7 / KM2[cc])
print('over the Mauritanian cells, correlation of log10 strokes per km2 a year with latitude, FLASHMAP:', round(float(np.corrcoef(lf, Y[cc])[0, 1]), 2),
      '| WGLC:', round(float(np.corrcoef(lg, Y[cc])[0, 1]), 2),
      '| with longitude, FLASHMAP:', round(float(np.corrcoef(lf, X[cc])[0, 1]), 2), '| WGLC:', round(float(np.corrcoef(lg, X[cc])[0, 1]), 2))
for lab, l in (('FLASHMAP', lf), ('WGLC', lg)):
    for a, b in ((14, 28), (14, 20), (20, 28)):
        q = (Y[cc] >= a) & (Y[cc] < b)
        s = np.polyfit(Y[cc][q], l[q], 1)[0]
        print(f'{lab}: density times {10 ** s:.2f} per degree north, cells {a}-{b} N (straight line on log10 of the density)')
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
print('\ncontrol: 1,000 random places in Mauritania, a circle of 25 km moved 100 km, over the circle at the place. Percentiles 2.5, 5, 25, 50, 75, 95, 97.5:')
for k in out:
    r, rw = np.array(out[k]), np.array(outw[k])
    print(f'  moved {k}: FLASHMAP {pct(r)} | share above 1: {np.mean(r > 1):.3f} || WGLC {pct(rw)} | share above 1: {np.mean(rw > 1):.3f}')

# 2. The Atlantic coast.
dsea, dland = dist_to(sea), dist_to(mr)
coastal = mr & (dsea <= 30)
inland = mr & (dsea > 60) & (dsea <= 160)
offshore = sea & (dland <= 30)


def shifted(m, di, dj):
    """mask m moved di cells north and dj cells east; None if it leaves the box."""
    i, j = np.nonzero(m)
    i, j = i + di, j + dj
    if i.min() < 0 or j.min() < 0 or i.max() >= X.shape[0] or j.max() >= X.shape[1]:
        return None
    r = np.zeros(X.shape, bool)
    r[i, j] = True
    return r


def made_up(a, b, grids):
    """Every shift of the pair (a, b) east by whole cells and up or down by at most two cells that puts all their cells on land
    and the middle of a in Mauritania: ratio(a, b) for each grid."""
    res = {k: [] for k in grids}
    for di in range(-2, 3):
        for dj in range(1, X.shape[1]):
            A, B = shifted(a, di, dj), shifted(b, di, dj)
            if A is None or B is None:
                continue
            if not (land[A].all() and land[B].all()):
                continue
            i, j = np.nonzero(A)
            if not mr[int(round(i.mean())), int(round(j.mean()))]:
                continue
            if any(g[:, B].sum() == 0 for g in grids.values()):
                continue
            for k, g in grids.items():
                res[k].append(ratio(g, A, B))
    return {k: np.array(v) for k, v in res.items()}


print('\n2. THE ATLANTIC COAST. coastal: Mauritanian cells at most 30 km from a sea cell; inland: 60-160 km; offshore: sea cells at most 30 km from Mauritania')
print(HEAD)
coast_res = []
for a, b in ((16, 18), (18, 20), (20, 21), (16, 21)):
    band = (Y >= a) & (Y < b)
    c, i_, o = coastal & band, inland & band, offshore & band
    t1 = test(f'{a}-{b} N, coastal over inland', c, i_)
    t1w = test(f'{a}-{b} N, coastal over inland (WGLC)', c, i_, WG)
    t2 = test(f'{a}-{b} N, offshore over coastal', o, c)
    t2w = test(f'{a}-{b} N, offshore over coastal (WGLC)', o, c, WG)
    coast_res.append(((a, b), c, i_, o, t1, t1w, t2, t2w))
print('\ncontrol, made-up coasts: the same cells moved east onto land (and up to half a degree north or south). Percentiles 2.5, 5, 25, 50, 75, 95, 97.5')
for (a, b), c, i_, o, t1, t1w, t2, t2w in coast_res:
    r1 = made_up(c, i_, {'f': FL, 'w': WG})
    r2 = made_up(o, c, {'f': FL, 'w': WG})
    print(f'  {a}-{b} N, coastal over inland: {len(r1["f"])} made-up coasts | FLASHMAP {pct(r1["f"])} | the coast, made-up coasts {where(t1, r1["f"])}')
    print(f'      WGLC {pct(r1["w"])} | the coast, made-up coasts {where(t1w, r1["w"])}')
    print(f'  {a}-{b} N, offshore over coastal: {len(r2["f"])} made-up coasts | FLASHMAP {pct(r2["f"])} | the sea, made-up coasts {where(t2, r2["f"])}')
    print(f'      WGLC {pct(r2["w"])} | the sea, made-up coasts {where(t2w, r2["w"])}')

# 3. The Senegal river valley.
ring = np.array(BORDERS['MR']['rings'][1])
sn = np.vstack([np.array(r) for r in BORDERS['SN']['rings']])
on = np.array([np.hypot(*(sn - p).T).min() < .01 for p in ring])
line = []
for p, q, a_, b_ in zip(ring[:-1], ring[1:], on[:-1], on[1:]):
    if a_ and b_:
        line += [p + (q - p) * t for t in np.linspace(0, 1, 20)]
line = np.array(line)
dl = np.array([np.hypot((line[:, 1] - y) * 111.19, (line[:, 0] - x) * 111.19 * np.cos(np.radians(y))).min() for x, y in PTS]).reshape(X.shape)
valley = land & (dl <= 20)
around = within(valley, 30, 130) & land & ~valley
print('\n3. THE SENEGAL RIVER VALLEY, the border with Senegal from', np.round(line[:, 0].min(), 2), 'to', np.round(line[:, 0].max(), 2), 'E | cells:', int(valley.sum()),
      '(in Mauritania', int((valley & mr).sum()), ') | area, km2:', round(float(KM2[valley].sum())), '| its middle:', round(float(Y[valley].mean()), 2), 'N',
      round(float(X[valley].mean()), 2), 'E | land cells 30-130 km around:', int(around.sum()), '(in Mauritania', int((around & mr).sum()), ')')
print(HEAD)
gv = {'all': test('Senegal valley, all months', valley, around), 'rain': test('Senegal valley, July-October', valley, around, RAIN),
      'wall': test('Senegal valley, all months (WGLC)', valley, around, WG), 'wrain': test('Senegal valley, July-October (WGLC)', valley, around, WRAIN)}
iy, ix = np.nonzero(valley)
cy, cx = iy.mean(), ix.mean()


def moved(y, x):
    i0, j0 = int(round((y - S[0] - .125) * 4 - cy)), int(round((x - W[0] - .125) * 4 - cx))
    m = shifted(valley, i0, j0)
    if m is None or not land[m].all():
        return None
    return m


def control_patch(lat_band=None):
    r = {k: [] for k in gv}
    seen = {}
    while len(r['all']) < 1000:
        y, x = place(lat_band)
        m = moved(y, x)
        if m is None:
            continue
        key = m.tobytes()
        b = seen.get(key)
        if b is None:
            b = seen[key] = within(m, 30, 130) & land & ~m
        if not b.any() or any(g[:, b].sum() == 0 for g in (FL, RAIN, WG, WRAIN)):
            continue
        for k, g in (('all', FL), ('rain', RAIN), ('wall', WG), ('wrain', WRAIN)):
            r[k].append(ratio(g, m, b))
    return {k: np.array(v) for k, v in r.items()}, len(seen)


my = float(Y[valley].mean())
for label, band in (('1,000 random places in Mauritania', None), (f'1,000 random places in Mauritania at the valley\'s latitude ({my - .5:.2f}-{my + .5:.2f} N)', (my - .5, my + .5))):
    r, nd = control_patch(band)
    print(f'\ncontrol, the valley\'s patch moved to {label} ({nd} different positions): percentiles 2.5, 5, 25, 50, 75, 95, 97.5 of "times the land around"')
    for k, lab in (('all', 'all months'), ('rain', 'July-October'), ('wall', 'WGLC, all months'), ('wrain', 'WGLC, July-October')):
        print(f'  {lab}: {pct(r[k])} | the valley, random places {where(gv[k], r[k])}')

# 4. Nouakchott.
print('\n4. NOUAKCHOTT\n' + HEAD)
a, b = near(*NOUAKCHOTT, 25) & land, near(*NOUAKCHOTT, 150) & ~near(*NOUAKCHOTT, 50) & land
print('cells within 25 km:', int(a.sum()), '| of the cells around, in Mauritania:', int((b & mr).sum()))
tn = test('Nouakchott', a, b)
tnw = test('Nouakchott (WGLC)', a, b, WG)


def control_city(lat_band=None, coast=False):
    r, rw = [], []
    while len(r) < 1000:
        y, x = place(lat_band)
        if coast and not (near(y, x, 30) & sea).any():
            continue
        a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
        if a.any() and b.any() and FL[:, b].sum() and WG[:, b].sum():
            r.append(ratio(FL, a, b))
            rw.append(ratio(WG, a, b))
    return np.array(r), np.array(rw)


for label, band, coast in (('1,000 random places in Mauritania', None, False),
                           ('1,000 random places within half a degree of Nouakchott\'s latitude', (NOUAKCHOTT[0] - .5, NOUAKCHOTT[0] + .5), False),
                           ('1,000 random places on the coast (a sea cell centre within 30 km)', None, True)):
    r, rw = control_city(band, coast)
    print(f'control, {label}: FLASHMAP {pct(r)} | Nouakchott, random places {where(tn, r)}')
    print(f'    WGLC {pct(rw)} | Nouakchott, random places {where(tnw, rw)}')
