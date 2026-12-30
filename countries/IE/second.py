"""Ireland: the second and third networks on quarter-degree cells, season by season.
Needs netCDF4, numpy, matplotlib.
usage: python3 second.py strokes.csv wglc_timeseries_05m_monthly.nc FLASHMAP_Daily_CG_Strokes_2019_2025.nc
  strokes   the ATDnet file fetch.py writes (Met Eireann / UK Met Office, OGL v3.0)
  WGLC      https://zenodo.org/records/20277101 , CC BY-SA 4.0 (stricter of its
            record field CC BY and its text/README CC BY-SA, as in VE, CY, ME,
            GR, IT and FR): monthly 5 arc-minute cells, cloud and ground together
  FLASHMAP  https://zenodo.org/records/18925362 , CC BY 4.0 in record and file,
            CC BY-SA in its README: ground strokes per day on cells of
            0.25 degree, 2019-2025, from Vaisala's GLD360 network
The DWD monthly lightning grid used as a third network for Italy and France
covers 5-15 E, 46-56 N, so it does not reach Ireland at all and is not used.
FLASHMAP's lat and lon are the south-west CORNERS of its cells (they run from
-90 to 89.75). Reading them as centres moves the map by half a cell. Three
WGLC cells fit exactly in one of these, and the ATDnet strokes are counted
into the same cells, so all three networks are compared on the same ground
and the same years, 2019-2025. A cell counts as country if its centre is
inside the border, and it is high or low by the 0.1 degree cells of
elevation.csv whose centres lie in it; cells with fewer than three of those
are left out of the group tests. The range, coast, lough and plain groups use
the same boxes and thresholds as test.py, on the quarter-degree cells' mean
elevation; coast cells are quarter-degree land cells with a sea cell among
their four neighbours, sea being cells inside no country outline and
connected to the edge of the box. The range (95 %) comes from resampling the
seven years 2,000 times. Quarter-degree cells are about 28 by 17 km here, so
a group with few of them rests on coarse cells and is stated as such."""
import calendar
import csv
import math
import os
import sys

import netCDF4
import numpy as np
from matplotlib.path import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS

CC = 'IE'
HIGH = 200
E = 1e-6
SEASONS = (('All year', range(1, 13)), ('June to August', (6, 7, 8)),
           ('September to November', (9, 10, 11)),
           ('December to February', (12, 1, 2)), ('March to May', (3, 4, 5)))
P = np.concatenate([np.array(r) for r in BORDERS[CC]['rings']])
w, s = np.floor(P.min(0) * 4) / 4
e, n = np.ceil(P.max(0) * 4) / 4
ny, nx = int(round((n - s) * 4)), int(round((e - w) * 4))
S, W = s + np.arange(ny) / 4, w + np.arange(nx) / 4
X, Y = np.meshgrid(W + .125, S + .125)
land = np.zeros(X.shape, bool)
for r in BORDERS[CC]['rings']:
    land |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))

# ATDnet strokes into (year, month, lat, lon) quarter-degree cells, 2019-2025.
A = np.zeros((7, 12, ny, nx))
for r in csv.DictReader(open(sys.argv[1])):
    y, m = int(r['time_utc'][:4]), int(r['time_utc'][5:7])
    if not 2019 <= y <= 2025 or r['kind'] == 'cloud':
        continue
    i = int(np.floor((float(r['lat']) - s) * 4)); j = int(np.floor((float(r['lon']) - w) * 4))
    if 0 <= i < ny and 0 <= j < nx:
        A[y - 2019, m - 1, i, j] += 1

# WGLC monthly density turned back into strokes, three cells to a quarter cell.
B = np.zeros((7, 12, ny, nx))
ds = netCDF4.Dataset(sys.argv[2])
lat, lon = np.array(ds['lat'][:]), np.array(ds['lon'][:])
i0 = np.where((lat > s) & (lat < n))[0]; j0 = np.where((lon > w) & (lon < e))[0]
t = netCDF4.num2date(ds['time'][:], ds['time'].units)
dens = np.ma.filled(ds['density'][:, i0[0]:i0[-1] + 1, j0[0]:j0[-1] + 1], 0).astype(float)
la, lo = lat[i0], lon[j0]
h = 1 / 24
area = 6371.0088 ** 2 * math.radians(2 * h) * \
    (np.sin(np.radians(la + h)) - np.sin(np.radians(la - h)))
for k, d in enumerate(t):
    if 2019 <= d.year <= 2025:
        cnt = dens[k] * calendar.monthrange(d.year, d.month)[1] * area[:, None]
        np.add.at(B[d.year - 2019, d.month - 1],
                  np.ix_(((la - s) * 4).astype(int), ((lo - w) * 4).astype(int)), cnt)

