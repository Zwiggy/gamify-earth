"""France: the second network on quarter-degree cells, season by season, and the DWD grid in the east and north. Needs netCDF4, numpy, matplotlib.
usage: python3 second.py wglc_timeseries_05m_monthly.nc FLASHMAP_Daily_CG_Strokes_2019_2025.nc [dwd-folder]
  WGLC      https://zenodo.org/records/20277101 , CC BY-SA 4.0 (the file wglc.py keeps)
  FLASHMAP  https://zenodo.org/records/18925362 , CC BY 4.0: ground strokes per day on cells of 0.25 degree, 2019-2025
  DWD       https://opendata.dwd.de/climate_environment/CDC/grids_europe/monthly/lightning/ , CC BY 4.0:
            monthly counts on cells of 0.05 degree covering 5-15 E, 46-56 N (countries/DE), so for
            France only the east and north, east of 5 E and north of 46 N; dwd-folder holds
            LInumsumYYYYMM.nc.gz for 2019-2025. Its years cannot be compared with each other
            (countries/DE/quality.md), so it is used only for the shape of the map within
            2019-2025, on the same cells as WGLC.
FLASHMAP's lat and lon are the south-west CORNERS of its cells (they run from -90 to 89.75). Reading them as centres moves the map
by half a cell. Three WGLC cells fit exactly in one of these, so both networks are compared on the same ground and the same years.
A cell counts as country if its centre is inside a metropolitan ring of the border (mainland, Corsica, Ile d'Oleron; the
overseas rings in the outline as drawn are outside this box, see quality.md), and it is high or low by the 0.1 degree cells of
elevation.csv whose centres lie in it. The range, coast, island, lake and plain groups use the same boxes
and thresholds as test.py, on the quarter-degree cells' mean elevation; Corsica is its own border ring, as in test.py;
coast cells are quarter-degree land cells with a sea cell among their four neighbours, sea being cells inside no country
outline and connected to the edge of the box, split into Mediterranean, Atlantic (Channel and North Sea coast included)
and Corsican coast as in test.py. The range (95 %) comes from resampling the seven years 2,000 times."""

import csv, os, sys
import numpy as np
from matplotlib.path import Path
import netCDF4
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from wglc import read
from wglc_grid import metro_rings
CC = 'FR'
HIGH = 1000
E = 1e-6
SEASONS = (('All year', range(1, 13)), ('June to August', (6, 7, 8)), ('September to November', (9, 10, 11)), ('December to February', (12, 1, 2)), ('March to May', (3, 4, 5)))
rings = metro_rings()
P = np.concatenate([np.array(r) for r in rings])
w, s = np.floor(P.min(0) * 4) / 4
e, n = np.ceil(P.max(0) * 4) / 4
ny, nx = int(round((n - s) * 4)), int(round((e - w) * 4))
S, W = s + np.arange(ny) / 4, w + np.arange(nx) / 4
X, Y = np.meshgrid(W + .125, S + .125)
land = np.zeros(X.shape, bool)
for r in rings:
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
for lab, reg in (('south of 44.0 N', Y < 44.0), ('44.0 to 46.5 N', (Y >= 44.0) & (Y < 46.5)),
                 ('46.5 to 49.0 N', (Y >= 46.5) & (Y < 49.0)), ('north of 49.0 N', Y >= 49.0),
                 ('west of 0.0 E', X < 0.0), ('0.0 to 3.0 E', (X >= 0.0) & (X < 3.0)),
                 ('3.0 to 6.0 E', (X >= 3.0) & (X < 6.0)), ('east of 6.0 E', X >= 6.0),
                 ('Corsica box', (Y < 43.2) & (X > 8.0))):
    m = land & reg
    print(f'WGLC/FLASHMAP {lab}: {tot(A, m) / tot(B, m):.2f} | cells {int(m.sum())}')
