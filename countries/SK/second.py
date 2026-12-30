"""Slovakia: the second network on quarter-degree cells, season by season. Needs netCDF4, numpy, matplotlib.
usage: python3 second.py wglc_timeseries_05m_monthly.nc FLASHMAP_Daily_CG_Strokes_2019_2025.nc
  WGLC      https://zenodo.org/records/20277101 , CC BY-SA 4.0 (the file fetch.py keeps)
  FLASHMAP  https://zenodo.org/records/18925362 , CC BY 4.0: ground strokes per day on cells of 0.25 degree, 2019-2025
There is no third network here: the DWD monthly lightning grid used as a third network in
Czechia covers 5-15 E, and Slovakia lies at about 16.8-22.6 E, wholly east of its edge.
FLASHMAP's lat and lon are the south-west CORNERS of its cells (they run from -90 to 89.75). Reading them as centres moves the map
by half a cell. Three WGLC cells fit exactly in one of these, so both networks are compared on the same ground and the same years.
A cell counts as country if its centre is inside the border, and it is high or low by the 0.1 degree cells of
elevation.csv whose centres lie in it. The Tatra, reservoir and plain groups use the same boxes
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
CC = 'SK'
HIGH = 900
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
for lab, reg in (('south of 48.3 N', Y < 48.3), ('48.3 to 49.0 N', (Y >= 48.3) & (Y < 49.0)), ('north of 49.0 N', Y >= 49.0),
                 ('west of 18.5 E', X < 18.5), ('18.5 to 20.5 E', (X >= 18.5) & (X < 20.5)), ('east of 20.5 E', X >= 20.5)):
    m = land & reg
    print(f'WGLC/FLASHMAP {lab}: {tot(A, m) / tot(B, m):.2f} | cells {int(m.sum())}')
mid = 19.7
for nm, G in (('FLASHMAP', B), ('WGLC', A)):
    d = G.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'west of {mid} E {d[land & (X < mid)].mean():.2f}, east {d[land & (X >= mid)].mean():.2f} strokes per km2 a year | busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E')
high = ok & (el >= HIGH)
def box(la0, la1, lo0, lo1):
    return ok & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)
high_tatras = box(49.05, 49.35, 19.75, 20.45) & (el >= 900)
low_tatras = box(48.85, 49.0, 19.25, 20.35) & (el >= 900)
ranges = high_tatras | low_tatras
orava = box(49.35, 49.55, 19.35, 19.75)
mara = box(49.0, 49.2, 19.3, 19.7)
gabcikovo = box(47.85, 48.05, 17.25, 17.8)
sirava = box(48.75, 48.95, 21.8, 22.15)
domasa = box(49.0, 49.2, 21.6, 21.85)
reservoirs = orava | mara | gabcikovo | sirava | domasa
low = ok & (el < 400)
danube_plain = box(47.7, 48.4, 16.9, 18.4) & (el < 250)
east_plain = box(48.3, 48.8, 21.5, 22.65) & (el < 250)
lowlands = danube_plain | east_plain
west = ok & (X < 19.7)
print('quarter-degree group cells: high', int(high.sum()), 'High Tatras', int(high_tatras.sum()),
      'Low Tatras', int(low_tatras.sum()), 'pooled Tatras', int(ranges.sum()),
      'Oravska priehrada', int(orava.sum()), 'Liptovska Mara', int(mara.sum()),
      'Gabcikovo', int(gabcikovo.sum()), 'Zemplinska sirava', int(sirava.sum()),
      'Domasa', int(domasa.sum()), 'pooled reservoirs', int(reservoirs.sum()),
      'Danube plain', int(danube_plain.sum()), 'East Slovak plain', int(east_plain.sum()),
      'pooled plains', int(lowlands.sum()), 'west', int(west.sum()), 'low', int(low.sum()))
RNG = np.random.default_rng(1)
pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)


def ratio(G, m, o, sel):
    p, q = (G[:, sel][..., x].sum((1, 2)) / KM2[x].sum() for x in (m, o))
    lo, hi = np.percentile((pick @ p) / np.maximum(pick @ q, 1e-9), [2.5, 97.5])
    return f'{p.sum() / q.sum():.2f} | {lo:.2f}-{hi:.2f}'


print('| Cells | Season | Cells | Other cells | FLASHMAP | Range | WGLC, same cells and years | Range |\n|---|---|---|---|---|---|---|---|')
for name, m, o in ((f'Mean height at least {HIGH} m, against lower', high, ok & ~high),
                   ('High Tatras, against the under-400 m land', high_tatras, low),
                   ('Low Tatras, against the under-400 m land', low_tatras, low),
                   ('Tatras pooled, against the rest', ranges, ok & ~ranges),
                   ('Oravska priehrada reservoir, against the rest', orava, ok & ~orava),
                   ('Liptovska Mara reservoir, against the rest', mara, ok & ~mara),
                   ('Gabcikovo reservoir, against the rest', gabcikovo, ok & ~gabcikovo),
                   ('Zemplinska sirava reservoir, against the rest', sirava, ok & ~sirava),
                   ('Domasa reservoir, against the rest', domasa, ok & ~domasa),
                   ('Pooled big reservoirs, against the rest', reservoirs, ok & ~reservoirs),
                   ('Danube plain, against the other under-400 m land', danube_plain, low & ~danube_plain),
                   ('East Slovak plain, against the other under-400 m land', east_plain, low & ~east_plain),
                   ('Pooled plains, against the other under-400 m land', lowlands, low & ~lowlands),
                   ('Danube plain, against the East Slovak plain', danube_plain, east_plain),
                   ('West of 19.7 E, against the east', west, ok & ~west)):
    if m.sum() == 0:
        print(f'| {name} | no quarter-degree cells | 0 | {o.sum()} | - | - | - | - |')
        continue
    for season, mm in SEASONS:
        sel = [x - 1 for x in mm]
        print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(B, m, o, sel)} | {ratio(A, m, o, sel)} |')

