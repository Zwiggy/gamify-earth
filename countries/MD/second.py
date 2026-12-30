"""Moldova: the second network on quarter-degree cells, season by season, with the Romanian and Ukrainian border strips beside it. Needs netCDF4, numpy, matplotlib.
usage: python3 second.py wglc_timeseries_05m_monthly.nc FLASHMAP_Daily_CG_Strokes_2019_2025.nc
  WGLC      https://zenodo.org/records/20277101 , CC BY-SA 4.0 (the file fetch.py keeps)
  FLASHMAP  https://zenodo.org/records/18925362 , CC BY 4.0: ground strokes per day on cells of 0.25 degree, 2019-2025
FLASHMAP's lat and lon are the south-west CORNERS of its cells (they run from -90 to 89.75). Reading them as centres moves the map
by half a cell. Three WGLC cells fit exactly in one of these, so both networks are compared on the same ground and the same years.
A cell counts as country if its centre is inside the border, and it is high or low by the 0.1 degree cells of
elevation.csv whose centres lie in it. The hill, river, reservoir, north-south and Bugeac groups use the same boxes,
thresholds and river lines as test.py, on the quarter-degree cells' mean elevation and centres. The range (95 %)
comes from resampling the seven years 2,000 times. The same two networks are also compared on the quarter-degree
cells just across the border in Romania (already lit, from the same WGLC grid) and in Ukraine (still dark), inside
Moldova's bounding box, so a network disagreement at the border can be seen."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
import netCDF4
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
CC = 'MD'
HIGH = 200
E = 1e-6
SEASONS = (('All year', range(1, 13)), ('June to August', (6, 7, 8)), ('September to November', (9, 10, 11)), ('December to February', (12, 1, 2)), ('March to May', (3, 4, 5)))
P = np.concatenate([np.array(r) for r in BORDERS[CC]['rings']])
w, s = np.floor(P.min(0) * 4) / 4
e, n = np.ceil(P.max(0) * 4) / 4
ny, nx = int(round((n - s) * 4)), int(round((e - w) * 4))
S, W = s + np.arange(ny) / 4, w + np.arange(nx) / 4
X, Y = np.meshgrid(W + .125, S + .125)


def inside(cc):
    m = np.zeros(X.shape, bool)
    for r in BORDERS[cc]['rings']:
        m |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
    return m


land = inside(CC)
KM2 = 27.8 ** 2 * np.cos(np.radians(Y))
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
for cc in ('RO', 'UA'):
    m = inside(cc)
    print(f'neighbour {cc} inside the bounding box: quarter-degree cells {int(m.sum())} | '
          f'WGLC over FLASHMAP {tot(A, m) / tot(B, m):.2f} | strokes per km2 a year WGLC '
          f'{tot(A, m) / KM2[m].sum() / 7:.2f} FLASHMAP {tot(B, m) / KM2[m].sum() / 7:.2f}')
for lab, reg in (('south of 46.5 N', Y < 46.5), ('46.5 to 47.5 N', (Y >= 46.5) & (Y < 47.5)), ('north of 47.5 N', Y >= 47.5),
                 ('west of 28.0 E', X < 28.0), ('28.0 to 29.0 E', (X >= 28.0) & (X < 29.0)), ('east of 29.0 E', X >= 29.0)):
    m = land & reg
    print(f'WGLC/FLASHMAP {lab}: {tot(A, m) / tot(B, m):.2f} | cells {int(m.sum())}')
for nm, G in (('FLASHMAP', B), ('WGLC', A)):
    d = G.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'north of 47.8 N {d[land & (Y >= 47.8)].mean():.2f}, south of 46.3 N {d[land & (Y <= 46.3)].mean():.2f} strokes per km2 a year | busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E')
high = ok & (el >= HIGH)


def box(la0, la1, lo0, lo1):
    return ok & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)


def corridor(points):
    d = np.full(land.shape, 1e9)
    px, py = X * np.cos(np.radians(47.0)), Y
    for (a0, o0), (a1, o1) in zip(points, points[1:]):
        x0, y0 = o0 * np.cos(np.radians(47.0)), a0
        x1, y1 = o1 * np.cos(np.radians(47.0)), a1
        tt = np.clip(((px - x0) * (x1 - x0) + (py - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        d = np.minimum(d, np.hypot(px - (x0 + tt * (x1 - x0)), py - (y0 + tt * (y1 - y0))))
    return ok & (d <= 0.12)


PRUT = [(48.25, 26.65), (47.85, 27.25), (47.45, 27.45), (47.05, 27.75),
        (46.65, 28.05), (46.2, 28.15), (45.75, 28.25), (45.5, 28.2)]
DNIESTER = [(48.45, 27.75), (48.1, 28.35), (47.75, 28.8), (47.35, 29.25),
            (46.95, 29.45), (46.55, 29.8), (46.2, 29.95), (45.85, 30.05)]
codri = box(46.9, 47.6, 27.9, 28.9) & (el >= 200)
north_hills = box(48.0, 48.55, 26.9, 28.3) & (el >= 200)
hills = codri | north_hills
prut = corridor(PRUT); dniester = corridor(DNIESTER); rivers = prut | dniester
costesti = box(47.75, 47.95, 27.1, 27.4)
dubasari = box(47.2, 47.5, 29.1, 29.4)
reservoirs = costesti | dubasari
low = ok & (el < 100)
north = ok & (Y >= 47.8 - E); south = ok & (Y <= 46.3 + E)
bugeac = box(45.4, 46.3, 28.0, 30.0) & (el < 150)
print('quarter-degree group cells: high', int(high.sum()), 'Codri', int(codri.sum()),
      'northern plateau hills', int(north_hills.sum()), 'pooled hills', int(hills.sum()),
      'Prut', int(prut.sum()), 'Dniester', int(dniester.sum()), 'pooled rivers', int(rivers.sum()),
      'Costesti-Stanca', int(costesti.sum()), 'Dubasari', int(dubasari.sum()),
      'pooled reservoirs', int(reservoirs.sum()), 'north', int(north.sum()),
      'south', int(south.sum()), 'Bugeac', int(bugeac.sum()), 'low', int(low.sum()))
RNG = np.random.default_rng(1)
pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)


def ratio(G, m, o, sel):
    p, q = (G[:, sel][..., x].sum((1, 2)) / KM2[x].sum() for x in (m, o))
    lo, hi = np.percentile((pick @ p) / np.maximum(pick @ q, 1e-9), [2.5, 97.5])
    return f'{p.sum() / q.sum():.2f} | {lo:.2f}-{hi:.2f}'


print('| Cells | Season | Cells | Other cells | FLASHMAP | Range | WGLC, same cells and years | Range |\\n|---|---|---|---|---|---|---|---|')
for name, m, o in ((f'Mean height at least {HIGH} m, against lower', high, ok & ~high),
                   ('Codri hills, against the under-100 m land', codri, low),
                   ('Northern plateau hills, against the under-100 m land', north_hills, low),
                   ('Named hills pooled, against the rest', hills, ok & ~hills),
                   ('Prut corridor, against the rest', prut, ok & ~prut),
                   ('Dniester corridor, against the rest', dniester, ok & ~dniester),
                   ('Pooled river corridors, against the rest', rivers, ok & ~rivers),
                   ('Costesti-Stanca reservoir, against the rest', costesti, ok & ~costesti),
                   ('Dubasari reservoir, against the rest', dubasari, ok & ~dubasari),
                   ('Pooled big reservoirs, against the rest', reservoirs, ok & ~reservoirs),
                   ('North, against the south', north, south),
                   ('Bugeac steppe, against the other under-150 m land', bugeac, ok & (el < 150) & ~bugeac)):
    if m.sum() == 0:
        print(f'| {name} | no quarter-degree cells | 0 | {o.sum()} | - | - | - | - |')
        continue
    for season, mm in SEASONS:
        sel = [x - 1 for x in mm]
        print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(B, m, o, sel)} | {ratio(A, m, o, sel)} |')
