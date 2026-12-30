"""Egypt: the second network on quarter-degree cells, season by season. Needs netCDF4, numpy, matplotlib.
usage: python3 second.py wglc_timeseries_05m_monthly.nc FLASHMAP_Daily_CG_Strokes_2019_2025.nc
  WGLC      https://zenodo.org/records/20277101 , CC BY-SA 4.0 (the file fetch.py keeps)
  FLASHMAP  https://zenodo.org/records/18925362 , CC BY 4.0: ground strokes per day on cells of 0.25 degree, 2019-2025
FLASHMAP's lat and lon are the south-west CORNERS of its cells (they run from -90 to 89.75). Reading them as centres moves the map
by half a cell. Three WGLC cells fit exactly in one of these, so both networks are compared on the same ground and the same years.
A cell counts as country if its centre is inside the border, and its height is the mean of the 0.1 degree cells of
elevation.csv whose centres lie in it. The Nile, desert and coast groups use the same definitions as test.py, at these
coarser centres: the Delta rectangle, the valley strip within 0.25 degrees of the Nile anchors, desert as the other
inland cells under 1000 m, coast cells with a sea neighbour (Mediterranean at least 30.8 N, Red Sea below), and the
adjacent sea. The range (95 %) comes from resampling the seven years 2,000 times."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
import netCDF4
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
CC = 'EG'
SEASONS = (('All year', range(1, 13)), ('December to February', (12, 1, 2)), ('March to May', (3, 4, 5)),
           ('June to August', (6, 7, 8)), ('September to November', (9, 10, 11)))
P = np.concatenate([np.array(r) for r in BORDERS[CC]['rings']])
w, s = np.floor(P.min(0) * 4) / 4
e, n = np.ceil(P.max(0) * 4) / 4
# A margin of sea and neighbours around the country, for the coast and sea cells.
w, s, e, n = w - 0.5, s - 0.5, e + 0.5, n + 0.5
ny, nx = int(round((n - s) * 4)), int(round((e - w) * 4))
S, W = s + np.arange(ny) / 4, w + np.arange(nx) / 4
X, Y = np.meshgrid(W + .125, S + .125)
land = np.zeros(X.shape, bool)
for r in BORDERS[CC]['rings']:
    land |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
anyland = np.zeros(X.shape, bool)
for cc in ('EG', 'LY', 'SD', 'IL', 'PS', 'JO', 'SA'):
    for r in BORDERS[cc]['rings']:
        anyland |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
sea = ~anyland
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
print('WGLC over FLASHMAP ground strokes, 2019-2025:', round(tot(A, land) / tot(B, land), 2),
      '| by year', [float(round(tot(A[y], land) / tot(B[y], land), 2)) for y in range(7)])
print('by calendar month', [float(round(tot(A[:, m], land) / max(tot(B[:, m], land), 1), 2)) for m in range(12)])
print('share of the strokes by calendar month, FLASHMAP %', [float(round(100 * tot(B[:, m], land) / tot(B, land), 1)) for m in range(12)])
print('share of the strokes by calendar month, WGLC %', [float(round(100 * tot(A[:, m], land) / tot(A, land), 1)) for m in range(12)])
print('strokes per km2 a year: WGLC', round(tot(A, land) / KM2[land].sum() / 7, 3),
      'FLASHMAP', round(tot(B, land) / KM2[land].sum() / 7, 3))
a, b = A.sum((0, 1))[land], B.sum((0, 1))[land]
ra, rb = a.argsort().argsort(), b.argsort().argsort()
print('do the two rank the cells alike? rank correlation', round(np.corrcoef(ra, rb)[0, 1], 2),
      '| cells with no strokes in 7 years: WGLC', int((a < 0.5).sum()), 'FLASHMAP', int((b == 0).sum()), 'of', int(land.sum()))
for lab, reg in (('22-25 N', (Y >= 22) & (Y < 25)), ('25-28 N', (Y >= 25) & (Y < 28)),
                 ('28-32 N', (Y >= 28) & (Y < 32)), ('west of 31 E', X < 31), ('east of 31 E', X >= 31)):
    m = land & reg
    print(f'network ratio {lab}: WGLC over FLASHMAP {tot(A, m) / max(tot(B, m), 1):.2f} | cells {int(m.sum())} | '
          f'WGLC {tot(A, m) / KM2[m].sum() / 7:.3f}, FLASHMAP {tot(B, m) / KM2[m].sum() / 7:.3f} strokes per km2 a year')
for nm, G in (('FLASHMAP', B), ('WGLC', A)):
    d = G.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'north of 28 N {d[land & (Y >= 28)].mean():.3f}, south {d[land & (Y < 28)].mean():.3f} strokes per km2 a year | '
              f'busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E, {d[q]:.3f} strokes per km2 a year')

near_sea = np.zeros(X.shape, bool); near_land = np.zeros(X.shape, bool)
near_sea[1:] |= sea[:-1]; near_sea[:-1] |= sea[1:]; near_sea[:, 1:] |= sea[:, :-1]; near_sea[:, :-1] |= sea[:, 1:]
near_land[1:] |= land[:-1]; near_land[:-1] |= land[1:]; near_land[:, 1:] |= land[:, :-1]; near_land[:, :-1] |= land[:, 1:]
coast = ok & near_sea
med_coast = coast & (Y >= 30.8); red_coast = coast & (Y < 30.8)
adj_sea = sea & near_land
med_sea = adj_sea & (Y >= 30.8); red_sea = adj_sea & (Y < 30.8)
delta = ok & (Y >= 30.05) & (Y <= 31.65) & (X >= 29.85) & (X <= 32.35)
ANCHORS = [(22.34, 31.63), (24.09, 32.90), (24.47, 32.95), (25.69, 32.64), (26.16, 32.72),
           (26.56, 31.69), (27.18, 31.18), (28.11, 30.75), (29.07, 31.10), (30.04, 31.24)]
nile_lon = np.interp(Y, [a[0] for a in ANCHORS], [a[1] for a in ANCHORS])
valley = ok & (Y < 30.05) & (np.abs(X - nile_lon) <= 0.25)
nile = delta | valley
desert = ok & ~nile & ~coast & (el < 1000)
high = ok & (el >= 600)
RNG = np.random.default_rng(1)
pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)


def ratio(G, m, o, sel):
    p, q = (G[:, sel][..., x].sum((1, 2)) / KM2[x].sum() for x in (m, o))
    lo, hi = np.percentile((pick @ p) / np.maximum(pick @ q, 1e-9), [2.5, 97.5])
    return f'{p.sum() / q.sum():.2f} | {lo:.2f}-{hi:.2f}'


print('| Cells | Season | Cells | Other cells | FLASHMAP | Range | WGLC, same cells and years | Range |')
print('|---|---|---|---|---|---|---|---|')
for name, m, o in (('Nile Delta and valley pooled, against Sahara desert', nile, desert),
                   ('Nile Delta, against Sahara desert', delta, desert),
                   ('Nile valley strip, against Sahara desert', valley, desert),
                   ('Coast land cells, against the adjacent sea', coast, adj_sea),
                   ('Mediterranean coast, against its adjacent sea', med_coast, med_sea),
                   ('Red Sea coast, against its adjacent sea', red_coast, red_sea),
                   ('Mean height at least 600 m, against lower', high, ok & ~high)):
    for season, mm in SEASONS:
        sel = [x - 1 for x in mm]
        print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(B, m, o, sel)} | {ratio(A, m, o, sel)} |')
