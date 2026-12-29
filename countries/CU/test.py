"""Cuba: does the island get a different amount of lightning from the sea around it? The north coast from the south coast?
The coast from the inland spine? Isla de la Juventud from its sea? And four cities? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); every test is run again on it, as a second network
The data is a count per day and cell of about 28 km (26 km east-west at Cuba's latitude), so masts cannot be tested.
Things 30 km wide or more can.
This reads a much larger box than fetch.py (98 to 60 W, 9 to 31 N: the Gulf of Mexico, the Caribbean, the Bahamas and the
coasts around them), so that there is sea to compare with and room for made-up islands.
Land is a cell whose centre is inside the project's border of any country in that box. Sea is a cell whose centre is
outside every border, and which no border line passes through (so a cell holding a small island is neither). Islands too
small for the project's borders count as sea.
"Times the area around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. The controls decide the reading:
  1,000 made-up Cubas: the island's own cells moved, as one block, to random places at sea at least 50 km from land,
  against the sea within 100 km of them, as for the real island (as for Sri Lanka);
  1,000 made-up small islands: the sea cells within 25 km of a random place at sea at least 50 km from land, against the sea
  cells within 100 km of them (as for Papua New Guinea), for Isla de la Juventud and the coast strip;
  1,000 random places on Cuba, with the city test. A city is the cells whose centre is within 25 km of its centre and is on
  land, or which the Cuban border passes through, against the land cells 50 to 150 km away;
  1,000 random straight lines through Cuba, each cutting it in two parts of 30 cells or more, against the north-south split.
All splits were chosen before the results were seen."""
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
BIG = -98.0, 9.0, -60.0, 31.0                                   # west, south, east, north
CITIES = [('Havana', 23.13, -82.38), ('Santiago de Cuba', 20.02, -75.82), ('Camaguey', 21.38, -77.92), ('Holguin', 20.89, -76.26)]

S, W, days, n = read(sys.argv[1], box=BIG)
yr = np.array([d.year for d in days]); mo = np.array([d.month for d in days])
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]
FM = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)                        # strokes per year and cell
SEASONS = [('May to October (wet season)', (5, 6, 7, 8, 9, 10)), ('November to April (dry season)', (11, 12, 1, 2, 3, 4))]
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


def in_box(r):
    p = np.array(r, float)
    return p[:, 0].max() > BIG[0] and p[:, 0].min() < BIG[2] and p[:, 1].max() > BIG[1] and p[:, 1].min() < BIG[3]


ALL = [r for c in BORDERS for r in BORDERS[c]['rings'] if in_box(r)]
land = inside(ALL)
touched = land | on_line(ALL)
sea = ~touched
cu = inside(BORDERS['CU']['rings'])
main_ring = max(BORDERS['CU']['rings'], key=len)
juv_ring = min(BORDERS['CU']['rings'], key=lambda r: abs(np.mean([p[0] for p in r]) + 82.9))   # Isla de la Juventud
main = inside([main_ring])
juv = (inside([juv_ring]) | on_line([juv_ring])) & ~main
city_land = land | on_line(BORDERS['CU']['rings'])     # for the cities: also the mixed cells the Cuban border passes through


def disc(km, y):
    """Offsets (di, dj) of the cells whose centre is within km of a cell centre at latitude y."""
    c = np.cos(np.radians(y))
    r = int(km / 25) + 2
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


coast = cu & grow(~land, 30)              # Cuban cells next to a cell whose centre is outside the land
deep = cu & ~coast                        # the inland spine
whole = np.ones(X.shape, bool)
for dx in (-.125, .125):
    for dy in (-.125, .125):
        whole &= inside(ALL, np.c_[X.ravel() + dx, Y.ravel() + dy]).reshape(X.shape)
# North and south: in each column of cells, the side of the middle latitude of the main island's cells in that column.
mid = np.array([Y[:, j][main[:, j]].mean() if main[:, j].any() else np.nan for j in range(len(W))])[None, :]
north, south = Y > mid, Y < mid
around = grow(cu, 100) & sea
strip = grow(cu, 50) & sea
ROWS = [('Cuba against sea within 100 km', cu, around),
        ('Its coast strip (cells next to sea) against sea within 50 km', coast, strip),
        ('Coast cells (next to sea) against the inland spine', coast, deep),
        ('Coast cells wholly on land against the inland spine', coast & whole, deep),
        ('North coast against south coast', coast & main & north, coast & main & south),
        ('North coast against the sea within 50 km north of the island', coast & main & north, strip & north),
        ('South coast against the sea within 50 km south of the island', coast & main & south, strip & south),
        ('Sea within 50 km north against sea within 50 km south', strip & north, strip & south),
        ('Island north of the middle line against south of it', main & north, main & south),
        ('Isla de la Juventud against sea within 100 km', juv, grow(juv, 100) & sea)]


def table(g, gs):
    got = {}
    print('| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times the area around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|')
    for name, a, b in ROWS:
        got[name] = test(name, a, b, g)
    for s, _ in SEASONS:
        got['Cuba against sea within 100 km, ' + s] = test('Cuba against sea within 100 km, ' + s, cu, around, gs[s])
        got['Coast against the inland spine, ' + s] = test('Coast against the inland spine, ' + s, coast, deep, gs[s])
    for name, y, x in CITIES:
        got[name] = test(name, near(y, x, 25) & city_land, near(y, x, 150) & ~near(y, x, 50) & land, g)
    return got


