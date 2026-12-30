"""Switzerland: the second network on quarter-degree cells, season by season, and the DWD grid north of 46 N. Needs netCDF4, numpy, matplotlib.
usage: python3 second.py wglc_timeseries_05m_monthly.nc FLASHMAP_Daily_CG_Strokes_2019_2025.nc [dwd-folder]
  WGLC      https://zenodo.org/records/20277101 , CC BY-SA 4.0 (the file fetch.py keeps)
  FLASHMAP  https://zenodo.org/records/18925362 , CC BY 4.0: ground strokes per day on cells of 0.25 degree, 2019-2025
  DWD       https://opendata.dwd.de/climate_environment/CDC/grids_europe/monthly/lightning/ , CC BY 4.0:
            monthly counts on cells of 0.05 degree covering 5-15 E, 46-56 N (countries/DE), so for
            Switzerland only the part at or north of 46 N; dwd-folder holds LInumsumYYYYMM.nc.gz for
            2019-2025. Its years cannot be compared with each other (countries/DE/quality.md), so it
            is used only for the shape of the map within 2019-2025, on the same cells as WGLC.
FLASHMAP's lat and lon are the south-west CORNERS of its cells (they run from -90 to 89.75). Reading them as centres moves the map
by half a cell. Three WGLC cells fit exactly in one of these, so both networks are compared on the same ground and the same years.
A cell counts as country if its centre is inside the border, and it is high or low by the 0.1 degree cells of
elevation.csv whose centres lie in it. The Jura, named-Alps, lake and Plateau groups use the same boxes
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
CC = 'CH'
HIGH = 1500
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
for lab, reg in (('south of 46.35 N', Y < 46.35), ('46.35 to 47.0 N', (Y >= 46.35) & (Y < 47.0)), ('north of 47.0 N', Y >= 47.0),
                 ('west of 7.5 E', X < 7.5), ('7.5 to 9.0 E', (X >= 7.5) & (X < 9.0)), ('east of 9.0 E', X >= 9.0)):
    m = land & reg
    print(f'WGLC/FLASHMAP {lab}: {tot(A, m) / tot(B, m):.2f} | cells {int(m.sum())}')
mid = 8.2
for nm, G in (('FLASHMAP', B), ('WGLC', A)):
    d = G.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'west of {mid} E {d[land & (X < mid)].mean():.2f}, east {d[land & (X >= mid)].mean():.2f} strokes per km2 a year | busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E')
high = ok & (el >= HIGH)
def box(la0, la1, lo0, lo1):
    return ok & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)
jura = box(46.95, 47.65, 6.05, 7.85) & (el >= 700)
bernese = box(46.35, 46.85, 7.35, 8.35) & (el >= 1500)
pennine = box(45.85, 46.35, 7.05, 8.15) & (el >= 1500)
graubunden = box(46.35, 46.95, 9.35, 10.45) & (el >= 1500)
alps = bernese | pennine | graubunden
geneva = box(46.15, 46.55, 6.05, 6.95)
neuchatel = box(46.75, 47.15, 6.65, 7.15)
constance = box(47.45, 47.75, 9.05, 9.65)
lucerne = box(46.85, 47.15, 8.15, 8.65)
zurich = box(47.25, 47.35, 8.45, 8.95)
lakes = geneva | neuchatel | constance | lucerne | zurich
low = ok & (el < 700)
plateau = low & (Y >= 46.85 - E)
south_low = low & (Y < 46.35 - E)
south = ok & (Y < 46.35 - E)
print('quarter-degree group cells: high', int(high.sum()), 'Jura', int(jura.sum()), 'Bernese', int(bernese.sum()),
      'Pennine', int(pennine.sum()), 'Graubünden', int(graubunden.sum()), 'pooled Alps', int(alps.sum()),
      'Geneva', int(geneva.sum()), 'Neuchâtel', int(neuchatel.sum()), 'Constance', int(constance.sum()),
      'Lucerne', int(lucerne.sum()), 'Zurich', int(zurich.sum()), 'pooled lakes', int(lakes.sum()),
      'Plateau', int(plateau.sum()), 'southern low', int(south_low.sum()), 'south', int(south.sum()),
      'low', int(low.sum()))
RNG = np.random.default_rng(1)
pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)


def ratio(G, m, o, sel):
    p, q = (G[:, sel][..., x].sum((1, 2)) / KM2[x].sum() for x in (m, o))
    lo, hi = np.percentile((pick @ p) / np.maximum(pick @ q, 1e-9), [2.5, 97.5])
    return f'{p.sum() / q.sum():.2f} | {lo:.2f}-{hi:.2f}'


print('| Cells | Season | Cells | Other cells | FLASHMAP | Range | WGLC, same cells and years | Range |\n|---|---|---|---|---|---|---|---|')
for name, m, o in ((f'Mean height at least {HIGH} m, against lower', high, ok & ~high),
                   ('Jura, against the under-700 m land', jura, low),
                   ('Bernese Alps, against the under-700 m land', bernese, low),
                   ('Pennine Alps, against the under-700 m land', pennine, low),
                   ('Graubünden Alps, against the under-700 m land', graubunden, low),
                   ('Named Alps pooled, against the rest', alps, ok & ~alps),
                   ('Lake Geneva, against the rest', geneva, ok & ~geneva),
                   ('Lake Neuchâtel, against the rest', neuchatel, ok & ~neuchatel),
                   ('Lake Constance, against the rest', constance, ok & ~constance),
                   ('Lake Lucerne, against the rest', lucerne, ok & ~lucerne),
                   ('Lake Zurich, against the rest', zurich, ok & ~zurich),
                   ('Pooled big lakes, against the rest', lakes, ok & ~lakes),
                   ('Plateau, against the other under-700 m land', plateau, low & ~plateau),
                   ('Southern low land, against the Plateau', south_low, plateau),
                   ('South of 46.35 N, against the north', south, ok & ~south)):
    if m.sum() == 0:
        print(f'| {name} | no quarter-degree cells | 0 | {o.sum()} | - | - | - | - |')
        continue
    for season, mm in SEASONS:
        sel = [x - 1 for x in mm]
        print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(B, m, o, sel)} | {ratio(A, m, o, sel)} |')

# Third network, north only: DWD monthly grid (LINET), 2019-2025, cells at or north of
# 46 N, compared with WGLC on the same quarter-degree cells and years.
if len(sys.argv) > 3:
    import glob, gzip
    D = np.zeros((7, 12, ny, nx))
    files = sorted(glob.glob(sys.argv[3] + '/LInumsum*.nc.gz'))
    for p in files:
        ym = p[-12:-6]; y, mo = int(ym[:4]), int(ym[4:])
        if not 2019 <= y <= 2025:
            continue
        ds2 = netCDF4.Dataset('month', memory=gzip.open(p).read())
        dla, dlo = np.array(ds2['lat'][:]), np.array(ds2['lon'][:])
        cnt = np.ma.filled(ds2['LInum'][0], 0).astype(float)
        ii = ((dla - s) * 4).astype(int); jj = ((dlo - w) * 4).astype(int)
        keep_i = (ii >= 0) & (ii < ny); keep_j = (jj >= 0) & (jj < nx)
        sub = cnt[np.ix_(keep_i, keep_j)]
        np.add.at(D[y - 2019, mo - 1], np.ix_(ii[keep_i], jj[keep_j]), sub)
    north = ok & (Y >= 46.0)
    print('DWD files read:', len(files), '| quarter-degree cells at or north of 46 N:', int(north.sum()),
          'of', int(ok.sum()), '| DWD counted strokes there 2019-2025:', round(float(tot(D, north))),
          '| WGLC there:', round(float(tot(A, north))), '| FLASHMAP ground there:', round(float(tot(B, north))))
    a2, b2 = D.sum((0, 1))[north], A.sum((0, 1))[north]
    print('DWD and WGLC rank the northern cells alike? rank correlation',
          round(float(np.corrcoef(a2.argsort().argsort(), b2.argsort().argsort())[0, 1]), 2))
    print('| Cells (north of 46 N only) | Season | Cells | Other cells | DWD | Range | WGLC, same cells and years | Range |\n|---|---|---|---|---|---|---|---|')
    for name, m, o in ((f'Mean height at least {HIGH} m, against lower', high, ok & ~high),
                       ('Jura, against the under-700 m land', jura, low),
                       ('Named Alps pooled, against the rest', alps, ok & ~alps),
                       ('Pooled big lakes, against the rest', lakes, ok & ~lakes),
                       ('Plateau, against the other under-700 m land', plateau, low & ~plateau)):
        m, o = m & north, o & north
        if m.sum() == 0:
            print(f'| {name} | no quarter-degree cells | 0 | {o.sum()} | - | - | - | - |'); continue
        for season, mm in SEASONS:
            sel = [x - 1 for x in mm]
            print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(D, m, o, sel)} | {ratio(A, m, o, sel)} |')
