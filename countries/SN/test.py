"""Senegal: does ground lightning follow the step from the dry north to the wet south, is the Atlantic coast different from the
inland and from the sea just offshore, is the Casamance different from the rest of Senegal, and do Dakar and Touba get a
different amount of lightning from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); used only to see whether a second network finds the same
The data is a count per day and cell of about 28 km (0.25 degrees: 27.8 km north-south, 26.6 to 27.2 km east-west in
Senegal), so masts cannot be tested. Things 30 km wide or more can. All splits below were chosen before the test was run
(after the map had been drawn and looked at).
1. North to south: strokes per km2 in bands of one degree of latitude, Senegalese cells only, and the change per degree (from a
   straight line fitted to the logarithm of the density against latitude). Then a control that decides whether the change is
   with latitude: at 1,000 random places in Senegal, a circle of 25 km against the same circle moved 100 km north, south,
   east and west.
2. The Atlantic coast, in bands of latitude (12.25-13.75 N, the Casamance coast; 13.75-14.75 N, the Saloum delta, the Petite
   Cote and Dakar; 14.75-16.25 N, the Grande Cote up to Saint-Louis) and as a whole (12.25-16.25 N). "Coastal" land cells are
   Senegalese cells whose centre is at most 30 km from the centre of a sea cell; "inland" cells are Senegalese cells 60 to 160 km
   from the sea; "offshore" cells are sea cells at most 30 km from a Senegalese cell. Two comparisons: coastal against inland,
   and offshore against coastal. Control, made-up coasts: the same two sets of cells moved east, whole cells at a time, by every
   distance that puts all of them on land, and up or down by at most two cells (half a degree), so that a made-up coast is a
   line on land at the same latitude (it may be in Senegal, The Gambia, Mauritania, Mali, Guinea or Guinea-Bissau). If the real
   coast differs from the inland (or the sea from the land) no more than a made-up coast on land does, the coast shows nothing.
3. The Casamance: Senegalese cells south of 13.1 N and west of 13.8 W (straight lines drawn by hand: The Gambia ends at about
   13.8 W). Against (a) Senegalese cells at the same latitudes further east (south of 13.1 N, east of 13.8 W) and (b) Senegal
   north of The Gambia (Senegalese cells north of 13.8 N). Control: the same pairs moved east as made-up coasts are (above).
4. Dakar and Touba: the land cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
   Controls: the same at 1,000 random places in Senegal and at 1,000 within half a degree of the city's latitude; for Dakar,
   which sits at the tip of the Cap-Vert peninsula, also at 1,000 on the coast (the place's nearest sea cell within 30 km).
The Gambia is a separate country in the project's borders; its cells are land but not Senegalese. Land here may be in a
neighbouring country but never sea (a cell whose centre is inside no country's border). Sea cells are never land. "Times the
cells around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from resampling
the seven years 2,000 times; it covers the difference between years only. Random places are drawn evenly by area. Natural
Earth's lakes (1:10 million) hold no lake in Senegal, so no lake is tested."""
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
BOX = -19.5, 10.5, -8.0, 18.5   # wider than fetch.py's box, so that the land 160 km around every place, the sea and room for made-up coasts are read
RNG = np.random.default_rng(1)
DAKAR = 14.69, -17.44
TOUBA = 14.86, -15.88

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days]); mo = np.array([d.month for d in days])
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]
FL = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)                       # strokes per year and cell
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
sea = ~land
sn = inside(BORDERS['SN']['rings'])
RINGS = [Path(p) for p in BORDERS['SN']['rings']]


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
    """A random point in Senegal, drawn evenly by area; with lat_band (lo, hi) only within those latitudes."""
    lo_, hi_ = lat_band or (12.3, 16.7)
    c0 = np.cos(np.radians(max(lo_, 12.3)))
    while True:
        x, y = RNG.uniform(-17.6, -11.3), RNG.uniform(lo_, hi_)
        if RNG.uniform() <= np.cos(np.radians(y)) / c0 and any(p.contains_point((x, y)) for p in RINGS):
            return y, x


