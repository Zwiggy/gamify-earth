"""Hungary: the second network on quarter-degree cells, season by season. Needs netCDF4, numpy, matplotlib.
usage: python3 second.py wglc_timeseries_05m_monthly.nc FLASHMAP_Daily_CG_Strokes_2019_2025.nc
  WGLC      https://zenodo.org/records/20277101 , CC BY-SA 4.0 (the file fetch.py keeps)
  FLASHMAP  https://zenodo.org/records/18925362 , CC BY 4.0: ground strokes per day on cells of 0.25 degree, 2019-2025
FLASHMAP's lat and lon are the south-west CORNERS of its cells (they run from -90 to 89.75). Reading them as centres moves the map
by half a cell. Three WGLC cells fit exactly in one of these, so both networks are compared on the same ground and the same years.
A cell counts as country if its centre is inside the border, and it is high or low by the 0.1 degree cells of
elevation.csv whose centres lie in it. The Bükk, Mátra, Lake Balaton and Danube and Tisza plain groups use the same boxes
and thresholds as test.py, on the quarter-degree cells' mean elevation. The range (95 %) comes
from resampling the seven years 2,000 times."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
import netCDF4
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
CC = 'HU'
HIGH = 300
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
for lab, reg in (('south of 47.0 N', Y < 47.0), ('47.0 to 47.75 N', (Y >= 47.0) & (Y < 47.75)), ('north of 47.75 N', Y >= 47.75),
                 ('west of 18.5 E', X < 18.5), ('18.5 to 20.5 E', (X >= 18.5) & (X < 20.5)), ('east of 20.5 E', X >= 20.5)):
    m = land & reg
    print(f'WGLC/FLASHMAP {lab}: {tot(A, m) / tot(B, m):.2f} | cells {int(m.sum())}')
mid = 19.5
for nm, G in (('FLASHMAP', B), ('WGLC', A)):
    d = G.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'west of {mid} E {d[land & (X < mid)].mean():.2f}, east {d[land & (X >= mid)].mean():.2f} strokes per km2 a year | busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E')
high = ok & (el >= HIGH)
bukk = ok & (el >= 300) & (Y >= 47.95 - E) & (Y <= 48.15 + E) & (X >= 20.35 - E) & (X <= 20.75 + E)
matra = ok & (el >= 300) & (Y >= 47.75 - E) & (Y <= 47.95 + E) & (X >= 19.65 - E) & (X <= 20.15 + E)
pooled = bukk | matra
balaton = ok & (((Y >= 46.65 - E) & (Y <= 46.85 + E) & (X >= 17.25 - E) & (X <= 17.75 + E)) |
                ((Y >= 46.85 - E) & (Y <= 47.05 + E) & (X >= 17.85 - E) & (X <= 18.15 + E)))
danube = ok & (el < 150) & (X >= 18.3 - E) & (X < 20.3 - E) & (Y <= 47.3 + E)
tisza = ok & (el < 150) & (X >= 20.3 - E) & (Y <= 48.0 + E)
plains = danube | tisza
low = ok & (el < 150)
print('quarter-degree group cells: high', int(high.sum()), 'Bükk', int(bukk.sum()), 'Mátra', int(matra.sum()),
      'pooled ranges', int(pooled.sum()), 'Balaton', int(balaton.sum()), 'Danube plain', int(danube.sum()),
      'Tisza plain', int(tisza.sum()), 'pooled plains', int(plains.sum()), 'low', int(low.sum()))
RNG = np.random.default_rng(1)
pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)


def ratio(G, m, o, sel):
    p, q = (G[:, sel][..., x].sum((1, 2)) / KM2[x].sum() for x in (m, o))
    lo, hi = np.percentile((pick @ p) / np.maximum(pick @ q, 1e-9), [2.5, 97.5])
    return f'{p.sum() / q.sum():.2f} | {lo:.2f}-{hi:.2f}'


print('| Cells | Season | Cells | Other cells | FLASHMAP | Range | WGLC, same cells and years | Range |\n|---|---|---|---|---|---|---|---|')
for name, m, o in ((f'Mean height at least {HIGH} m, against lower', high, ok & ~high),
                   ('Bükk, against the under-150 m land', bukk, low),
                   ('Mátra, against the under-150 m land', matra, low),
                   ('Bükk and Mátra pooled, against the rest', pooled, ok & ~pooled),
                   ('Lake Balaton, against the rest', balaton, ok & ~balaton),
                   ('Danube plain, against the other under-150 m land', danube, low & ~danube),
                   ('Tisza plain, against the other under-150 m land', tisza, low & ~tisza),
                   ('Danube and Tisza plains pooled, against the other under-150 m land', plains, low & ~plains),
                   ('Danube plain, against the Tisza plain', danube, tisza)):
    if m.sum() == 0:
        print(f'| {name} | no quarter-degree cells | 0 | {o.sum()} | - | - | - | - |')
        continue
    for season, mm in SEASONS:
        sel = [x - 1 for x in mm]
        print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(B, m, o, sel)} | {ratio(A, m, o, sel)} |')