# FLASHMAP daily ground strokes, lat/lon read as south-west corners.
C = np.zeros((7, 12, ny, nx))
ds = netCDF4.Dataset(sys.argv[3])
i = int(np.argmin(abs(np.array(ds['lat'][:]) - s)))
j = int(np.argmin(abs(np.array(ds['lon'][:]) - w)))
t = netCDF4.num2date(ds['time'][:], ds['time'].units)
for v in ('CG_positive_stroke_count', 'CG_negative_stroke_count'):
    for a in range(0, len(t), 285):
        q = np.nan_to_num(np.ma.filled(ds[v][a:a + 285, i:i + ny, j:j + nx], 0))
        for d, z in zip(t[a:a + 285], q):
            C[d.year - 2019, d.month - 1] += z

el, sh, c = np.zeros(X.shape), np.zeros(X.shape), np.zeros(X.shape)
for r in csv.DictReader(open(f'{HERE}/elevation.csv')):
    a, b = int((float(r['lat_south']) + .05 - s) * 4), int((float(r['lon_west']) + .05 - w) * 4)
    if 0 <= a < ny and 0 <= b < nx:
        el[a, b] += float(r['mean_elev_m']); sh[a, b] += float(r['land_share']); c[a, b] += 1
ok = land & (c >= 3)
el, sh = el / np.maximum(c, 1), sh / np.maximum(c, 1)
print(CC, 'quarter-degree cells:', int(land.sum()), '| with height known:', int(ok.sum()))
tot = lambda G, m: G[..., m].sum()
for nm, G, H in (('ATDnet over FLASHMAP ground', A, C),
                 ('WGLC over FLASHMAP ground', B, C),
                 ('ATDnet over WGLC', A, B)):
    print(nm, 'strokes, 2019-2025:', round(tot(G, land) / tot(H, land), 2),
          '| by year', [float(round(tot(G[y], land) / tot(H[y], land), 2))
                        for y in range(7)])
    print(nm, 'by calendar month',
          [float(round(tot(G[:, m], land) / max(tot(H[:, m], land), 1), 2))
           for m in range(12)])
for nm, G in (('ATDnet', A), ('WGLC', B), ('FLASHMAP', C)):
    print(nm, 'share of the strokes by calendar month %',
          [float(round(100 * tot(G[:, m], land) / tot(G, land), 1)) for m in range(12)],
          '| strokes per km2 a year', round(tot(G, land) / KM2[land].sum() / 7, 3),
          '| counted strokes', round(float(tot(G, land))))
for nm, G, H in (('ATDnet and FLASHMAP', A, C), ('WGLC and FLASHMAP', B, C),
                 ('ATDnet and WGLC', A, B)):
    a, b = G.sum((0, 1))[land], H.sum((0, 1))[land]
    print('do', nm, 'rank the cells alike? rank correlation',
          round(float(np.corrcoef(a.argsort().argsort(), b.argsort().argsort())[0, 1]), 2))
for lab, reg in (('south of 52.5 N', Y < 52.5), ('52.5 to 53.5 N', (Y >= 52.5) & (Y < 53.5)),
                 ('north of 53.5 N', Y >= 53.5),
                 ('west of 9.0 W', X < -9.0), ('9.0 to 8.0 W', (X >= -9.0) & (X < -8.0)),
                 ('8.0 to 7.0 W', (X >= -8.0) & (X < -7.0)), ('east of 7.0 W', X >= -7.0)):
    m = land & reg
    print(f'{lab}: cells {int(m.sum())} | ATDnet/FLASHMAP {tot(A, m) / tot(C, m):.2f} | '
          f'WGLC/FLASHMAP {tot(B, m) / tot(C, m):.2f}')
for nm, G in (('ATDnet', A), ('FLASHMAP', C), ('WGLC', B)):
    d = G.sum((0, 1)) / KM2 / 7
    q = np.unravel_index(np.where(land, d, 0).argmax(), d.shape)
    print(nm, f'north of 53.5 N {tot(G, land & (Y >= 53.5)) / KM2[land & (Y >= 53.5)].sum() / 7:.3f}, '
          f'south {tot(G, land & (Y < 53.5)) / KM2[land & (Y < 53.5)].sum() / 7:.3f} '
          f'strokes per km2 a year | busiest cell centre {Y[q]:.3f} N, {X[q]:.3f} E')

high = ok & (el >= HIGH)
def box(la0, la1, lo0, lo1):
    return ok & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)