def pct(r):
    return np.round(np.percentile(r, [2.5, 5, 25, 50, 75, 95, 97.5]), 2)


def where(t, r):
    k = int((r >= round(t, 2) - 1e-9).sum()) if t >= 1 else int((r <= round(t, 2) + 1e-9).sum())
    return f'{"at or above" if t >= 1 else "at or below"} {t:.2f}: {k} of {len(r)}'


HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times the cells around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'

# 1. North to south, Senegalese cells by band of latitude (cell centre).
print('1. NORTH TO SOUTH, Senegalese cells in bands of one degree of latitude')
print('| Band | Cells | FLASHMAP per km2 a year | range of the years (lowest-highest) | strokes per cell a year (middle cell) | WGLC per km2 a year | WGLC strokes per cell a year (middle cell) | WGLC share |\n|---|---|---|---|---|---|---|---|')
for a in range(12, 17):
    m = sn & (Y >= a) & (Y < a + 1)
    if not m.any():
        continue
    k = KM2[m].sum()
    f, g = FL[:, m].sum() / 7 / k, WG[:, m].sum() / 7 / k
    fy = FL[:, m].sum(1) / k
    print(f'| {a}-{a + 1} N | {int(m.sum())} | {f:.3f} | {fy.min():.2f}-{fy.max():.2f} | {np.median(FL[:, m].sum(0) / 7):.0f} | {g:.4f} | {np.median(WG[:, m].sum(0) / 7):.1f} | {g / f:.3f} |')
sb, nb = sn & (Y < 13), sn & (Y >= 16)
print('north of 16 N as a share of south of 13 N, FLASHMAP:', round(ratio(FL, nb, sb), 4), '| WGLC:', round(ratio(WG, nb, sb), 4),
      '| by year, FLASHMAP:', np.round((FL[:, nb].sum(1) / KM2[nb].sum()) / (FL[:, sb].sum(1) / KM2[sb].sum()), 3),
      '| WGLC:', np.round((WG[:, nb].sum(1) / KM2[nb].sum()) / (WG[:, sb].sum(1) / KM2[sb].sum()), 3))
cc = sn & (FL.sum(0) > 0) & (WG.sum(0) > 0)
lf, lg = np.log10(FL.sum(0)[cc] / 7 / KM2[cc]), np.log10(WG.sum(0)[cc] / 7 / KM2[cc])
print('over the Senegalese cells, correlation of log10 strokes per km2 a year with latitude, FLASHMAP:', round(float(np.corrcoef(lf, Y[cc])[0, 1]), 2),
      '| WGLC:', round(float(np.corrcoef(lg, Y[cc])[0, 1]), 2),
      '| with longitude, FLASHMAP:', round(float(np.corrcoef(lf, X[cc])[0, 1]), 2), '| WGLC:', round(float(np.corrcoef(lg, X[cc])[0, 1]), 2))
for lab, l in (('FLASHMAP', lf), ('WGLC', lg)):
    for a, b in ((12, 17), (12, 14.5), (14.5, 17)):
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
print('\ncontrol: 1,000 random places in Senegal, a circle of 25 km moved 100 km, over the circle at the place. Percentiles 2.5, 5, 25, 50, 75, 95, 97.5:')
for k in out:
    r, rw = np.array(out[k]), np.array(outw[k])
    print(f'  moved {k}: FLASHMAP {pct(r)} | share above 1: {np.mean(r > 1):.3f} || WGLC {pct(rw)} | share above 1: {np.mean(rw > 1):.3f}')