print('cells: Cuba', int(cu.sum()), '| main island', int(main.sum()), '| its coast', int(coast.sum()), '(wholly on land', int((coast & whole).sum()), ') | inland spine', int(deep.sum()),
      '| north coast', int((coast & main & north).sum()), '| south coast', int((coast & main & south).sum()), '| Isla de la Juventud (centre inside or on its border line)', int(juv.sum()),
      '| sea cells within 100 km', int(around.sum()), '| within 50 km', int(strip.sum()), '(north', int((strip & north).sum()), ', south', int((strip & south).sum()), ')', flush=True)
for name, y, x in CITIES:
    print(f'{name}: {int((near(y, x, 25) & city_land).sum())} cells, {int((near(y, x, 150) & ~near(y, x, 50) & land).sum())} around')
print('FLASHMAP (GLD360):')
got = table(FM, FMS)
print('WGLC (WWLLN), same cells and years:')
gotw = table(WG, WGS)

# Control 1: made-up Cubas. The island's cells, moved as one block by whole cells to random places where every cell is sea
# and more than 50 km from any land or small island; against the sea within 100 km of the block.
ii, jj = np.nonzero(cu)
ii, jj = ii - ii.min(), jj - jj.min()
far = sea & ~grow(touched, 50)
r1, r1w, where, tries = [], [], [], 0
while len(r1) < 1000:
    tries += 1
    i0, j0 = RNG.integers(0, len(S) - ii.max()), RNG.integers(0, len(W) - jj.max())
    if not far[ii + i0, jj + j0].all():
        continue
    a = np.zeros(X.shape, bool); a[ii + i0, jj + j0] = True
    b = grow(a, 100) & sea & ~a
    r1.append(ratio(FM, a, b)); r1w.append(ratio(WG, a, b)); where.append(Y[a].mean() > 21)
r1, r1w, where = np.array(r1), np.array(r1w), np.array(where)
print('control, 1,000 made-up Cubas at sea (places tried:', tries, '; in the Gulf of Mexico, north of 21 N:', int(where.sum()), '): percentiles 2.5, 5, 50, 95, 97.5:', np.round(np.percentile(r1, [2.5, 5, 50, 95, 97.5]), 2),
      '| largest', round(float(r1.max()), 2), '| in WGLC:', np.round(np.percentile(r1w, [2.5, 5, 50, 95, 97.5]), 2), '| largest', round(float(r1w.max()), 2))
t, tw = got[ROWS[0][0]], gotw[ROWS[0][0]]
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
for name in (ROWS[0][0], ROWS[1][0], ROWS[-1][0]):
    t, tw = got[name], gotw[name]
    print(f'  {name}: at or above {t:.2f}: {int((r2 >= round(t, 2)).sum())} of 1000 | in WGLC, at or above {tw:.2f}: {int((r2w >= round(tw, 2)).sum())} of 1000')

# Control 3: the city test on 1,000 random places on the main island (points drawn evenly over it, not cell centres).
r3, r3w = [], []
while len(r3) < 1000:
    y, x = RNG.uniform(19.8, 23.2), RNG.uniform(-84.9, -74.1)
    if not Path(main_ring).contains_point((x, y)):
        continue
    a, b = near(y, x, 25) & city_land, near(y, x, 150) & ~near(y, x, 50) & land
    if a.sum() and b.sum():
        r3.append(ratio(FM, a, b)); r3w.append(ratio(WG, a, b))
r3, r3w = np.array(r3), np.array(r3w)
print('control, 1,000 random places on Cuba: percentiles 2.5, 5, 25, 50, 75, 95, 97.5:', np.round(np.percentile(r3, [2.5, 5, 25, 50, 75, 95, 97.5]), 2),
      '| in WGLC:', np.round(np.percentile(r3w, [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
for name, _, _ in CITIES:
    for net, t, r in (('FLASHMAP', got[name], r3), ('WGLC', gotw[name], r3w)):
        if t is None:
            continue
        k = int((r >= round(t, 2) - 1e-9).sum()) if t >= 1 else int((r <= round(t, 2) + 1e-9).sum())
        print(f'  {name} in {net}, {t:.2f}: random places {"at or above" if t >= 1 else "at or below"} it: {k} of 1000')

# Control 4: random straight lines through Cuba. For each, the brighter part against the other, in strokes per km2;
# how often is that as far from 1 as the split along the middle line (north against south)?
r4, r4w = [], []
while len(r4) < 1000:
    y, x = RNG.uniform(19.8, 23.2), RNG.uniform(-84.9, -74.1)
    if not Path(main_ring).contains_point((x, y)):
        continue
    th = RNG.uniform(0, np.pi)
    s = np.cos(th) * (Y - y) - np.sin(th) * (X - x)
    a, b = main & (s < 0), main & (s >= 0)
    if a.sum() < 30 or b.sum() < 30:
        continue
    t, tw = ratio(FM, a, b), ratio(WG, a, b)
    r4.append(max(t, 1 / t)); r4w.append(max(tw, 1 / tw))
r4, r4w = np.array(r4), np.array(r4w)
t, tw = got[ROWS[8][0]], gotw[ROWS[8][0]]
t, tw = max(t, 1 / t), max(tw, 1 / tw)
print('control, 1,000 random lines through Cuba, the brighter part against the other: percentiles 50, 95, 99:', np.round(np.percentile(r4, [50, 95, 99]), 2),
      '| largest', round(float(r4.max()), 2), f'| at or above the north-south split ({t:.2f}): {int((r4 >= round(t, 2)).sum())} of 1000')
print('  in WGLC: percentiles 50, 95, 99:', np.round(np.percentile(r4w, [50, 95, 99]), 2), '| largest', round(float(r4w.max()), 2),
      f'| at or above the north-south split ({tw:.2f}): {int((r4w >= round(tw, 2)).sum())} of 1000')
