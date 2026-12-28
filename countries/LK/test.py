"""Sri Lanka: does the island get a different amount of lightning from the sea around it? The coast from the inland? The wet
south-west from the dry north and east? And the three biggest towns? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); every test is run again on it, as a second network
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can. Sri Lanka has
only 86 cells of 0.25 degrees with their centre inside it, so every figure rests on few cells.
This reads a much larger box than fetch.py (70 to 92 E, 2 S to 15 N: the sea all round, the south of India and the Maldives),
so that there is sea to compare with and room for made-up islands.
Land is a cell whose centre is inside the project's border of Sri Lanka, India or the Maldives. Sea is a cell whose centre is
outside, and which no border line passes through (so a cell holding a small island is neither).
"Times the area around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. The controls decide the reading:
  1,000 made-up Sri Lankas: the island's own cells moved, as one block, to random places at sea at least 50 km from land,
  against the sea within 100 km of them, as for the real island;
  1,000 made-up small islands: the sea cells within 25 km of a random place at sea at least 50 km from land, against the sea
  cells within 100 km of them (as for Papua New Guinea);
  1,000 random places on Sri Lanka, with the town test. A town is the cells whose centre is within 25 km of its centre and
  is on land, or which the Sri Lankan border passes through (without these Jaffna has no cell: the border is coarse there),
  against the land cells 50 to 150 km away, India's included;
  1,000 random straight lines through Sri Lanka, each cutting it in two parts of 14 cells or more, against the line that
  stands for the edge of the wet zone."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
RNG = np.random.default_rng(1)
BIG = 70.0, -2.0, 92.0, 15.0                                   # west, south, east, north
TOWNS = [('Colombo', 6.93, 79.85), ('Kandy', 7.29, 80.63), ('Jaffna', 9.66, 80.01)]
WET = (80.0, 7.7), (81.0, 5.9)   # cells south-west of the straight line through these two points (lon, lat) stand for the wet zone

S, W, days, n = read(sys.argv[1], box=BIG)
yr = np.array([d.year for d in days]); mo = np.array([d.month for d in days])
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]
FM = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)                        # strokes per year and cell
SEASONS = [('December to February (north-east monsoon)', (12, 1, 2)), ('March and April (first inter-monsoon)', (3, 4)),
           ('May to September (south-west monsoon)', (5, 6, 7, 8, 9)), ('October and November (second inter-monsoon)', (10, 11))]
FMS = {s: np.array([n[(yr == y) & np.isin(mo, m)].sum(0) for y in range(2019, 2026)], float) for s, m in SEASONS}
lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BIG)
Wm = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))[2019 - months[0][0]:2026 - months[0][0]]
WG = Wm.sum(1)
WGS = {s: Wm[:, [k - 1 for k in m]].sum(1) for s, m in SEASONS}
del n, w


def inside(rings, pts=PTS):
    m = np.zeros(len(pts), bool)
    for r in rings:
        m |= Path(r).contains_points(pts)
    return m.reshape(X.shape) if pts is PTS else m


def on_line(rings):
    """Cells a ring's line passes through, found by walking each edge in steps of 0.005 degrees."""
    m = np.zeros(X.shape, bool)
    for r in rings:
        p = np.array(r, float)
        for (x1, y1), (x2, y2) in zip(p, np.roll(p, -1, 0)):
            t = np.linspace(0, 1, int(max(abs(x2 - x1), abs(y2 - y1)) / .005) + 2)
            i = np.floor((y1 + t * (y2 - y1) - S[0]) * 4 + 1e-9).astype(int)
            j = np.floor((x1 + t * (x2 - x1) - W[0]) * 4 + 1e-9).astype(int)
            ok = (i >= 0) & (i < len(S)) & (j >= 0) & (j < len(W))
            m[i[ok], j[ok]] = True
    return m


ALL = [r for c in ('LK', 'IN', 'MV') for r in BORDERS[c]['rings']]
land = inside(ALL)
touched = land | on_line(ALL)
sea = ~touched
lk = inside(BORDERS['LK']['rings'])
town_land = land | on_line(BORDERS['LK']['rings'])     # for the towns: also the mixed cells the Sri Lankan border passes through
main_ring = max(BORDERS['LK']['rings'], key=len)


def disc(km, y):
    """Offsets (di, dj) of the cells whose centre is within km of a cell centre at latitude y."""
    c = np.cos(np.radians(y))
    r = int(km / 27.7) + 2
    return [(a, b) for a in range(-r, r + 1) for b in range(-r, r + 1) if np.hypot(a * 27.8, b * 27.8 * c) <= km]