# 2. The Atlantic coast.
dsea, dland = dist_to(sea), dist_to(sn)
coastal = sn & (dsea <= 30)
inland = sn & (dsea > 60) & (dsea <= 160)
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
    """Every shift of the pair (a, b) east by whole cells and up or down by at most two cells that puts all their cells on land:
    ratio(a, b) for each grid."""
    res = {k: [] for k in grids}
    for di in range(-2, 3):
        for dj in range(1, X.shape[1]):
            A, B = shifted(a, di, dj), shifted(b, di, dj)
            if A is None or B is None:
                continue
            if not (land[A].all() and land[B].all()):
                continue
            if any(g[:, B].sum() == 0 for g in grids.values()):
                continue
            for k, g in grids.items():
                res[k].append(ratio(g, A, B))
    return {k: np.array(v) for k, v in res.items()}


def report_made_up(label, what, a, b, t, tw):
    r = made_up(a, b, {'f': FL, 'w': WG})
    print(f'  {label}: {len(r["f"])} made-up positions | FLASHMAP {pct(r["f"])} | {what}, made-up positions {where(t, r["f"])}')
    print(f'      WGLC {pct(r["w"])} | {what}, made-up positions {where(tw, r["w"])}')


print('\n2. THE ATLANTIC COAST. coastal: Senegalese cells at most 30 km from a sea cell; inland: 60-160 km; offshore: sea cells at most 30 km from Senegal')
print(HEAD)
coast_res = []
for a, b in ((12.25, 13.75), (13.75, 14.75), (14.75, 16.25), (12.25, 16.25)):
    band = (Y >= a) & (Y < b)
    c, i_, o = coastal & band, inland & band, offshore & band
    t1 = test(f'{a}-{b} N, coastal over inland', c, i_)
    t1w = test(f'{a}-{b} N, coastal over inland (WGLC)', c, i_, WG)
    t2 = test(f'{a}-{b} N, offshore over coastal', o, c)
    t2w = test(f'{a}-{b} N, offshore over coastal (WGLC)', o, c, WG)
    coast_res.append(((a, b), c, i_, o, t1, t1w, t2, t2w))
print('\ncontrol, made-up coasts: the same cells moved east onto land (and up to half a degree north or south). Percentiles 2.5, 5, 25, 50, 75, 95, 97.5')
for (a, b), c, i_, o, t1, t1w, t2, t2w in coast_res:
    report_made_up(f'{a}-{b} N, coastal over inland', 'the coast', c, i_, t1, t1w)
    report_made_up(f'{a}-{b} N, offshore over coastal', 'the sea', o, c, t2, t2w)

# 3. The Casamance, outlined by two straight lines.
cas = sn & (Y < 13.1) & (X < -13.8)
east = sn & (Y < 13.1) & (X >= -13.8)
north = sn & (Y >= 13.8)
print('\n3. THE CASAMANCE (Senegalese cells south of 13.1 N, west of 13.8 W): cells', int(cas.sum()), '| area, km2:', round(float(KM2[cas].sum())),
      '| of them at most 30 km from the sea:', int((cas & coastal).sum()), '| cells further east at the same latitudes:', int(east.sum()), '| Senegalese cells north of 13.8 N:', int(north.sum()))
print(HEAD)
tc = {'east': test('Casamance over the south-east (same latitudes, east of 13.8 W)', cas, east), 'weast': test('the same (WGLC)', cas, east, WG),
      'north': test('Casamance over Senegal north of The Gambia (north of 13.8 N)', cas, north), 'wnorth': test('the same (WGLC)', cas, north, WG)}
print('\ncontrol, the same pairs moved east onto land (and up to half a degree north or south). Percentiles 2.5, 5, 25, 50, 75, 95, 97.5')
report_made_up('Casamance over the south-east', 'the Casamance', cas, east, tc['east'], tc['weast'])
report_made_up('Casamance over the north', 'the Casamance', cas, north, tc['north'], tc['wnorth'])

# 4. Dakar and Touba.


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


