"""Papua New Guinea: does land get a different amount of lightning from the sea around it? And the two biggest towns? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE
  FLASHMAP_FILE  the file fetch.py keeps
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can. The towns are
small, so the main question is land against sea.
Land is a cell whose centre is inside the project's border of Papua New Guinea, Indonesia, Australia or the Solomon Islands.
Sea is every other cell in the box.
Land against sea: the land cells of a piece of land, against the sea cells within 100 km of it.
Towns: the cells whose centre is within 25 km of the town centre, against the land cells 50 to 150 km away.
"Times the area around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. Two controls show how much a place
differs from what is around it with nothing special there:
  1,000 random places on Papua New Guinea's part of the mainland, with the town test (the country has only about 600
  cells, so these are points drawn at random, not cells);
  1,000 made-up islands: random places at sea, at least 50 km from land; the sea cells within 25 km of the place against
  the sea cells within 100 km of them. If land stands out from the sea more than any patch of sea does from other sea, that is land, not chance."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
RNG = np.random.default_rng(1)
TOWNS = [('Port Moresby', -9.44, 147.18), ('Lae', -6.72, 146.99)]
ISLANDS = [('New Britain', 150.5, -5.6), ('New Ireland', 152.0, -3.6), ('Bougainville', 155.3, -6.2), ('Manus', 147.0, -2.1)]  # a point in each island's box

S, W, days, n = read(sys.argv[1])
yr = np.array([d.year for d in days])
G = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings):
    m = np.zeros(len(PTS), bool)
    for r in rings:
        m |= Path(r).contains_points(PTS)
    return m.reshape(X.shape)


land = np.zeros(X.shape, bool)
for c in ('PG', 'ID', 'AU', 'SB'):
    land |= inside(BORDERS[c]['rings'])
sea = ~land
pg = BORDERS['PG']['rings']
main_ring = max(pg, key=len)
newguinea = inside([main_ring] + [r for r in BORDERS['ID']['rings'] if Path(r).contains_point((140.0, -5.0))])


def box_has(r, x, y):
    a = np.array(r)
    return a[:, 0].min() <= x <= a[:, 0].max() and a[:, 1].min() <= y <= a[:, 1].max()


island_rings = {name: [r for r in pg if r is not main_ring and box_has(r, x, y)] for name, x, y in ISLANDS}
for name, rr in island_rings.items():
    assert len(rr) == 1, name
big = [rr[0] for rr in island_rings.values()]
small = [r for r in pg if r is not main_ring and all(r is not b for b in big)]


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


def test(name, a, b):
    A, B = G[:, a].sum(1), G[:, b].sum(1)
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    yrs = (A / ka) / (B / kb)
    print(f'| {name} | {a.sum()} | {A.sum() / ka / 7:.2f} | {b.sum()} | {B.sum() / kb / 7:.2f} | {(A.sum() / ka) / (B.sum() / kb):.2f} | {lo:.2f}-{hi:.2f} | {int((yrs > 1).sum())} of 7 |', flush=True)


print('| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times the area around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|')
test('New Guinea mainland (in the box) against sea within 100 km', newguinea, within(newguinea, 100) & sea)
coast = newguinea & within(sea, 50)
test('Its coast strip (land within 50 km of sea) against sea within 50 km', coast, within(newguinea, 50) & sea)
for name, rr in island_rings.items():
    m = inside(rr)
    test(f'{name} against sea within 100 km', m, within(m, 100) & sea)
m = inside(small)
print(f'small islands: {len(small)} rings, {sum(1 for r in small if inside([r]).any())} of them with a cell centre inside', flush=True)
test('Small islands together against sea within 100 km', m, within(m, 100) & sea)
for name, y, x in TOWNS:
    test(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land)


def control(where, a_of, b_of, k=1000):
    """The test on k random places: points drawn evenly over the box, kept if the cell they fall in is in where."""
    r = []
    while len(r) < k:
        y, x = RNG.uniform(S[0], S[-1] + .25), RNG.uniform(W[0], W[-1] + .25)
        if not where[int((y - S[0]) * 4), int((x - W[0]) * 4)]:
            continue
        a, b = a_of(y, x), b_of(y, x)
        r.append((G[:, a].sum() / KM2[a].sum()) / (G[:, b].sum() / KM2[b].sum()))
    return np.array(r)


# Control 1: the town test on 1,000 random places on Papua New Guinea's part of the mainland (on small islands there is
# no land 50 to 150 km away to compare with).
r = control(inside([main_ring]), lambda y, x: near(y, x, 25) & land, lambda y, x: near(y, x, 150) & ~near(y, x, 50) & land)
print('control, 1,000 random places on the mainland: percentiles 2.5, 5, 50, 95, 97.5:', np.round(np.percentile(r, [2.5, 5, 50, 95, 97.5]), 2))
for v in (0.84, 1.13):
    print(f'  at or below {v}: {int((r <= v).sum())} of 1000 | at or above {v}: {int((r >= v).sum())} of 1000')
# Control 2: made-up islands. A patch of sea (the sea cells within 25 km of a random place at least 50 km from land)
# against the sea cells within 100 km of the patch, as for the islands above.
open_sea = sea & ~within(land, 50)
r = control(open_sea, lambda y, x: near(y, x, 25) & sea, lambda y, x: within(near(y, x, 25) & sea, 100) & sea & ~near(y, x, 25))
print('control, 1,000 made-up islands at sea: percentiles 2.5, 5, 50, 95, 97.5:', np.round(np.percentile(r, [2.5, 5, 50, 95, 97.5]), 2), '| largest:', round(float(r.max()), 2))
for v in (1.25, 1.53, 1.65, 2.01, 2.50):
    print(f'  at or above {v}: {int((r >= v).sum())} of 1000')
print(f'  at or below 0.98: {int((r <= .98).sum())} of 1000 | at or below 0.58: {int((r <= .58).sum())} of 1000')