def grow(mask, km):
    """Every cell within km of a cell in mask (centre to centre)."""
    out = mask.copy()
    ii, jj = np.nonzero(mask)
    if not len(ii):
        return out
    for a, b in disc(km, float(Y[ii, 0].mean())):
        i, j = ii + a, jj + b
        ok = (i >= 0) & (i < len(S)) & (j >= 0) & (j < len(W))
        out[i[ok], j[ok]] = True
    return out


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def ratio(g, a, b):
    return (g[:, a].sum() / KM2[a].sum()) / (g[:, b].sum() / KM2[b].sum())


def test(name, a, b, g=FM):
    if not a.sum() or not b.sum():
        print(f'| {name} | {a.sum()} | - | - | - | - | - | - |', flush=True)
        return None
    A, B = g[:, a].sum(1), g[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    t = (A.sum() / ka) / (B.sum() / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {t:.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)
    return t


coast = lk & grow(~land, 30)              # Sri Lankan cells next to a cell whose centre is outside the land
deep = lk & ~coast
whole = np.ones(X.shape, bool)
for dx in (-.125, .125):
    for dy in (-.125, .125):
        whole &= inside(ALL, np.c_[X.ravel() + dx, Y.ravel() + dy]).reshape(X.shape)
mid = np.array([X[i][lk[i]].mean() if lk[i].any() else np.nan for i in range(len(S))])[:, None]
(x1, y1), (x2, y2) = WET
side = (x2 - x1) * (Y - y1) - (y2 - y1) * (X - x1)       # below zero: south-west of the line
wet, dry = lk & (side < 0), lk & (side >= 0)
around = grow(lk, 100) & sea
ROWS = [('Sri Lanka against sea within 100 km', lk, around),
        ('Its coast strip (cells next to sea) against sea within 50 km', coast, grow(lk, 50) & sea),
        ('Coast cells (next to sea) against the inland', coast, deep),
        ('Coast cells wholly on land against the inland', coast & whole, deep),
        ('West coast against the inland west of the middle', coast & (X < mid), deep & (X < mid)),
        ('East coast against the inland east of the middle', coast & (X >= mid), deep & (X >= mid)),
        ('Wet south-west against the dry north and east', wet, dry)]


def table(g, gs):
    got = {}
    print('| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times the area around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|')
    for name, a, b in ROWS:
        got[name] = test(name, a, b, g)
    for s, _ in SEASONS:
        got['Wet against dry, ' + s] = test('Wet against dry, ' + s, wet, dry, gs[s])
    for name, y, x in TOWNS:
        got[name] = test(name, near(y, x, 25) & town_land, near(y, x, 150) & ~near(y, x, 50) & land, g)
    return got


print('cells: Sri Lanka', int(lk.sum()), '| its coast', int(coast.sum()), '(wholly on land', int((coast & whole).sum()), ') | inland', int(deep.sum()),
      '| wet side of the line', int(wet.sum()), '| dry side', int(dry.sum()), '| sea cells within 100 km', int(around.sum()), flush=True)
print('FLASHMAP (GLD360):')
got = table(FM, FMS)
print('WGLC (WWLLN), same cells and years:')
gotw = table(WG, WGS)

# Control 1: made-up Sri Lankas. The island's cells, moved as one block by whole cells to random places where every cell is sea
# and more than 50 km from any land or small island; against the sea within 100 km of the block.
ii, jj = np.nonzero(lk)
ii, jj = ii - ii.min(), jj - jj.min()
far = sea & ~grow(touched, 50)
r1, r1w, tries = [], [], 0
while len(r1) < 1000:
    tries += 1
    i0, j0 = RNG.integers(0, len(S) - ii.max()), RNG.integers(0, len(W) - jj.max())
    if not far[ii + i0, jj + j0].all():
        continue
    a = np.zeros(X.shape, bool); a[ii + i0, jj + j0] = True
    b = grow(a, 100) & sea & ~a
    r1.append(ratio(FM, a, b)); r1w.append(ratio(WG, a, b))
r1, r1w = np.array(r1), np.array(r1w)
print('control, 1,000 made-up Sri Lankas at sea (places tried:', tries, '): percentiles 2.5, 5, 50, 95, 97.5:', np.round(np.percentile(r1, [2.5, 5, 50, 95, 97.5]), 2),
      '| largest', round(float(r1.max()), 2), '| in WGLC:', np.round(np.percentile(r1w, [2.5, 5, 50, 95, 97.5]), 2), '| largest', round(float(r1w.max()), 2))
for k, (t, tw) in enumerate([(got[ROWS[0][0]], gotw[ROWS[0][0]])]):
    print(f'  at or above the real island ({t:.2f}): {int((r1 >= round(t, 2)).sum())} of 1000 | in WGLC, at or above {tw:.2f}: {int((r1w >= round(tw, 2)).sum())} of 1000')

# Control 2: made-up small islands, as for Papua New Guinea.
r2, r2w = [], []
while len(r2) < 1000:
    y, x = RNG.uniform(BIG[1], BIG[3]), RNG.uniform(BIG[0], BIG[2])
    if not far[int((y - S[0]) * 4), int((x - W[0]) * 4)]:
        continue
    a = near(y, x, 25) & sea
    b = grow(a, 100) & sea & ~a
    r2.append(ratio(FM, a, b)); r2w.append(ratio(WG, a, b))
r2, r2w = np.array(r2), np.array(r2w)
print('control, 1,000 made-up small islands at sea: percentiles 2.5, 5, 50, 95, 97.5:', np.round(np.percentile(r2, [2.5, 5, 50, 95, 97.5]), 2),
      '| largest', round(float(r2.max()), 2), '| in WGLC:', np.round(np.percentile(r2w, [2.5, 5, 50, 95, 97.5]), 2), '| largest', round(float(r2w.max()), 2))
for name in (ROWS[0][0], ROWS[1][0]):
    t, tw = got[name], gotw[name]
    print(f'  {name}: at or above {t:.2f}: {int((r2 >= round(t, 2)).sum())} of 1000 | in WGLC, at or above {tw:.2f}: {int((r2w >= round(tw, 2)).sum())} of 1000')

# Control 3: the town test on 1,000 random places on the main island (points drawn evenly over it, not cell centres).
r3, r3w = [], []
while len(r3) < 1000:
    y, x = RNG.uniform(5.9, 9.9), RNG.uniform(79.6, 82.0)
    if not Path(main_ring).contains_point((x, y)):
        continue
    a, b = near(y, x, 25) & town_land, near(y, x, 150) & ~near(y, x, 50) & land
    if a.sum() and b.sum():
        r3.append(ratio(FM, a, b)); r3w.append(ratio(WG, a, b))
r3, r3w = np.array(r3), np.array(r3w)
print('control, 1,000 random places on Sri Lanka: percentiles 2.5, 5, 25, 50, 75, 95, 97.5:', np.round(np.percentile(r3, [2.5, 5, 25, 50, 75, 95, 97.5]), 2),
      '| in WGLC:', np.round(np.percentile(r3w, [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
for name, _, _ in TOWNS:
    for net, t, r in (('FLASHMAP', got[name], r3), ('WGLC', gotw[name], r3w)):
        if t is None:
            continue
        k = int((r >= round(t, 2) - 1e-9).sum()) if t >= 1 else int((r <= round(t, 2) + 1e-9).sum())
        print(f'  {name} in {net}, {t:.2f}: random places {"at or above" if t >= 1 else "at or below"} it: {k} of 1000')

# Control 4: random straight lines through Sri Lanka. For each, the brighter part against the other, in strokes per km2;
# how often is that as far from 1 as the wet-zone line?
r4, r4w = [], []
while len(r4) < 1000:
    y, x = RNG.uniform(5.9, 9.9), RNG.uniform(79.6, 82.0)
    if not Path(main_ring).contains_point((x, y)):
        continue
    th = RNG.uniform(0, np.pi)
    s = np.cos(th) * (Y - y) - np.sin(th) * (X - x)
    a, b = lk & (s < 0), lk & (s >= 0)
    if a.sum() < 14 or b.sum() < 14:
        continue
    t, tw = ratio(FM, a, b), ratio(WG, a, b)
    r4.append(max(t, 1 / t)); r4w.append(max(tw, 1 / tw))
r4, r4w = np.array(r4), np.array(r4w)
t, tw = got[ROWS[-1][0]], gotw[ROWS[-1][0]]
print('control, 1,000 random lines through Sri Lanka, the brighter part against the other: percentiles 50, 95, 99:', np.round(np.percentile(r4, [50, 95, 99]), 2),
      '| largest', round(float(r4.max()), 2), f'| at or above the wet-zone line ({t:.2f}): {int((r4 >= round(t, 2)).sum())} of 1000')
print('  in WGLC: percentiles 50, 95, 99:', np.round(np.percentile(r4w, [50, 95, 99]), 2), '| largest', round(float(r4w.max()), 2),
      f'| at or above the wet-zone line ({tw:.2f}): {int((r4w >= round(tw, 2)).sum())} of 1000')
