"""The Bahamas: does lightning prefer the islands to the sea around them? Needs numpy and matplotlib.
usage: python3 test.py strokes.csv [more.csv ...]        (what fetch.py writes)
The data is a grid of 0.1 degree cells, about 11 km, so nothing as small as a mast can be tested.
Method: add up the counts in the cells whose centre is on an island. Then slide the island outline 3 to 8 cells
(about 30 to 90 km) in every possible direction, onto open sea, and add up again. The ratio is "times chance".
The range comes from resampling storm days 2,000 times. Only the north-west and centre are used (23.5-27.3 N, 79.6-75.4 W),
where the US network sees about equally well."""
import collections, csv, json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(HERE + '/../../data/borders.json'))
W, S, E, N = -796, 235, -754, 273          # the test area, in tenths of a degree
PAD = 9
RNG = np.random.default_rng(1)

days = collections.defaultdict(collections.Counter)
for p in sys.argv[1:]:
    for r in csv.DictReader(open(p)):
        days[r['time_utc'][:10]][(round(float(r['lat']) * 10), round(float(r['lon']) * 10))] += 1
names = sorted(days)
ny, nx = N - S + 1 + 2 * PAD, E - W + 1 + 2 * PAD
F = np.zeros((len(names), ny, nx), np.float32)   # day, row, column
for k, d in enumerate(names):
    for (iy, ix), n in days[d].items():
        y, x = iy - S + PAD, ix - W + PAD
        if 0 <= y < ny and 0 <= x < nx:
            F[k, y, x] = n
yy, xx = np.mgrid[0:ny, 0:nx]
centre = np.c_[((xx + W - PAD) / 10).ravel(), ((yy + S - PAD) / 10).ravel()]


def land(codes, grow=0.0):
    m = np.zeros(ny * nx, bool)
    for c in codes:
        for ring in B[c]['rings']:
            m |= Path(ring).contains_points(centre, radius=grow) | Path(ring).contains_points(centre, radius=-grow)
    return m.reshape(ny, nx)


inner = (yy >= PAD) & (yy < ny - PAD) & (xx >= PAD) & (xx < nx - PAD)
any_land = land(['BS', 'US', 'CU'], 0.08)      # land or within about 9 km of it: never used as "open sea"
moves = [(dy, dx) for dy in range(-8, 9) for dx in range(-8, 9) if 3 <= (dy * dy + dx * dx) ** .5 <= 8]


def test(name, mask):
    mask = mask & inner
    obs = F[:, mask].sum(1).astype(float)
    exp, used = np.zeros(len(names)), 0
    for dy, dx in moves:
        m = np.roll(np.roll(mask, dy, 0), dx, 1)
        if (m & any_land).any():        # the moved outline must lie wholly on open sea
            continue
        exp += F[:, m].sum(1); used += 1
    exp /= used
    w = RNG.multinomial(len(names), np.full(len(names), 1 / len(names)), 2000)
    lo, hi = np.percentile((w @ obs) / (w @ exp), [2.5, 97.5])
    print(f'| {name} | {int(mask.sum())} | {int(obs.sum())} | {exp.sum():.0f} | {obs.sum() / exp.sum():.2f} | {lo:.2f}-{hi:.2f} | {used} |', flush=True)


bs = land(['BS'])
print('days with lightning', len(names), '| counts in the test area', int(F[:, inner].sum()))
print('| Island cells | Cells | Counted | By chance | Times chance | Range | Sea positions used |\n|---|---|---|---|---|---|---|')
test('All islands in the test area', bs)
box = lambda w, s, e, n: bs & (centre[:, 0].reshape(ny, nx) >= w) & (centre[:, 0].reshape(ny, nx) <= e) & (centre[:, 1].reshape(ny, nx) >= s) & (centre[:, 1].reshape(ny, nx) <= n)
test('Andros', box(-78.6, 23.6, -77.4, 25.3))
test('Grand Bahama', box(-79.1, 26.4, -77.75, 26.8))
test('Abaco', box(-77.7, 25.8, -76.9, 27.0))
test('Eleuthera, Cat Island, Exuma and Long Island (narrow)', box(-76.9, 23.5, -74.8, 25.6))
