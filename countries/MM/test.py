"""Myanmar: does the coast get a different amount of lightning from the inland, the land from the sea, the dry zone from the land
around it, and the big cities from the land around them? Needs netCDF4, numpy, matplotlib.
usage: python3 test.py FLASHMAP_FILE lakes.geojson WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain):
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
                 It has no lake in Myanmar (Inle and Indawgyi are not in it); it is read only so that lakes in the next
                 countries do not count as land.
  WGLC_FILE      wglc_timeseries_05m_monthly.nc (see wglc.py); used to see whether a second network finds the same
The data is a count per day and cell of about 28 km, so masts cannot be tested. Things 30 km wide or more can.
Land is a cell whose centre is inside the project's border of Myanmar or a neighbour (Bangladesh, India, China, Laos,
Thailand, Bhutan, Nepal, Malaysia) and not on a lake. Sea is every other cell. Sea cells are never land.
Coasts: land cells of Myanmar whose centre is within 50 km of a sea cell's centre. Three coasts, by where the cell is:
  Rakhine (west of 94.5 E), the Irrawaddy delta (94.5 to 97 E, south of 17.5 N), Tanintharyi and Mon (east of 97 E, south of
  16.75 N). Each is compared with the land cells further in (more than 50 km from the sea) within 150 km of it, and with the
  sea cells within 50 km of it. A coast cell can be partly sea, so the coasts are also tested with only the cells whose four
  corners are all on land.
Islands: the cells whose centre is on an island of Myanmar, against the sea cells within 100 km.
The dry zone: the cells of Myanmar between 94.25 and 96.5 E and 19.5 and 23 N (a box around Mandalay, Bagan and Magway, not the
  real edge of the dry zone), against the land cells within 150 km of it.
Cities: the cells whose centre is within 25 km of the city centre, against the land cells 50 to 150 km away.
"Times the area around" is strokes per km2 in the first set over strokes per km2 in the second. The range (95 %) comes from
resampling the seven years 2,000 times; it covers the difference between years only. Controls show how much a place differs
from what is around it with nothing special there:
  1,000 random places in Myanmar (points drawn evenly over the country), with the city test;
  the dry zone's shape moved to 1,000 random places in Myanmar (at least nine tenths of it on Myanmar's land), same test;
  1,000 made-up islands: random places at sea at least 50 km from land; the sea cells within 25 km of the place against the
  sea cells within 100 km of them;
  for the coasts, the same strip test in WGLC (WWLLN network), a second network on the same cells and years."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import wglc
BOX = 90.5, 8.25, 102.75, 30.0   # wider than fetch.py's box, so that the land 150 km around every place in Myanmar is read
RNG = np.random.default_rng(1)
CITIES = [('Yangon', 16.80, 96.16), ('Mandalay', 21.97, 96.08), ('Naypyidaw', 19.75, 96.12), ('Mawlamyine', 16.49, 97.63),
          ('Taunggyi', 20.78, 97.04)]

S, W, days, n = read(sys.argv[1], box=BOX)
yr = np.array([d.year for d in days])
G = np.array([n[yr == y].sum(0) for y in range(2019, 2026)], float)     # strokes per year and cell
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]
RINGS = BORDERS['MM']['rings']
MAIN = max(RINGS, key=len)


def inside(rings, pts=PTS):
    m = np.zeros(len(pts), bool)
    for r in rings:
        m |= Path(r).contains_points(pts)
    return m.reshape(X.shape) if pts is PTS else m


mm = inside(RINGS)
land = mm.copy()
for c in ('BD', 'IN', 'CN', 'LA', 'TH', 'BT', 'NP', 'MY'):
    land |= inside(BORDERS[c]['rings'])
water = np.zeros(X.shape, bool)
for f in json.load(open(sys.argv[2]))['features']:
    geo = f['geometry']
    polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
    if any(W[0] < p[0][0][0] < W[-1] and S[0] < p[0][0][1] < S[-1] for p in polys):
        water |= inside([p[0] for p in polys])
print('lake cells in the box (not land):', int(water.sum()), '| of them in Myanmar:', int((water & mm).sum()))
sea = ~land
land &= ~water
mm &= ~water


def near(y, x, km):
    return np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= km


def within(mask, km):
    out = np.zeros(mask.shape, bool)
    for y, x in zip(Y[mask], X[mask]):
        out |= near(y, x, km)
    return out


def ratio(g, a, b):
    return (g[:, a].sum() / KM2[a].sum()) / (g[:, b].sum() / KM2[b].sum())


def test(name, a, b, g=G):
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


HEAD = '| Place | Cells | Strokes per km2 a year | Cells around | Strokes per km2 a year | Times the area around | Range | Years above 1 |\n|---|---|---|---|---|---|---|---|'
coast = within(sea, 50) & mm
deep = land & ~within(sea, 50)
whole = np.ones(X.shape, bool)
for dx in (-.125, .125):
    for dy in (-.125, .125):
        whole &= inside(RINGS, np.c_[X.ravel() + dx, Y.ravel() + dy]).reshape(X.shape)
SEG = [('Rakhine coast', coast & (X < 94.5)), ('Irrawaddy delta coast', coast & (X >= 94.5) & (X < 97) & (Y < 17.5)),
       ('Tanintharyi and Mon coast', coast & (X >= 97) & (Y < 16.75))]
print('coast cells of Myanmar:', int(coast.sum()), '| in the three coasts:', int(sum(m for _, m in SEG).sum()), '| left out (river mouths and inlets further in):', int((coast & ~sum(m for _, m in SEG).astype(bool)).sum()))
COASTS = []
for name, m in SEG:
    inl = deep & within(m, 150)
    COASTS += [(f'{name} against land further in', m, inl), (f'{name}, cells wholly on land, against land further in', m & whole, inl),
               (f'{name} against sea within 50 km', m, within(m, 50) & sea)]
allc = sum(m for _, m in SEG).astype(bool)
COASTS += [('All three coasts against land further in', allc, deep & within(allc, 150)), ('All three coasts against sea within 50 km', allc, within(allc, 50) & sea)]
print(HEAD)
got = {}
for name, a, b in COASTS:
    got[name] = test(name, a, b)
isl = inside([r for r in RINGS if r is not MAIN])
got['Islands of Myanmar against sea within 100 km'] = test('Islands of Myanmar against sea within 100 km', isl, within(isl, 100) & sea)
dry = mm & (X >= 94.25) & (X < 96.5) & (Y >= 19.5) & (Y < 23)
got['The dry zone (box)'] = test('The dry zone (box)', dry, within(dry, 150) & land & ~dry)
ca, cb = np.zeros(X.shape, bool), np.zeros(X.shape, bool)
for name, y, x in CITIES:
    a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    got[name] = test(name, a, b)
    ca |= a
    cb |= b
got['All five cities together'] = test('All five cities together', ca, cb & ~ca)


def share_beyond(r, t):
    return int((r >= round(t, 2) - 1e-9).sum()) if t >= 1 else int((r <= round(t, 2) + 1e-9).sum())


# Control 1: the city test on 1,000 random places in Myanmar.
rings = [Path(p) for p in RINGS]
r = []
while len(r) < 1000:
    x, y = RNG.uniform(92.0, 101.25), RNG.uniform(9.75, 28.75)
    if not any(p.contains_point((x, y)) for p in rings):
        continue
    a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    if a.any() and b.any():
        r.append(ratio(G, a, b))
r = np.array(r)
print('control 1, 1,000 random places: percentiles 2.5, 5, 25, 50, 75, 95, 97.5:', np.round(np.percentile(r, [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
for name, y, x in CITIES + [('All five cities together', 0, 0)]:
    t = got[name]
    if t is not None:
        print(f'  {name} {t:.2f}: random places {"at or above" if t >= 1 else "at or below"} it: {share_beyond(r, t)} of 1000')
for name in got:
    if 'coast' in name and 'against land' in name and got[name] is not None:
        print(f'  {name} {got[name]:.2f}: random places {"at or above" if got[name] >= 1 else "at or below"} it: {share_beyond(r, got[name])} of 1000')

# Control 2: the dry zone's shape moved to 1,000 random places in Myanmar.
di, dj = np.nonzero(dry)
r2, tries = [], 0
while len(r2) < 1000 and tries < 200000:
    tries += 1
    oi, oj = RNG.integers(-di.min(), X.shape[0] - di.max()), RNG.integers(-dj.min(), X.shape[1] - dj.max())
    m = np.zeros(X.shape, bool)
    m[di + oi, dj + oj] = True
    if (m & mm).sum() < .9 * m.sum() or (oi == 0 and oj == 0):
        continue
    m &= land
    r2.append(ratio(G, m, within(m, 150) & land & ~m))
r2 = np.array(r2)
print(f'control 2, the dry zone moved to {len(r2)} random places: percentiles 2.5, 5, 25, 50, 75, 95, 97.5:', np.round(np.percentile(r2, [2.5, 5, 25, 50, 75, 95, 97.5]), 2),
      f'| at or {"above" if got["The dry zone (box)"] >= 1 else "below"} the dry zone ({got["The dry zone (box)"]:.2f}): {share_beyond(r2, got["The dry zone (box)"])} | distinct places possible: {len(set(map(float, r2)))}')

# Control 3: made-up islands at sea.
open_sea = sea & ~within(land, 50)
r3 = []
while len(r3) < 1000:
    y, x = RNG.uniform(S[0], S[-1] + .25), RNG.uniform(W[0], W[-1] + .25)
    if not open_sea[int((y - S[0]) * 4), int((x - W[0]) * 4)]:
        continue
    a = near(y, x, 25) & sea
    r3.append(ratio(G, a, within(a, 100) & sea & ~a))
r3 = np.array(r3)
print('control 3, 1,000 made-up islands at sea: percentiles 2.5, 5, 50, 95, 97.5:', np.round(np.percentile(r3, [2.5, 5, 50, 95, 97.5]), 2), '| largest:', round(float(r3.max()), 2))
for name in got:
    if ('sea within' in name) and got[name] is not None:
        print(f'  {name} {got[name]:.2f}: made-up islands at or above it: {share_beyond(r3, got[name])} of 1000')

# The same in WGLC (WWLLN): same cells, same years. If it finds the same contrast, it is not something of FLASHMAP's network alone.
lat, lon, months, w, _ = wglc.read(sys.argv[3], box=BOX)
Gw = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(1, 3, 5))[2019 - months[0][0]:2026 - months[0][0]]
print('THE SAME IN WGLC:')
print(HEAD)
gw = {}
for name, a, b in COASTS:
    gw[name] = test(name, a, b, Gw)
gw['Islands of Myanmar against sea within 100 km'] = test('Islands of Myanmar against sea within 100 km', isl, within(isl, 100) & sea, Gw)
gw['The dry zone (box)'] = test('The dry zone (box)', dry, within(dry, 150) & land & ~dry, Gw)
for name, y, x in CITIES:
    gw[name] = test(name, near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land, Gw)
gw['All five cities together'] = test('All five cities together', ca, cb & ~ca, Gw)
rw = []
RNG2 = np.random.default_rng(2)
while len(rw) < 1000:
    x, y = RNG2.uniform(92.0, 101.25), RNG2.uniform(9.75, 28.75)
    if not any(p.contains_point((x, y)) for p in rings):
        continue
    a, b = near(y, x, 25) & land, near(y, x, 150) & ~near(y, x, 50) & land
    if a.any() and b.any():
        rw.append(ratio(Gw, a, b))
print('control 1 in WGLC, 1,000 random places: percentiles 2.5, 5, 25, 50, 75, 95, 97.5:', np.round(np.percentile(rw, [2.5, 5, 25, 50, 75, 95, 97.5]), 2))
rw = np.array(rw)
for name, t in gw.items():
    if t is not None and 'sea within' not in name and 'dry zone' not in name:
        print(f'  {name} {t:.2f}: random places in WGLC {"at or above" if t >= 1 else "at or below"} it: {share_beyond(rw, t)} of 1000')