for name, (cy_, cx_), coast_too in (('Dakar', DAKAR, True), ('Touba', TOUBA, False)):
    print(f'\n4. {name.upper()}\n' + HEAD)
    a, b = near(cy_, cx_, 25) & land, near(cy_, cx_, 150) & ~near(cy_, cx_, 50) & land
    print(f'cells within 25 km: {int(a.sum())} land, {int((near(cy_, cx_, 25) & sea).sum())} sea | nearest land cell centre: {np.hypot((Y[land] - cy_) * 111.19, (X[land] - cx_) * 111.19 * np.cos(np.radians(cy_))).min():.1f} km'
          f' | cells 50-150 km away: {int(b.sum())} land, of them in Senegal {int((b & sn).sum())}; sea cells 50-150 km away, not used: {int((near(cy_, cx_, 150) & ~near(cy_, cx_, 50) & sea).sum())}')
    if not a.any():
        print(f'{name}: no land cell has its centre within 25 km, so the city test cannot be run.')
        continue
    tn = test(name, a, b)
    tnw = test(f'{name} (WGLC)', a, b, WG)
    runs = [('1,000 random places in Senegal', None, False),
            (f'1,000 random places within half a degree of {name}\'s latitude', (cy_ - .5, cy_ + .5), False)]
    if coast_too:
        runs.append(('1,000 random places on the coast (a sea cell centre within 30 km)', None, True))
    for label, band, coast in runs:
        r, rw = control_city(band, coast)
        print(f'control, {label}: FLASHMAP {pct(r)} | {name}, random places {where(tn, r)}')
        print(f'    WGLC {pct(rw)} | {name}, random places {where(tnw, rw)}')

# FOLLOW-UP, added after the run above showed that no land cell has its centre within 25 km of Dakar: the Cap-Vert peninsula is
# narrower than a cell. So Dakar's cells are taken as ALL cells whose centre is within 25 km, land or sea, against the land cells
# 50 to 150 km away. Those cells are partly sea, and this grid has less lightning at sea (part 2), so the control decides: the same
# rule (all cells within 25 km, land or sea) at 1,000 random places on the Senegalese coast (a sea cell centre within 25 km).
print('\nFOLLOW-UP. DAKAR, cells within 25 km whether land or sea\n' + HEAD)
a, b = near(*DAKAR, 25), near(*DAKAR, 150) & ~near(*DAKAR, 50) & land
print('cells within 25 km:', int(a.sum()), '| their centres:', [(round(float(y), 3), round(float(x), 3)) for y, x in zip(Y[a], X[a])])
td = test('Dakar, cells within 25 km (land or sea)', a, b)
tdw = test('Dakar, cells within 25 km (land or sea) (WGLC)', a, b, WG)
r, rw, nl = [], [], []
while len(r) < 1000:
    y, x = place()
    a_ = near(y, x, 25)
    if not (a_ & sea).any():
        continue
    b_ = near(y, x, 150) & ~near(y, x, 50) & land
    if b_.any() and FL[:, b_].sum() and WG[:, b_].sum():
        r.append(ratio(FL, a_, b_))
        rw.append(ratio(WG, a_, b_))
        nl.append(int((a_ & land).sum()))
r, rw, nl = np.array(r), np.array(rw), np.array(nl)
print(f'control, 1,000 random places on the coast, the same rule: FLASHMAP {pct(r)} | Dakar, random places {where(td, r)}')
print(f'    WGLC {pct(rw)} | Dakar, random places {where(tdw, rw)}')
# Dakar's cells are all sea by their centres. The same among the random coastal places whose cells within 25 km are all sea too.
q = nl == 0
print(f'of the 1,000 coastal places, {int(q.sum())} have no land cell centre within 25 km, as Dakar.', f'Among them: FLASHMAP {pct(r[q])} | Dakar, {where(td, r[q])}; WGLC {pct(rw[q])} | Dakar, {where(tdw, rw[q])}' if q.sum() >= 20 else 'Too few to give percentiles.')