mid = 46.5
for nm, G in (('FLASHMAP', B), ('WGLC', A)):
    d = G.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'north of {mid} N {d[land & (Y >= mid)].mean():.2f}, south {d[land & (Y < mid)].mean():.2f} strokes per km2 a year | busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E')
high = ok & (el >= HIGH)
def box(la0, la1, lo0, lo1):
    return ok & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)
pyrenees = box(42.3, 43.4, -1.9, 3.3) & (el >= HIGH)
alps = box(43.9, 46.5, 5.7, 7.9) & (el >= HIGH)
massif = box(43.4, 46.9, 1.8, 4.9) & (el >= 600)
jura = box(46.5, 47.8, 5.0, 6.9) & (el >= 600)
vosges = box(47.8, 48.9, 6.6, 7.6) & (el >= 600)
ranges = pyrenees | alps | massif | jura | vosges
geneva = box(46.2, 46.55, 6.05, 6.95)
annecy = box(45.75, 46.0, 6.1, 6.35)
bourget = box(45.6, 45.85, 5.8, 6.0)
der = box(48.5, 48.65, 4.65, 4.85)
serre = box(44.45, 44.65, 6.25, 6.55)
lakes = geneva | annecy | bourget | der | serre
low = ok & (el < 300)
n_plain = box(48.0, 50.6, -0.5, 5.5) & (el < 200)
landes = box(43.4, 45.6, -1.6, 0.3) & (el < 200)
plains = n_plain | landes
north = ok & (Y >= 46.5)
# Mainland and Corsica from their own metropolitan border rings, same rule as test.py.
pts = np.c_[X.ravel(), Y.ravel()]
ring_masks = [Path(r).contains_points(pts).reshape(X.shape) & ok for r in rings]
mainland = ring_masks[int(np.argmax([len(r) for r in rings]))]
corsica = np.zeros(X.shape, bool)
for r, m in zip(rings, ring_masks):
    r = np.array(r)
    if r[:, 1].max() < 43.2 and r[:, 0].min() > 8.0:
        corsica |= m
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
med_coast = coast & mainland & (Y < 43.9) & (X > 2.9)
atl_coast = coast & mainland & ~med_coast
print('quarter-degree group cells: high', int(high.sum()), 'Pyrenees', int(pyrenees.sum()),
      'French Alps', int(alps.sum()), 'Massif Central', int(massif.sum()),
      'Jura', int(jura.sum()), 'Vosges', int(vosges.sum()),
      'pooled ranges', int(ranges.sum()), 'coast', int(coast.sum()),
      'Atlantic coast', int(atl_coast.sum()), 'Mediterranean coast', int(med_coast.sum()),
      'Corsica', int(corsica.sum()), 'mainland', int(mainland.sum()),
      'Lake Geneva', int(geneva.sum()), 'Lake Annecy', int(annecy.sum()),
      'Lake Bourget', int(bourget.sum()), 'Lake Der-Chantecoq', int(der.sum()),
      'Lake Serre-Poncon', int(serre.sum()), 'pooled lakes', int(lakes.sum()),
      'northern plain', int(n_plain.sum()), 'Landes plain', int(landes.sum()),
      'pooled plains', int(plains.sum()), 'north', int(north.sum()), 'low', int(low.sum()))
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
                   ('Pyrenees, against the under-300 m land', pyrenees, low),
                   ('French Alps, against the under-300 m land', alps, low),
                   ('Massif Central, against the under-300 m land', massif, low),
                   ('Jura, against the under-300 m land', jura, low),
                   ('Vosges, against the under-300 m land', vosges, low),
                   ('Named ranges pooled, against the rest', ranges, ok & ~ranges),
                   ('Coast cells, against the inland', coast, ok & ~coast),
                   ('Atlantic coast, against the inland', atl_coast, ok & ~coast),
                   ('Mediterranean coast, against the inland', med_coast, ok & ~coast),
                   ('Corsica, against the mainland', corsica, mainland),
                   ('Lake Geneva, against the rest', geneva, ok & ~geneva),
                   ('Lake Annecy, against the rest', annecy, ok & ~annecy),
                   ('Lake Bourget, against the rest', bourget, ok & ~bourget),
                   ('Lake Der-Chantecoq, against the rest', der, ok & ~der),
                   ('Lake Serre-Poncon, against the rest', serre, ok & ~serre),
                   ('Pooled big lakes, against the rest', lakes, ok & ~lakes),
                   ('Northern plain, against the other under-300 m land', n_plain, low & ~n_plain),
                   ('Landes plain, against the other under-300 m land', landes, low & ~landes),
                   ('Pooled plains, against the other under-300 m land', plains, low & ~plains),
                   ('North of 46.5 N, against the south', north, ok & ~north)):
    if m.sum() == 0:
        print(f'| {name} | no quarter-degree cells | 0 | {o.sum()} | - | - | - | - |')
        continue
    for season, mm in SEASONS:
        sel = [x - 1 for x in mm]
        print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(B, m, o, sel)} | {ratio(A, m, o, sel)} |')