wicklow = box(52.8, 53.35, -6.65, -5.95) & (el >= HIGH)
kerry = box(51.85, 52.35, -10.0, -9.25) & (el >= HIGH)
galtee = box(52.25, 52.55, -8.35, -7.85) & (el >= HIGH)
comeragh = box(52.15, 52.45, -7.85, -7.35) & (el >= HIGH)
connemara = box(53.35, 53.75, -10.0, -9.25) & (el >= HIGH)
nephin = box(53.8, 54.25, -9.85, -9.15) & (el >= HIGH)
donegal = box(54.55, 55.15, -8.45, -7.65) & (el >= HIGH)
ranges = wicklow | kerry | galtee | comeragh | connemara | nephin | donegal
corrib = box(53.35, 53.65, -9.45, -9.0)
mask = box(53.55, 53.8, -9.5, -9.2)
derg = box(52.75, 53.15, -8.55, -8.2)
ree = box(53.4, 53.75, -8.1, -7.85)
lakes = corrib | mask | derg | ree
lowland = ok & (el < 100)
midland = box(53.0, 53.7, -8.6, -7.0) & (el < 100)
border_plain = box(54.3, 54.7, -6.95, -6.15) & (el < 100)
plains = midland | border_plain
north = ok & (Y >= 53.5)
west = ok & (X <= -8.0)
pts = np.c_[X.ravel(), Y.ravel()]
any_land = np.zeros(len(pts), bool)
for b in BORDERS.values():
    for r in b['rings']:
        r = np.array(r)
        if r[:, 0].max() < W[0] or r[:, 0].min() > W[-1] + .25 or \
           r[:, 1].max() < S[0] or r[:, 1].min() > S[-1] + .25:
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
atlantic = coast & (X <= -8.5)
irish_sea = coast & (X >= -6.7)
inland = ok & ~coast
print('quarter-degree group cells: high', int(high.sum()), 'Wicklow', int(wicklow.sum()),
      'Kerry', int(kerry.sum()), 'Galtee', int(galtee.sum()),
      'Comeragh', int(comeragh.sum()), 'Connemara', int(connemara.sum()),
      'Nephin', int(nephin.sum()), 'Donegal', int(donegal.sum()),
      'pooled ranges', int(ranges.sum()), 'coast', int(coast.sum()),
      'Atlantic coast', int(atlantic.sum()), 'Irish Sea coast', int(irish_sea.sum()),
      'Corrib', int(corrib.sum()), 'Mask', int(mask.sum()), 'Derg', int(derg.sum()),
      'Ree', int(ree.sum()), 'pooled loughs', int(lakes.sum()),
      'Midland plain', int(midland.sum()), 'border plain', int(border_plain.sum()),
      'pooled plains', int(plains.sum()), 'north', int(north.sum()),
      'west', int(west.sum()), 'lowland', int(lowland.sum()))
RNG = np.random.default_rng(1)
pick = RNG.multinomial(7, np.full(7, 1 / 7), 2000)

def ratio(G, m, o, sel):
    p, q = (G[:, sel][..., x].sum((1, 2)) / KM2[x].sum() for x in (m, o))
    with np.errstate(divide='ignore', invalid='ignore'):
        rr = (pick @ p) / (pick @ q)
    lo, hi = np.percentile(rr[np.isfinite(rr)], [2.5, 97.5])
    return f'{p.sum() / q.sum():.2f} | {lo:.2f}-{hi:.2f}'

print('| Cells | Season | Cells | Other cells | ATDnet | Range | FLASHMAP | Range | '
      'WGLC, same cells and years | Range |')
print('|---|---|---|---|---|---|---|---|---|---|')
for name, m, o in ((f'Mean height at least {HIGH} m, against lower', high, ok & ~high),
                   ('Wicklow, against the under-100 m land', wicklow, lowland),
                   ('Kerry, against the under-100 m land', kerry, lowland),
                   ('Galtee, against the under-100 m land', galtee, lowland),
                   ('Comeragh, against the under-100 m land', comeragh, lowland),
                   ('Connemara, against the under-100 m land', connemara, lowland),
                   ('Nephin, against the under-100 m land', nephin, lowland),
                   ('Donegal, against the under-100 m land', donegal, lowland),
                   ('Named ranges pooled, against the rest', ranges, ok & ~ranges),
                   ('Coast cells, against the inland', coast, inland),
                   ('Atlantic coast, against the western inland', atlantic,
                    inland & (X <= -8.5)),
                   ('Irish Sea coast, against the eastern inland', irish_sea,
                    inland & (X >= -6.7)),
                   ('Lough Corrib, against the rest', corrib, ok & ~corrib),
                   ('Lough Mask, against the rest', mask, ok & ~mask),
                   ('Lough Derg, against the rest', derg, ok & ~derg),
                   ('Lough Ree, against the rest', ree, ok & ~ree),
                   ('Pooled big loughs, against the rest', lakes, ok & ~lakes),
                   ('Midland plain, against the other under-100 m land', midland,
                    lowland & ~midland),
                   ('Border plain, against the other under-100 m land', border_plain,
                    lowland & ~border_plain),
                   ('Pooled plains, against the other under-100 m land', plains,
                    lowland & ~plains),
                   ('North of 53.5 N, against the south', north, ok & ~north),
                   ('West of 8.0 W, against the east', west, ok & ~west)):
    if m.sum() == 0:
        print(f'| {name} | no quarter-degree cells | 0 | {o.sum()} | - | - | - | - | - | - |')
        continue
    for season, mm in SEASONS:
        sel = [x - 1 for x in mm]
        print(f'| {name} | {season} | {m.sum()} | {o.sum()} | {ratio(A, m, o, sel)} | '
              f'{ratio(C, m, o, sel)} | {ratio(B, m, o, sel)} |')
