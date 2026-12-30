"""Italy: the second network on quarter-degree cells, season by season, and the DWD grid in the north. Needs netCDF4, numpy, matplotlib.
usage: python3 second.py wglc_timeseries_05m_monthly.nc FLASHMAP_Daily_CG_Strokes_2019_2025.nc [dwd-folder]
  WGLC      https://zenodo.org/records/20277101 , CC BY-SA 4.0 (the file fetch.py keeps)
  FLASHMAP  https://zenodo.org/records/18925362 , CC BY 4.0: ground strokes per day on cells of 0.25 degree, 2019-2025
  DWD       https://opendata.dwd.de/climate_environment/CDC/grids_europe/monthly/lightning/ , CC BY 4.0:
            monthly counts on cells of 0.05 degree covering 5-15 E, 46-56 N (countries/DE), so for
            Italy only the north, west of 15 E and north of 46 N; dwd-folder holds
            LInumsumYYYYMM.nc.gz for 2019-2025. Its years cannot be compared with each other
            (countries/DE/quality.md), so it is used only for the shape of the map within
            2019-2025, on the same cells as WGLC.
FLASHMAP's lat and lon are the south-west CORNERS of its cells (they run from -90 to 89.75). Reading them as centres moves the map
by half a cell. Three WGLC cells fit exactly in one of these, so both networks are compared on the same ground and the same years.
A cell counts as country if its centre is inside the border, and it is high or low by the 0.1 degree cells of
elevation.csv whose centres lie in it. The range, coast, island, lake and plain groups use the same boxes
and thresholds as test.py, on the quarter-degree cells' mean elevation; Sicily and Sardinia are their own
border rings, as in test.py; coast cells are quarter-degree land cells with a sea cell among their four
neighbours, sea being cells inside no country outline and connected to the edge of the box. The range
(95 %) comes from resampling the seven years 2,000 times."""

import csv, os, sys
import numpy as np
from matplotlib.path import Path
import netCDF4
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
CC = 'IT'
HIGH = 1000
E = 1e-6
SEASONS = (('All year', range(1, 13)), ('June to August', (6, 7, 8)), ('September to November', (9, 10, 11)), ('December to February', (12, 1, 2)), ('March to May', (3, 4, 5)))
P = np.concatenate([np.array(r) for r in BORDERS[CC]['rings']])
w, s = np.floor(P.min(0) * 4) / 4
e, n = np.ceil(P.max(0) * 4) / 4
ny, nx = int(round((n - s) * 4)), int(round((e - w) * 4))
S, W = s + np.arange(ny) / 4, w + np.arange(nx) / 4
X, Y = np.meshgrid(W + .125, S + .125)
land = np.zeros(X.shape, bool)
for r in BORDERS[CC]['rings']:
    land |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
KM2 = 27.8 ** 2 * np.cos(np.radians(Y))

# both networks as (year, month, lat, lon) on the quarter-degree cells
A = np.zeros((7, 12, ny, nx)); B = A.copy()
lat, lon, months, k, _ = read(sys.argv[1], (w, s, e, n))
for m, (y, mo) in enumerate(months):
    if 2019 <= y <= 2025:
        np.add.at(A[y - 2019, mo - 1], np.ix_(((lat - s) * 4).astype(int), ((lon - w) * 4).astype(int)), k[m])
ds = netCDF4.Dataset(sys.argv[2])
i, j = int(np.argmin(abs(np.array(ds['lat'][:]) - s))), int(np.argmin(abs(np.array(ds['lon'][:]) - w)))
t = netCDF4.num2date(ds['time'][:], ds['time'].units)
for v in ('CG_positive_stroke_count', 'CG_negative_stroke_count'):
    for a in range(0, len(t), 285):
        q = np.nan_to_num(np.ma.filled(ds[v][a:a + 285, i:i + ny, j:j + nx], 0))
        for d, z in zip(t[a:a + 285], q):
            B[d.year - 2019, d.month - 1] += z

