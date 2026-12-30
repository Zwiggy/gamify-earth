"""Czechia: the second network on quarter-degree cells, season by season, and the DWD grid in the west. Needs netCDF4, numpy, matplotlib.
usage: python3 second.py wglc_timeseries_05m_monthly.nc FLASHMAP_Daily_CG_Strokes_2019_2025.nc [dwd-folder]
  WGLC      https://zenodo.org/records/20277101 , CC BY-SA 4.0 (the file fetch.py keeps)
  FLASHMAP  https://zenodo.org/records/18925362 , CC BY 4.0: ground strokes per day on cells of 0.25 degree, 2019-2025
  DWD       https://opendata.dwd.de/climate_environment/CDC/grids_europe/monthly/lightning/ , CC BY 4.0:
            monthly counts on cells of 0.05 degree covering 5-15 E, 46-56 N (countries/DE), so for
            Czechia only the west, up to 15 E; dwd-folder holds LInumsumYYYYMM.nc.gz for 2019-2025.
            Its years cannot be compared with each other (countries/DE/quality.md), so it is used
            only for the shape of the map within 2019-2025, on the same cells as WGLC.
FLASHMAP's lat and lon are the south-west CORNERS of its cells (they run from -90 to 89.75). Reading them as centres moves the map
by half a cell. Three WGLC cells fit exactly in one of these, so both networks are compared on the same ground and the same years.
A cell counts as country if its centre is inside the border, and it is high or low by the 0.1 degree cells of
elevation.csv whose centres lie in it. The range, reservoir and lowland groups use the same boxes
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
CC = 'CZ'
HIGH = 750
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
for lab, reg in (('south of 49.3 N', Y < 49.3), ('49.3 to 50.0 N', (Y >= 49.3) & (Y < 50.0)), ('north of 50.0 N', Y >= 50.0),
                 ('west of 14.5 E', X < 14.5), ('14.5 to 16.5 E', (X >= 14.5) & (X < 16.5)), ('east of 16.5 E', X >= 16.5)):
    m = land & reg
    print(f'WGLC/FLASHMAP {lab}: {tot(A, m) / tot(B, m):.2f} | cells {int(m.sum())}')
mid = 15.8
for nm, G in (('FLASHMAP', B), ('WGLC', A)):
    d = G.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'west of {mid} E {d[land & (X < mid)].mean():.2f}, east {d[land & (X >= mid)].mean():.2f} strokes per km2 a year | busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E')
high = ok & (el >= HIGH)
def box(la0, la1, lo0, lo1):
    return ok & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)
krkonose = box(50.55, 50.95, 15.35, 16.05) & (el >= 600)
jeseniky = box(49.95, 50.25, 17.0, 17.45) & (el >= 600)
sumava = box(48.75, 49.25, 13.45, 14.35) & (el >= 600)
krusne = box(50.25, 50.75, 12.35, 13.85) & (el >= 600)
beskydy = box(49.35, 49.65, 18.15, 18.75) & (el >= 600)
ranges = krkonose | jeseniky | sumava | krusne | beskydy
lipno = box(48.55, 48.85, 13.95, 14.45)
orlik = box(49.35, 49.65, 14.05, 14.35)
nechranice = box(50.25, 50.45, 13.25, 13.55)
nove_mlyny = box(48.85, 49.0, 16.45, 16.75)
svihov = box(49.65, 49.85, 15.05, 15.35)
reservoirs = lipno | orlik | nechranice | nove_mlyny | svihov
low = ok & (el < 400)
polabi = box(50.0, 50.55, 14.3, 15.9) & (el < 300)
moravian_low = box(48.65, 49.15, 16.3, 17.5) & (el < 300)
lowlands = polabi | moravian_low
west = ok & (X < 15.8)
print('quarter-degree group cells: high', int(high.sum()), 'Krkonoše', int(krkonose.sum()),
      'Jeseníky', int(jeseniky.sum()), 'Šumava', int(sumava.sum()), 'Krušné hory', int(krusne.sum()),
      'Beskydy', int(beskydy.sum()), 'pooled ranges', int(ranges.sum()),
      'Lipno', int(lipno.sum()), 'Orlík', int(orlik.sum()), 'Nechranice', int(nechranice.sum()),
      'Nové Mlýny', int(nove_mlyny.sum()), 'Švihov', int(svihov.sum()),
      'pooled reservoirs', int(reservoirs.sum()), 'Polabí', int(polabi.sum()),
      'south Moravian low', int(moravian_low.sum()), 'pooled lowlands', int(lowlands.sum()),
      'west', int(west.sum()), 'low', int(low.sum()))
RNG = np.random.default_rng(1)
pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)


def ratio(G, m, o, sel):
    p, q = (G[:, sel][..., x].sum((1, 2)) / KM2[x].sum() for x in (m, o))
    lo, hi = np.percentile((pick @ p) / np.maximum(pick @ q, 1e-9), [2.5, 97.5])
    return f'{p.sum() / q.sum():.2f} | {lo:.2f}-{hi:.2f}'


print('| Cells | Season | Cells | Other cells | FLASHMAP | Range | WGLC, same cells and years | Range |\n|---|---|---|---|---|---|---|---|')
for name, m, o in ((f'Mean height at least {HIGH} m, against lower', high, ok & ~high),
                   ('Krkonoše, against the under-400 m land', krkonose, low),
                   ('Jeseníky, against the under-400 m land', jeseniky, low),
                   ('Šumava, against the under-400 m land', sumava, low),
                   ('Krušné hory, against the under-400 m land', krusne, low),
                   ('Beskydy, against the under-400 m land', beskydy, low),
                   ('Named ranges pooled, against the rest', ranges, ok & ~ranges),
                   ('Lipno reservoir, against the rest', lipno, ok & ~lipno),
                   ('Orlík reservoir, against the rest', orlik, ok & ~orlik),
                   ('Nechranice reservoir, against the rest', nechranice, ok & ~nechranice),
                   ('Nové Mlýny reservoir, against the rest', nove_mlyny, ok & ~nove_mlyny),
                   ('Švihov reservoir, against the rest', svihov, ok & ~svihov),
                   ('Pooled big reservoirs, against the rest', reservoirs, ok & ~reservoirs),
                   ('Polabí, against the other under-400 m land', polabi, low & ~polabi),
                   ('South Moravian lowland, against the other under-400 m land', moravian_low, low & ~moravian_low),
                   ('Pooled lowlands, against the other under-400 m land', lowlands, low & ~lowlands),
                   ('West of 15.8 E, against the east', west, ok & ~west)):
    if m.sum() == 0:
        print(f'| {name} | no quarter-degree cells | 0 | {o.sum()} | - | - | - | - |')
        continue
    for season, mm in SEASONS:
        sel = [x - 1 for x in mm]
        print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(B, m, o, sel)} | {ratio(A, m, o, sel)} |')

# Third network, west only: DWD monthly grid (LINET), 2019-2025, cells whose centre is
# west of 15 E, compared with WGLC on the same quarter-degree cells and years.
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
    north = ok & (X < 15.0)
    print('DWD files read:', len(files), '| quarter-degree cells west of 15 E:', int(north.sum()),
          'of', int(ok.sum()), '| DWD counted strokes there 2019-2025:', round(float(tot(D, north))),
          '| WGLC there:', round(float(tot(A, north))), '| FLASHMAP ground there:', round(float(tot(B, north))))
    a2, b2 = D.sum((0, 1))[north], A.sum((0, 1))[north]
    print('DWD and WGLC rank the western cells alike? rank correlation',
          round(float(np.corrcoef(a2.argsort().argsort(), b2.argsort().argsort())[0, 1]), 2))
    print('| Cells (west of 15 E only) | Season | Cells | Other cells | DWD | Range | WGLC, same cells and years | Range |\n|---|---|---|---|---|---|---|---|')
    for name, m, o in ((f'Mean height at least {HIGH} m, against lower', high, ok & ~high),
                       ('Šumava, against the under-400 m land', sumava, low),
                       ('Krušné hory, against the under-400 m land', krusne, low),
                       ('Named ranges pooled, against the rest', ranges, ok & ~ranges),
                       ('Pooled big reservoirs, against the rest', reservoirs, ok & ~reservoirs),
                       ('Polabí, against the other under-400 m land', polabi, low & ~polabi)):
        m, o = m & north, o & north
        if m.sum() == 0:
            print(f'| {name} | no quarter-degree cells | 0 | {o.sum()} | - | - | - | - |'); continue
        for season, mm in SEASONS:
            sel = [x - 1 for x in mm]
            print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(D, m, o, sel)} | {ratio(A, m, o, sel)} |')
