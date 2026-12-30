"""Ukraine: the second network on quarter-degree cells, season by season, with the neighbour strips beside it. Needs netCDF4, numpy, matplotlib.
usage: python3 second.py wglc_timeseries_05m_monthly.nc FLASHMAP_Daily_CG_Strokes_2019_2025.nc
  WGLC      https://zenodo.org/records/20277101 , CC BY-SA 4.0 (the file fetch.py keeps)
  FLASHMAP  https://zenodo.org/records/18925362 , CC BY 4.0: ground strokes per day on cells of 0.25 degree, 2019-2025
FLASHMAP's lat and lon are the south-west CORNERS of its cells (they run from -90 to 89.75). Reading them as centres moves the map
by half a cell. Three WGLC cells fit exactly in one of these, so both networks are compared on the same ground and the same years.
A cell counts as country if its centre is inside the border, and it is high or low by the 0.1 degree cells of
elevation.csv whose centres lie in it. The Carpathian, coast, Dnipro, reservoir, lake, steppe, Polissia and
north-south groups use the same boxes, thresholds and river line as test.py, on the quarter-degree cells' mean
elevation, land share and centres; the paired sea cells are the quarter-degree sea cells 0.5 degrees south of the
coastal cells. The range (95 %) comes from resampling the seven years 2,000 times. The same two networks are also
compared on the quarter-degree cells inside Ukraine's bounding box that lie in Romania, Moldova, Slovakia, Hungary,
Poland and Belarus, so a network disagreement at the border can be seen. Romania, Hungary, Poland and Belarus are
already lit from other sources; Moldova and Slovakia are not on the board yet.
War and data quality, stated plainly: this country has been at war since 2022, and that is a data-quality
question here, nothing else. Explosions and artillery are unlikely to mimic the electromagnetic signatures of
cloud-to-ground strokes, so false positives from them are not expected; but sensor, power, coverage and
detection-efficiency changes since 2022 are possible in any ground network that hears Ukraine, so the counts,
the WGLC-over-FLASHMAP ratio and the headline ratios are also shown split 2019-2021 against 2022-2025, by region,
and a quiet east or south in the later years is not read as climate alone. The border outline is taken as drawn,
the whole of it: east to 40.13 E including the Donbas, and in the 33-35 E stretch stopping at the Crimean
isthmus at about 45.7-46.2 N, so the Crimean peninsula south of that line is not inside the outline as drawn.
No cell is added or removed by hand."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
import netCDF4
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
CC = 'UA'
HIGH = 500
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
        rr = np.array(r)
        if rr[:, 0].max() < w or rr[:, 0].min() > e or rr[:, 1].max() < s or rr[:, 1].min() > n:
            continue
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
print('share of the strokes by calendar month, WGLC %', [float(round(100 * tot(A[:, m], land) / tot(A, land), 1)) for m in range(12)])
print('strokes per km2 a year: WGLC', round(tot(A, land) / KM2[land].sum() / 7, 2), 'FLASHMAP', round(tot(B, land) / KM2[land].sum() / 7, 2))
a, b = A.sum((0, 1))[land], B.sum((0, 1))[land]
ra, rb = a.argsort().argsort(), b.argsort().argsort()
print('do the two rank the cells alike? rank correlation', round(np.corrcoef(ra, rb)[0, 1], 2))
for cc in ('RO', 'MD', 'SK', 'HU', 'PL', 'BY'):
    m = inside(cc)
    if m.sum():
        print(f'neighbour {cc} inside the bounding box: quarter-degree cells {int(m.sum())} | '
              f'WGLC over FLASHMAP {tot(A, m) / tot(B, m):.2f} | strokes per km2 a year WGLC '
              f'{tot(A, m) / KM2[m].sum() / 7:.2f} FLASHMAP {tot(B, m) / KM2[m].sum() / 7:.2f}')
for lab, reg in (('south of 47.0 N', Y < 47.0), ('47.0 to 49.0 N', (Y >= 47.0) & (Y < 49.0)), ('49.0 to 51.0 N', (Y >= 49.0) & (Y < 51.0)), ('north of 51.0 N', Y >= 51.0),
                 ('west of 27.0 E', X < 27.0), ('27.0 to 31.0 E', (X >= 27.0) & (X < 31.0)), ('31.0 to 35.0 E', (X >= 31.0) & (X < 35.0)), ('east of 35.0 E', X >= 35.0)):
    m = land & reg
    print(f'WGLC/FLASHMAP {lab}: {tot(A, m) / tot(B, m):.2f} | cells {int(m.sum())}')
for nm, G in (('FLASHMAP', B), ('WGLC', A)):
    d = G.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'north of 50.5 N {d[land & (Y >= 50.5)].mean():.2f}, south of 47.0 N {d[land & (Y <= 47.0)].mean():.2f} strokes per km2 a year | busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E')
# War split: counts, densities and the network ratio, 2019-2021 against 2022-2025, by region.
for nm, m in (('whole country', land), ('east of 35 E', land & (X >= 35.0)), ('south of 47 N', land & (Y <= 47.0)),
              ('centre and north-west (the rest)', land & (X < 35.0) & (Y > 47.0))):
    for lab, ys in (('2019-2021', range(0, 3)), ('2022-2025', range(3, 7))):
        aa = A[list(ys)][..., m].sum(); bb = B[list(ys)][..., m].sum(); yrs = len(list(ys))
        print(f'war-split {nm} {lab}: WGLC {aa / KM2[m].sum() / yrs:.3f} per km2 a year ({round(aa)} counted) | '
              f'FLASHMAP {bb / KM2[m].sum() / yrs:.3f} per km2 a year ({round(bb)} ground strokes) | WGLC/FLASHMAP {aa / bb:.2f} | cells {int(m.sum())}')
print('counted strokes by year, WGLC', [round(float(tot(A[y], land))) for y in range(7)],
      '| FLASHMAP ground strokes by year', [round(float(tot(B[y], land))) for y in range(7)])
high = ok & (el >= HIGH)


def box(la0, la1, lo0, lo1):
    return ok & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)


def corridor(points):
    d = np.full(land.shape, 1e9)
    px, py = X * np.cos(np.radians(49.0)), Y
    for (a0, o0), (a1, o1) in zip(points, points[1:]):
        x0, y0 = o0 * np.cos(np.radians(49.0)), a0
        x1, y1 = o1 * np.cos(np.radians(49.0)), a1
        tt = np.clip(((px - x0) * (x1 - x0) + (py - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        d = np.minimum(d, np.hypot(px - (x0 + tt * (x1 - x0)), py - (y0 + tt * (y1 - y0))))
    return ok & (d <= 0.12)


DNIPRO = [(51.5, 30.6), (50.45, 30.55), (49.9, 31.4), (49.1, 32.2), (48.7, 33.6),
          (48.45, 35.0), (47.85, 35.15), (47.55, 34.4), (46.75, 33.35), (46.65, 32.6)]
carpathians = box(47.8, 49.7, 22.0, 26.3) & (el >= 500)
dnipro = corridor(DNIPRO)
reservoirs = np.zeros(land.shape, bool)
for bb in ((50.75, 51.05, 30.45, 30.75), (49.75, 50.05, 31.35, 31.65), (49.05, 49.3, 32.35, 32.95),
           (48.65, 48.9, 34.15, 34.85), (48.0, 48.35, 35.05, 35.35),
           (46.75, 47.15, 33.35, 34.05), (47.15, 47.55, 34.05, 34.75)):
    reservoirs |= box(*bb)
kremenchuk = box(49.05, 49.3, 32.35, 32.95)
lakes = box(51.45, 51.65, 23.8, 24.1) | box(45.35, 45.75, 28.65, 29.15) | box(45.55, 45.85, 29.55, 29.85)
steppe = box(45.5, 47.3, 28.5, 39.8) & (el < 150)
polissia = box(50.9, 52.4, 23.0, 33.0) & (el < 200)
north = ok & (Y >= 50.5 - E); south = ok & (Y <= 47.0 + E)
west = ok & (X < 27.0); east = ok & (X >= 35.0)
anyland = np.zeros(land.shape, bool)
for cc, bb in BORDERS.items():
    pts = np.array([p for r in bb['rings'] for p in r])
    if pts[:, 0].max() < w or pts[:, 0].min() > e or pts[:, 1].max() < s or pts[:, 1].min() > n:
        continue
    anyland |= inside(cc)
coast_all = ok & (sh < 0.9) & (Y <= 47.2 + E) & (X >= 28.0 - E)
coast = np.zeros(land.shape, bool); sea = np.zeros(land.shape, bool)
for i, j in zip(*coast_all.nonzero()):
    if i >= 2 and not anyland[i - 2, j] and not sea[i - 2, j]:
        coast[i, j] = True; sea[i - 2, j] = True
print('quarter-degree group cells: high', int(high.sum()), 'Carpathians', int(carpathians.sum()),
      'coast', int(coast.sum()), 'paired sea', int(sea.sum()), 'Dnipro', int(dnipro.sum()),
      'reservoirs', int(reservoirs.sum()), 'Kremenchuk', int(kremenchuk.sum()),
      'lakes', int(lakes.sum()), 'steppe', int(steppe.sum()), 'Polissia', int(polissia.sum()),
      'north', int(north.sum()), 'south', int(south.sum()), 'west', int(west.sum()), 'east', int(east.sum()))
RNG = np.random.default_rng(1)
pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)


def ratio(G, m, o, sel):
    p, q = (G[:, sel][..., x].sum((1, 2)) / KM2[x].sum() for x in (m, o))
    lo, hi = np.percentile((pick @ p) / np.maximum(pick @ q, 1e-9), [2.5, 97.5])
    return f'{p.sum() / q.sum():.2f} | {lo:.2f}-{hi:.2f}'


GROUPS = ((f'Mean height at least {HIGH} m, against lower', high, ok & ~high),
          ('Carpathians, against the rest', carpathians, ok & ~carpathians),
          ('Coast, against paired sea 0.5 degrees south', coast, sea),
          ('Dnipro corridor, against the rest', dnipro, ok & ~dnipro),
          ('Kremenchuk reservoir, against the rest', kremenchuk, ok & ~kremenchuk),
          ('Pooled Dnipro reservoirs, against the rest', reservoirs, ok & ~reservoirs),
          ('Pooled lakes, against the rest', lakes, ok & ~lakes),
          ('Southern steppe, against the other under-150 m land', steppe, ok & (el < 150) & ~steppe),
          ('Polissia, against the rest', polissia, ok & ~polissia),
          ('North, against the south', north, south),
          ('West, against the east', west, east))
print('| Cells | Season | Cells | Other cells | FLASHMAP | Range | WGLC, same cells and years | Range |\n|---|---|---|---|---|---|---|---|')
for name, m, o in GROUPS:
    if m.sum() == 0:
        print(f'| {name} | no quarter-degree cells | 0 | {o.sum()} | - | - | - | - |')
        continue
    for season, mm in SEASONS:
        sel = [x - 1 for x in mm]
        print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(B, m, o, sel)} | {ratio(A, m, o, sel)} |')
# War split of the headline ratios in both networks, pooled, no range: three years against four.
for name, m, o in GROUPS:
    if m.sum() == 0:
        continue
    out = []
    for lab, ys in (('2019-2021', range(0, 3)), ('2022-2025', range(3, 7))):
        for nm, G in (('FLASHMAP', B), ('WGLC', A)):
            p = G[list(ys)][..., m].sum() / KM2[m].sum(); q = G[list(ys)][..., o].sum() / KM2[o].sum()
            out.append(f'{lab} {nm} {p / q:.2f}')
    print(f'war-split ratio {name}: ' + ' | '.join(out))