el, sh, c = np.zeros(X.shape), np.zeros(X.shape), np.zeros(X.shape)
for r in csv.DictReader(open(f'{HERE}/../{CC}/elevation.csv')):
    a, b = int((float(r['lat_south']) + .05 - s) * 4), int((float(r['lon_west']) + .05 - w) * 4)
    el[a, b] += float(r['mean_elev_m']); sh[a, b] += float(r['land_share']); c[a, b] += 1
ok = land & (c >= 3)
el, sh = el / np.maximum(c, 1), sh / np.maximum(c, 1)
print(CC, 'quarter-degree cells:', int(land.sum()), '| with height known:', int(ok.sum()))
tot = lambda G, m: G[..., m].sum()
print('WGLC over FLASHMAP ground strokes, 2019-2025:', round(tot(A, land) / tot(B, land), 2), '| by year', [float(round(tot(A[y], land) / tot(B[y], land), 2)) for y in range(7)])
print('by calendar month', [float(round(tot(A[:, m], land) / max(tot(B[:, m], land), 1), 2)) for m in range(12)])
print('share of the strokes by calendar month, FLASHMAP %', [float(round(100 * tot(B[:, m], land) / tot(B, land), 1)) for m in range(12)])
print('strokes per km2 a year: WGLC', round(tot(A, land) / KM2[land].sum() / 7, 2), 'FLASHMAP', round(tot(B, land) / KM2[land].sum() / 7, 2))
a, b = A.sum((0, 1))[land], B.sum((0, 1))[land]
ra, rb = a.argsort().argsort(), b.argsort().argsort()
print('do the two rank the cells alike? rank correlation', round(np.corrcoef(ra, rb)[0, 1], 2))
for lab, reg in (('south of 40.0 N', Y < 40.0), ('40.0 to 42.0 N', (Y >= 40.0) & (Y < 42.0)),
                 ('42.0 to 44.0 N', (Y >= 42.0) & (Y < 44.0)), ('44.0 to 46.0 N', (Y >= 44.0) & (Y < 46.0)),
                 ('north of 46.0 N', Y >= 46.0),
                 ('west of 10.0 E', X < 10.0), ('10.0 to 13.0 E', (X >= 10.0) & (X < 13.0)),
                 ('13.0 to 16.0 E', (X >= 13.0) & (X < 16.0)), ('east of 16.0 E', X >= 16.0)):
    m = land & reg
    print(f'WGLC/FLASHMAP {lab}: {tot(A, m) / tot(B, m):.2f} | cells {int(m.sum())}')
mid = 44.0
for nm, G in (('FLASHMAP', B), ('WGLC', A)):
    d = G.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'north of {mid} N {d[land & (Y >= mid)].mean():.2f}, south {d[land & (Y < mid)].mean():.2f} strokes per km2 a year | busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E')
high = ok & (el >= HIGH)
def box(la0, la1, lo0, lo1):
    return ok & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)
western = box(43.9, 46.0, 6.6, 8.2) & (el >= HIGH)
central_alps = box(46.0, 47.1, 8.2, 11.0) & (el >= HIGH)
eastern = box(46.0, 47.1, 11.0, 13.9) & (el >= HIGH)
n_apennines = box(43.8, 45.0, 8.5, 11.6) & (el >= HIGH)
c_apennines = box(41.5, 43.8, 12.4, 14.6) & (el >= HIGH)
s_apennines = box(39.4, 41.5, 15.0, 16.6) & (el >= HIGH)
ranges = western | central_alps | eastern | n_apennines | c_apennines | s_apennines
garda = box(45.45, 46.0, 10.55, 11.0)
como = box(45.8, 46.25, 9.15, 9.45)
maggiore = box(45.7, 46.25, 8.45, 8.85)
lakes = garda | como | maggiore
low = ok & (el < 300)
plain = box(44.6, 46.0, 7.5, 12.5) & (el < 200)
north = ok & (Y >= 44.0)
# Islands from their own border rings, same rule as test.py.
pts = np.c_[X.ravel(), Y.ravel()]
ring_masks = [Path(r).contains_points(pts).reshape(X.shape) & ok for r in BORDERS[CC]['rings']]
mainland = ring_masks[int(np.argmax([len(r) for r in BORDERS[CC]['rings']]))]
sicily = np.zeros(X.shape, bool); sardinia = np.zeros(X.shape, bool)
for r, m in zip(BORDERS[CC]['rings'], ring_masks):
    r = np.array(r)
    if r[:, 1].max() < 38.4 and r[:, 0].min() > 12.0:
        sicily |= m
    if 38.8 < r[:, 1].min() and r[:, 1].max() < 41.4 and r[:, 0].max() < 10.0 and len(r) > 20:
        sardinia |= m