# Third network, east and north only: DWD monthly grid (LINET), 2019-2025, cells whose
# centre is east of 5 E and north of 46 N, compared with WGLC on the same cells.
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
    east_dwd = ok & (X > 5.0) & (Y > 46.0)
    print('DWD files read:', len(files), '| quarter-degree cells east of 5 E and north of 46 N:', int(east_dwd.sum()),
          'of', int(ok.sum()), '| DWD counted strokes there 2019-2025:', round(float(tot(D, east_dwd))),
          '| WGLC there:', round(float(tot(A, east_dwd))), '| FLASHMAP ground there:', round(float(tot(B, east_dwd))))
    a2, b2 = D.sum((0, 1))[east_dwd], A.sum((0, 1))[east_dwd]
    print('DWD and WGLC rank the eastern and northern cells alike? rank correlation',
          round(float(np.corrcoef(a2.argsort().argsort(), b2.argsort().argsort())[0, 1]), 2))
    c2 = B.sum((0, 1))[east_dwd]
    print('DWD and FLASHMAP rank the eastern and northern cells alike? rank correlation',
          round(float(np.corrcoef(a2.argsort().argsort(), c2.argsort().argsort())[0, 1]), 2))
    dd = D.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(east_dwd, dd, 0).argmax(), dd.shape)
    print('DWD busiest eastern/northern cell centre', round(float(Y[q]), 3), 'N,', round(float(X[q]), 3),
          'E,', round(float(dd[q]), 2), 'strokes per km2 a year')
    print('| Cells (east of 5 E, north of 46 N only) | Season | Cells | Other cells | DWD | Range | WGLC, same cells and years | Range |\\n|---|---|---|---|---|---|---|---|')
    for name, m, o in ((f'Mean height at least {HIGH} m, against lower', high, ok & ~high),
                       ('French Alps, against the under-300 m land', alps, low),
                       ('Jura, against the under-300 m land', jura, low),
                       ('Vosges, against the under-300 m land', vosges, low),
                       ('Named ranges pooled, against the rest', ranges, ok & ~ranges),
                       ('Coast cells, against the inland', coast, ok & ~coast),
                       ('Pooled big lakes, against the rest', lakes, ok & ~lakes),
                       ('Northern plain, against the other under-300 m land', n_plain, low & ~n_plain),
                       ('North of 46.5 N, against the south', north, ok & ~north)):
        m, o = m & east_dwd, o & east_dwd
        if m.sum() == 0 or o.sum() == 0:
            print(f'| {name} | no quarter-degree cells | {m.sum()} | {o.sum()} | - | - | - | - |'); continue
        for season, mm in SEASONS:
            sel = [x - 1 for x in mm]
            print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(D, m, o, sel)} | {ratio(A, m, o, sel)} |')