islands = sicily | sardinia
# Coast at quarter-degree size, same definition as test.py: land cells with a sea
# neighbour, sea being cells inside no outline and connected to the edge of the box.
any_land = np.zeros(len(X.ravel()), bool)
for b in BORDERS.values():
    for r in b['rings']:
        r = np.array(r)
        if r[:, 0].max() < W[0] or r[:, 0].min() > W[-1] + .25 or r[:, 1].max() < S[0] or r[:, 1].min() > S[-1] + .25:
            continue
        any_land |= Path(r).contains_points(pts)
sea = ~any_land.reshape(X.shape)
reach = np.zeros(sea.shape, bool)
stack = [(i, j) for i in range(sea.shape[0]) for j in (0, sea.shape[1] - 1) if sea[i, j]]
stack += [(i, j) for j in range(sea.shape[1]) for i in (0, sea.shape[0] - 1) if sea[i, j]]
for i, j in stack:
    reach[i, j] = True
while stack:
    i, j = stack.pop()
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a, b = i + di, j + dj
        if 0 <= a < sea.shape[0] and 0 <= b < sea.shape[1] and sea[a, b] and not reach[a, b]:
            reach[a, b] = True; stack.append((a, b))
sea = reach
near_sea = np.zeros(land.shape, bool)
near_sea[1:, :] |= sea[:-1, :]; near_sea[:-1, :] |= sea[1:, :]
near_sea[:, 1:] |= sea[:, :-1]; near_sea[:, :-1] |= sea[:, 1:]
coast = ok & near_sea
print('quarter-degree group cells: high', int(high.sum()), 'Western Alps', int(western.sum()),
      'Central Alps', int(central_alps.sum()), 'Eastern Alps', int(eastern.sum()),
      'Northern Apennines', int(n_apennines.sum()), 'Central Apennines', int(c_apennines.sum()),
      'Southern Apennines', int(s_apennines.sum()), 'pooled ranges', int(ranges.sum()),
      'coast', int(coast.sum()), 'Sicily', int(sicily.sum()), 'Sardinia', int(sardinia.sum()),
      'pooled islands', int(islands.sum()), 'mainland', int(mainland.sum()),
      'Lake Garda', int(garda.sum()), 'Lake Como', int(como.sum()),
      'Lake Maggiore', int(maggiore.sum()), 'pooled lakes', int(lakes.sum()),
      'Po plain', int(plain.sum()), 'north', int(north.sum()), 'low', int(low.sum()))
RNG = np.random.default_rng(1)
pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)


def ratio(G, m, o, sel):
    p, q = (G[:, sel][..., x].sum((1, 2)) / KM2[x].sum() for x in (m, o))
    with np.errstate(divide='ignore', invalid='ignore'):
        rr = (pick @ p) / (pick @ q)
    lo, hi = np.percentile(rr[np.isfinite(rr)], [2.5, 97.5])
    return f'{p.sum() / q.sum():.2f} | {lo:.2f}-{hi:.2f}'


print('| Cells | Season | Cells | Other cells | FLASHMAP | Range | WGLC, same cells and years | Range |\\n|---|---|---|---|---|---|---|---|')
for name, m, o in ((f'Mean height at least {HIGH} m, against lower', high, ok & ~high),
                   ('Western Alps, against the under-300 m land', western, low),
                   ('Central Alps, against the under-300 m land', central_alps, low),
                   ('Eastern Alps, against the under-300 m land', eastern, low),
                   ('Northern Apennines, against the under-300 m land', n_apennines, low),
                   ('Central Apennines, against the under-300 m land', c_apennines, low),
                   ('Southern Apennines, against the under-300 m land', s_apennines, low),
                   ('Named ranges pooled, against the rest', ranges, ok & ~ranges),
                   ('Coast cells, against the inland', coast, ok & ~coast),
                   ('Sicily, against the mainland', sicily, mainland),
                   ('Sardinia, against the mainland', sardinia, mainland),
                   ('Pooled islands, against the mainland', islands, mainland),
                   ('Lake Garda, against the rest', garda, ok & ~garda),
                   ('Lake Como, against the rest', como, ok & ~como),
                   ('Lake Maggiore, against the rest', maggiore, ok & ~maggiore),
                   ('Pooled big lakes, against the rest', lakes, ok & ~lakes),
                   ('Po plain, against the other under-300 m land', plain, low & ~plain),
                   ('North of 44.0 N, against the south', north, ok & ~north)):
    if m.sum() == 0:
        print(f'| {name} | no quarter-degree cells | 0 | {o.sum()} | - | - | - | - |')
        continue
    for season, mm in SEASONS:
        sel = [x - 1 for x in mm]
        print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(B, m, o, sel)} | {ratio(A, m, o, sel)} |')

# Third network, north only: DWD monthly grid (LINET), 2019-2025, cells whose
# centre is west of 15 E and north of 46 N, compared with WGLC on the same cells.
if len(sys.argv) > 3:
    import glob, gzip
    D = np.zeros((7, 12, ny, nx))
    files = sorted(glob.glob(sys.argv[3] + '/LInumsum*.nc.gz'))
    for p in files:
        ym = p[-12:-6]; y, mo = int(ym[:4]), int(ym[4:6])
        if not 2019 <= y <= 2025:
            continue
        ds2 = netCDF4.Dataset('month', memory=gzip.open(p).read())
        dla, dlo = np.array(ds2['lat'][:]), np.array(ds2['lon'][:])
        cnt = np.ma.filled(ds2['LInum'][0], 0).astype(float)
        ii = ((dla - s) * 4).astype(int); jj = ((dlo - w) * 4).astype(int)
        keep_i = (ii >= 0) & (ii < ny); keep_j = (jj >= 0) & (jj < nx)
        sub = cnt[np.ix_(keep_i, keep_j)]
        np.add.at(D[y - 2019, mo - 1], np.ix_(ii[keep_i], jj[keep_j]), sub)
    north_dwd = ok & (X < 15.0) & (Y > 46.0)
    print('DWD files read:', len(files), '| quarter-degree cells west of 15 E and north of 46 N:', int(north_dwd.sum()),
          'of', int(ok.sum()), '| DWD counted strokes there 2019-2025:', round(float(tot(D, north_dwd))),
          '| WGLC there:', round(float(tot(A, north_dwd))), '| FLASHMAP ground there:', round(float(tot(B, north_dwd))))
    a2, b2 = D.sum((0, 1))[north_dwd], A.sum((0, 1))[north_dwd]
    print('DWD and WGLC rank the northern cells alike? rank correlation',
          round(float(np.corrcoef(a2.argsort().argsort(), b2.argsort().argsort())[0, 1]), 2))
    print('| Cells (west of 15 E, north of 46 N only) | Season | Cells | Other cells | DWD | Range | WGLC, same cells and years | Range |\\n|---|---|---|---|---|---|---|---|')
    for name, m, o in ((f'Mean height at least {HIGH} m, against lower', high, ok & ~high),
                       ('Western Alps, against the under-300 m land', western, low),
                       ('Central Alps, against the under-300 m land', central_alps, low),
                       ('Eastern Alps, against the under-300 m land', eastern, low),
                       ('Named ranges pooled, against the rest', ranges, ok & ~ranges),
                       ('Coast cells, against the inland', coast, ok & ~coast),
                       ('Pooled big lakes, against the rest', lakes, ok & ~lakes),
                       ('North of 44.0 N, against the south', north, ok & ~north)):
        m, o = m & north_dwd, o & north_dwd
        if m.sum() == 0 or o.sum() == 0:
            print(f'| {name} | no quarter-degree cells | {m.sum()} | {o.sum()} | - | - | - | - |'); continue
        for season, mm in SEASONS:
            sel = [x - 1 for x in mm]
            print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(D, m, o, sel)} | {ratio(A, m, o, sel)} |')
