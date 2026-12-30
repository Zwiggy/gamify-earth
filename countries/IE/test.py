"""Ireland: do tall masts, high ground, the Atlantic or Irish Sea coast, the big
loughs or the plains draw the lightning? Needs numpy and matplotlib.
usage: python3 test.py strokes.csv   (the file fetch.py writes; sites.csv beside
this script holds the OpenStreetMap tall structures and wind turbines, see test.md)
The strokes are single ATDnet locations, typical accuracy 1-3 km, so the mast
test comes first, as AGENTS.md asks: structures of at least 150 m, 100-150 m and
50-100 m separately, and wind turbines, counted within 1, 2 and 3 km, against
the same strokes moved 3 to 8 km in random directions, 200 times. Things
closer than 0.3 km count as one site, so a stroke near a pair of chimneys is
not counted twice, and the 100-150 m and 50-100 m sites and the turbines are
kept more than 2 km from every taller site, so the bands do not share strokes.
The geography test then uses the 0.1 degree cells of the grid, about 11 by
6.6 km, so it can show a mountain range, a coastline, a large lough or a plain,
not a single hill or mast.
Questions, all picked before any figures were looked at, boxes and thresholds
fixed in advance from the map of the ranges, coast, loughs and plains: the high
ground against the low land, with Ireland's own bands (at least 300 m, then
200-300, 100-200 and 50-100 m, against the under-50 m land, pooled at least
200 m against under 200 m; no Irish cell averages anywhere near 1,000 m, so
the 1,000 m threshold of the Alpine countries would test nothing here); seven
named ranges at least 200 m, the Wicklow Mountains (cells centred 52.8-53.35 N,
6.65-5.95 W), the Kerry ranges including MacGillycuddy's Reeks (51.85-52.35 N,
10.0-9.25 W), the Galtee Mountains (52.25-52.55 N, 8.35-7.85 W), the Comeragh
and Knockmealdown Mountains (52.15-52.45 N, 7.85-7.35 W), the Connemara ranges
(53.35-53.75 N, 10.0-9.25 W), the Nephin range (53.8-54.25 N, 9.85-9.15 W) and
the Donegal ranges (54.55-55.15 N, 8.45-7.65 W), separately against the
under-100 m land and pooled against the rest of the country; the coast cells
against the inland, the Atlantic coast (coast cells centred west of 8.5 W)
against the western inland and the Irish Sea coast (coast cells centred east
of 6.7 W) against the eastern inland, the remaining coast cells between them,
and paired land against sea, as in Croatia, Slovenia and Australia; the four
big loughs against the rest of the country, their cells fixed in advance by
rectangles following each lough, shore and water cells together: Lough Corrib
(53.35-53.65 N, 9.45-9.0 W), Lough Mask (53.55-53.8 N, 9.5-9.2 W), Lough Derg
(52.75-53.15 N, 8.55-8.2 W) and Lough Ree (53.4-53.75 N, 8.1-7.85 W),
separately and pooled (Lough Neagh itself is in Northern Ireland, outside this
grid; the low border plain south of it is tested instead); two plains under
100 m, the Midland plain (53.0-53.7 N, 8.6-7.0 W) and the border plain south
of Lough Neagh (54.3-54.7 N, 6.95-6.15 W), separately and pooled against the
other under-100 m land; and the north of the country (centres at or north of
53.5 N) against the south, and the west (centres west of 8.0 W) against the
east. Coast cells are land cells with a sea cell among their four neighbours,
sea being cells inside no country outline in the repo border file and
connected to the edge of the box, fixed in advance, so the land border with
Northern Ireland does not make a coast and a sliver between simplified border
rings inland does not either. Land against sea is paired: each coast cell is
paired with the sea cell two cells away in the first of the eight compass
directions, in the fixed order north, north-east, east, south-east, south,
south-west, west, north-west, where that cell is sea, no sea cell used twice,
and chance is swapping the land and sea labels inside the pairs. The range
boxes do not overlap and the lough rectangles do not overlap.
Method: the 0.1 degree cells whose centre is inside Ireland are grouped by
their mean elevation (elevation.csv, from the Copernicus DEM, see test.md;
sampled points above sea level count as land, so the lough surfaces count too
and the sea surface is out), each band shown separately. Each group is
compared pooled and as a mean of yearly ratios, because grouping can flip a
result. The ranges (95 %) come from resampling whole years, and separately
whole storm days, 2,000 times: strokes arrive in storms, so single strokes
are not independent. Chance: the pooled-range, pooled-lough, pooled-plain and
coast outlines are each moved to every other place they fit inside the
country outline (range and maximum reported separately); fake high grounds are
same-size sets drawn from the cells under 200 m; fake pooled ranges, loughs
and plains are same-size sets matched band by band on the real group's
elevation bands (200 m and over, 100-200, 50-100, under 50 m), drawn from all
the land for the ranges (they hold most of the highest cells, so a matched set
cannot be drawn from outside them alone) and from the land outside the group
for the loughs and plains; fake coasts are same-size sets drawn from inland
cells under 100 m, the coast cells' own low band. Each fake is compared in the
same way as the real group.
Sensitivity: the main ratios are also shown without 13 July 2025, the one
day whose export is capped at 30,000 rows with almost no duplicate rows
(28,474 distinct tuples in the footprint, against 1,000-2,700 on the other
34 capped days; see quality.md), and for the two period halves
2018-2021 and 2022-2025, the high ratio north and south of 53.5 N and west and
east of 8.0 W, the pooled-range ratio north and south, and the coast ratio
north and south and west and east.
No two elevation bands overlap, so no stroke is counted twice within any
grouping. Strokes are counted in a cell by where they fall; a stroke just
outside the border in Northern Ireland or at sea is in no land cell, which is
stated in test.md rather than hidden."""
import csv
import math
import os
import sys

import numpy as np
from matplotlib.path import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS

RNG = np.random.default_rng(1)
E = 1e-6

T, LA, LO = [], [], []
for r in csv.DictReader(open(sys.argv[1])):
    if r['kind'] != 'cloud':
        T.append(r['time_utc']); LA.append(float(r['lat'])); LO.append(float(r['lon']))
LA, LO = np.array(LA), np.array(LO)
year = np.array([int(t[:4]) for t in T])
month = np.array([int(t[5:7]) for t in T])
day = np.array([t[:10] for t in T])
years = sorted(set(year.tolist()))
print('strokes in footprint', len(T), '| years', years[0], '-', years[-1],
      '| storm days with strokes', len(set(day.tolist())))

# ---- Mast positive control first, as AGENTS.md asks. ----
# Flat kilometres: equirectangular around 53.4 N, -8.2, distances right to
# well under 1 % across Ireland, far inside the 1-3 km location accuracy.
def km(lat, lon):
    return (np.asarray(lon) + 8.2) * 111.19 * math.cos(math.radians(53.4)), \
           (np.asarray(lat) - 53.4) * 111.19

fx, fy = km(LA, LO)
sites = list(csv.DictReader(open(HERE + '/sites.csv')))

def dedup(P, d=0.3):
    out = []
    for x, y in P:
        if all(math.hypot(x - a, y - b) > d for a, b in out):
            out.append((x, y))
    return np.array(out).reshape(-1, 2)

def band(lo, hi):
    return dedup([km(float(s['lat']), float(s['lon'])) for s in sites
                  if s['kind'] != 'turbine' and s['height_m']
                  and lo <= float(s['height_m']) < hi])

big = band(150, 1e9)
mid_all = band(100, 150)
low_all = band(50, 100)
turb_all = dedup([km(float(s['lat']), float(s['lon'])) for s in sites
                  if s['kind'] == 'turbine'])
def far(P, Q):
    return np.array([p for p in P if len(Q) == 0
                     or np.hypot(*(Q - p).T).min() > 2]).reshape(-1, 2)
mid = far(mid_all, big)
low_s = far(low_all, np.vstack([big, mid]))
turb = far(turb_all, np.vstack([big, mid]))
print('sites after dedup: 150 m and over', len(big), '| 100-150 m', len(mid),
      'of', len(mid_all), '| 50-100 m', len(low_s), 'of', len(low_all),
      '| turbine sites', len(turb), 'of', len(turb_all))

def near(fx, fy, order, S, r):
    hit = np.zeros(len(fx), bool)
    ys = fy[order]
    for x, y in S:
        i = order[np.searchsorted(ys, y - r):np.searchsorted(ys, y + r)]
        hit[i[(fx[i] - x) ** 2 + (fy[i] - y) ** 2 < r * r]] = True
    return hit

def mast_test(name, S, r):
    days, di = np.unique(day, return_inverse=True)
    obs = np.bincount(di[near(fx, fy, np.argsort(fy), S, r)],
                      minlength=len(days)).astype(float)
    exp = np.zeros(len(days))
    for _ in range(200):
        d, th = RNG.uniform(3, 8, len(fx)), RNG.uniform(0, 2 * math.pi, len(fx))
        sx, sy = fx + d * np.cos(th), fy + d * np.sin(th)
        exp += np.bincount(di[near(sx, sy, np.argsort(sy), S, r)],
                           minlength=len(days))
    exp /= 200
    w = RNG.multinomial(len(days), np.full(len(days), 1 / len(days)), 2000)
    ratio = (w @ obs) / np.maximum(w @ exp, 1e-9)
    lo, hi = np.percentile(ratio, [2.5, 97.5])
    print(f'| {name} | {len(S)} | {int(obs.sum())} | {exp.sum():.1f} | '
          f'{obs.sum() / exp.sum():.2f} | {lo:.2f}-{hi:.2f} |', flush=True)
    return obs.sum(), exp.sum()

print('| Near | Sites | Strokes | By chance | Times chance | Range, storm days resampled |')
print('|---|---|---|---|---|---|')
mast_counts = {}
for nm, S in (('Structures of 150 m or more', big),
              ('Structures of 100 to 150 m', mid),
              ('Structures of 50 to 100 m', low_s),
              ('Wind turbines', turb)):
    for rr in (1.0, 2.0, 3.0):
        mast_counts[(nm, rr)] = mast_test(f'{nm}, within {rr:g} km', S, rr)
# Ring decay around the tallest sites, as in Sweden and Poland.
for r0, r1 in ((0, 1), (1, 2), (2, 3), (3, 5)):
    days, di = np.unique(day, return_inverse=True)
    o = np.argsort(fy)
    hit = near(fx, fy, o, big, r1) & ~near(fx, fy, o, big, r0) if r0 else near(fx, fy, o, big, r1)
    print(f'ring {r0}-{r1} km around 150 m sites: {int(hit.sum())} strokes')

# ---- Geography on the 0.1 degree cells. ----
P = np.concatenate([np.array(r) for r in BORDERS['IE']['rings']])
w, s = np.floor(P.min(0) * 10) / 10
e, n = np.ceil(P.max(0) * 10) / 10
ny, nx = int(round((n - s) * 10)), int(round((e - w) * 10))
S, W = s + np.arange(ny) / 10, w + np.arange(nx) / 10
X, Y = np.meshgrid(W + .05, S + .05)
land = np.zeros(X.shape, bool)
for r in BORDERS['IE']['rings']:
    land |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
KM2 = 111.19 ** 2 * .01 * np.cos(np.radians(Y))

elev = np.full(land.shape, np.nan); share = np.zeros(land.shape)
for r in csv.DictReader(open(HERE + '/elevation.csv')):
    i = int(round((float(r['lat_south']) - S[0]) * 10))
    j = int(round((float(r['lon_west']) - W[0]) * 10))
    elev[i, j] = float(r['mean_elev_m']); share[i, j] = float(r['land_share'])
assert np.isfinite(elev[land]).all(), 'elevation.csv must cover every centre-inside cell'

# Strokes per year, month and cell, and per storm day and cell.
GY = np.zeros((len(years), 12, ny, nx))
days_sorted, di = np.unique(day, return_inverse=True)
GD = np.zeros((len(days_sorted), ny * nx), dtype=np.float32)
ii = np.floor((LA - s) * 10 + 1e-9).astype(int)
jj = np.floor((LO - w) * 10 + 1e-9).astype(int)
inbox = (ii >= 0) & (ii < ny) & (jj >= 0) & (jj < nx)
yi = np.array([years.index(y) for y in year])
np.add.at(GY, (yi[inbox], month[inbox] - 1, ii[inbox], jj[inbox]), 1)
np.add.at(GD, (di[inbox], ii[inbox] * nx + jj[inbox]), 1)
day_month = np.array([int(d[5:7]) for d in days_sorted])
total = GY.sum(axis=(0, 1))
print('land cells', int(land.sum()), '| strokes in land cells', int(total[land].sum()),
      '| strokes in footprint box but no land cell', int(total[~land].sum()),
      '| empty land cells', int((land & (total <= 0)).sum()))

# Sea, fixed before looking at any figures: cells whose centre is inside no
# country outline in the repo border file, connected to the edge of the box.
any_land = np.zeros(len(X.ravel()), bool)
pts = np.c_[X.ravel(), Y.ravel()]
for b in BORDERS.values():
    for r in b['rings']:
        r = np.array(r)
        if r[:, 0].max() < W[0] or r[:, 0].min() > W[-1] + .1 or \
           r[:, 1].max() < S[0] or r[:, 1].min() > S[-1] + .1:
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
    for di_, dj_ in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a, b = i + di_, j + dj_
        if 0 <= a < sea.shape[0] and 0 <= b < sea.shape[1] and sea[a, b] and not reach[a, b]:
            reach[a, b] = True; stack.append((a, b))
print('cells inside no outline', int(sea.sum()),
      '| of those, sea connected to the box edge', int(reach.sum()))
sea = reach
near_sea = np.zeros(land.shape, bool)
near_sea[1:, :] |= sea[:-1, :]; near_sea[:-1, :] |= sea[1:, :]
near_sea[:, 1:] |= sea[:, :-1]; near_sea[:, :-1] |= sea[:, 1:]
coast = land & near_sea
inland = land & ~coast

def box(la0, la1, lo0, lo1):
    return land & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)

high = land & (elev >= 200)
lowland = land & (elev < 100)
wicklow = box(52.8, 53.35, -6.65, -5.95) & (elev >= 200)
kerry = box(51.85, 52.35, -10.0, -9.25) & (elev >= 200)
galtee = box(52.25, 52.55, -8.35, -7.85) & (elev >= 200)
comeragh = box(52.15, 52.45, -7.85, -7.35) & (elev >= 200)
connemara = box(53.35, 53.75, -10.0, -9.25) & (elev >= 200)
nephin = box(53.8, 54.25, -9.85, -9.15) & (elev >= 200)
donegal = box(54.55, 55.15, -8.45, -7.65) & (elev >= 200)
ranges = wicklow | kerry | galtee | comeragh | connemara | nephin | donegal
corrib = box(53.35, 53.65, -9.45, -9.0)
mask = box(53.55, 53.8, -9.5, -9.2)
derg = box(52.75, 53.15, -8.55, -8.2)
ree = box(53.4, 53.75, -8.1, -7.85)
lakes = corrib | mask | derg | ree
midland = box(53.0, 53.7, -8.6, -7.0) & (elev < 100)
border_plain = box(54.3, 54.7, -6.95, -6.15) & (elev < 100)
plains = midland | border_plain
atlantic = coast & (X <= -8.5)
irish_sea = coast & (X >= -6.7)
mid_coast = coast & ~atlantic & ~irish_sea
north = land & (Y >= 53.5)
west = land & (X <= -8.0)
print('cells: high', int(high.sum()), '| Wicklow', int(wicklow.sum()),
      '| Kerry', int(kerry.sum()), '| Galtee', int(galtee.sum()),
      '| Comeragh', int(comeragh.sum()), '| Connemara', int(connemara.sum()),
      '| Nephin', int(nephin.sum()), '| Donegal', int(donegal.sum()),
      '| pooled ranges', int(ranges.sum()), '| coast', int(coast.sum()),
      '| Atlantic coast', int(atlantic.sum()), '| Irish Sea coast', int(irish_sea.sum()),
      '| other coast', int(mid_coast.sum()), '| Corrib', int(corrib.sum()),
      '| Mask', int(mask.sum()), '| Derg', int(derg.sum()), '| Ree', int(ree.sum()),
      '| pooled loughs', int(lakes.sum()), '| Midland plain', int(midland.sum()),
      '| border plain', int(border_plain.sum()), '| pooled plains', int(plains.sum()),
      '| north', int(north.sum()), '| west', int(west.sum()),
      '| mean elevation high/ranges/coast/loughs/plains',
      [round(float(elev[m].mean())) for m in (high, ranges, coast, lakes, plains)])

def ratio_range(a, b, sel=slice(None)):
    """Strokes per km2 in cells a against cells b, year- and day-resampled ranges."""
    A = GY[:, sel][..., a].sum(axis=(1, 2)); B = GY[:, sel][..., b].sum(axis=(1, 2))
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(len(years), np.full(len(years), 1 / len(years)), 2000)
    with np.errstate(divide='ignore', invalid='ignore'):
        r = (pick @ A / ka) / (pick @ B / kb)
    r = r[np.isfinite(r)]
    lo, hi = np.percentile(r, [2.5, 97.5])
    dm = np.ones(len(days_sorted), bool) if isinstance(sel, slice) \
        else np.isin(day_month, [m + 1 for m in sel])
    Ad = GD[dm][:, a.ravel()].sum(1).astype(float)
    Bd = GD[dm][:, b.ravel()].sum(1).astype(float)
    pick = RNG.multinomial(int(dm.sum()), np.full(int(dm.sum()), 1 / dm.sum()), 2000)
    with np.errstate(divide='ignore', invalid='ignore'):
        r = (pick @ Ad / ka) / (pick @ Bd / kb)
    r = r[np.isfinite(r)]
    dlo, dhi = np.percentile(r, [2.5, 97.5])
    return (A.sum() / ka / len(years), B.sum() / kb / len(years),
            (A.sum() / ka) / (B.sum() / kb), lo, hi, dlo, dhi)

def show(name, a, b, sel=slice(None)):
    da, db, r, lo, hi, dlo, dhi = ratio_range(a, b, sel)
    print(f'| {name} | {a.sum()} | {da:.3f} | {b.sum()} | {db:.3f} | {r:.2f} | '
          f'{lo:.2f}-{hi:.2f} | {dlo:.2f}-{dhi:.2f} |')
    return r

SEASONS = (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
           ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4]))
bands = [('At least 300 m', land & (elev >= 300)),
         ('200 to 300 m', land & (elev >= 200) & (elev < 300)),
         ('100 to 200 m', land & (elev >= 100) & (elev < 200)),
         ('50 to 100 m', land & (elev >= 50) & (elev < 100)),
         ('Under 50 m', land & (elev < 50))]
print('| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | '
      'Strokes per km2 a year | Times the low land | Range, years resampled | '
      'Range, storm days resampled |')
print('|---|---|---|---|---|---|---|---|')
for name, m in bands[:-1]:
    show(name, m, bands[-1][1])
show('**At least 200 m, pooled, against under 200 m**', high, land & ~high)
for label, sel in SEASONS:
    show(f'At least 200 m, {label}', high, land & ~high, sel)

for nm, m in (('Wicklow Mountains', wicklow), ('Kerry ranges', kerry),
              ('Galtee Mountains', galtee), ('Comeragh and Knockmealdown', comeragh),
              ('Connemara ranges', connemara), ('Nephin range', nephin),
              ('Donegal ranges', donegal)):
    show(f'{nm} (at least 200 m in its box) against the under-100 m land', m, lowland)
show('**Named ranges pooled, against the rest of the country**', ranges, land & ~ranges)
for label, sel in SEASONS:
    show(f'Named ranges pooled, {label}', ranges, land & ~ranges, sel)

show('**Coast cells against the inland**', coast, inland)
for label, sel in SEASONS:
    show(f'Coast against the inland, {label}', coast, inland, sel)
show('Atlantic coast against the western inland', atlantic, inland & (X <= -8.5))
show('Irish Sea coast against the eastern inland', irish_sea, inland & (X >= -6.7))
show('Other coast against the middle inland', mid_coast,
     inland & (X > -8.5) & (X < -6.7))
for label, sel in SEASONS:
    show(f'Atlantic coast, {label}', atlantic, inland & (X <= -8.5), sel)
    show(f'Irish Sea coast, {label}', irish_sea, inland & (X >= -6.7), sel)

for nm, m in (('Lough Corrib', corrib), ('Lough Mask', mask),
              ('Lough Derg', derg), ('Lough Ree', ree)):
    show(f'{nm} cells against the rest of the country', m, land & ~m)
show('**Pooled big loughs against the rest of the country**', lakes, land & ~lakes)
for label, sel in SEASONS:
    show(f'Pooled big loughs against the rest, {label}', lakes, land & ~lakes, sel)

show('Midland plain against the other under-100 m land', midland, lowland & ~midland)
show('Border plain south of Lough Neagh against the other under-100 m land',
     border_plain, lowland & ~border_plain)
show('**Pooled plains against the other under-100 m land**', plains, lowland & ~plains)
for label, sel in SEASONS:
    show(f'Pooled plains against the other low land, {label}', plains,
         lowland & ~plains, sel)

show('**North of 53.5 N against the south**', north, land & ~north)
show('**West of 8.0 W against the east**', west, land & ~west)
for label, sel in SEASONS:
    show(f'North against south, {label}', north, land & ~north, sel)
    show(f'West against east, {label}', west, land & ~west, sel)

MAIN = (('high', high, land & ~high), ('Wicklow', wicklow, lowland),
        ('Kerry', kerry, lowland), ('Galtee', galtee, lowland),
        ('Comeragh', comeragh, lowland), ('Connemara', connemara, lowland),
        ('Nephin', nephin, lowland), ('Donegal', donegal, lowland),
        ('pooled ranges', ranges, land & ~ranges), ('coast', coast, inland),
        ('Atlantic coast', atlantic, inland & (X <= -8.5)),
        ('Irish Sea coast', irish_sea, inland & (X >= -6.7)),
        ('Lough Corrib', corrib, land & ~corrib), ('Lough Mask', mask, land & ~mask),
        ('Lough Derg', derg, land & ~derg), ('Lough Ree', ree, land & ~ree),
        ('pooled loughs', lakes, land & ~lakes),
        ('Midland plain', midland, lowland & ~midland),
        ('border plain', border_plain, lowland & ~border_plain),
        ('pooled plains', plains, lowland & ~plains),
        ('north against south', north, land & ~north),
        ('west against east', west, land & ~west))
for nm, a, b in MAIN:
    for lab, ys in (('2018-2021', range(0, 4)), ('2022-2025', range(4, 8))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum()
        B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b, regs in (('high', high, land & ~high,
                        (('north of 53.5 N', Y >= 53.5), ('south of 53.5 N', Y < 53.5),
                         ('west of 8.0 W', X <= -8.0), ('east of 8.0 W', X > -8.0))),
                       ('pooled ranges', ranges, land & ~ranges,
                        (('north of 53.5 N', Y >= 53.5), ('south of 53.5 N', Y < 53.5))),
                       ('coast', coast, inland,
                        (('north of 53.5 N', Y >= 53.5), ('south of 53.5 N', Y < 53.5),
                         ('west of 8.0 W', X <= -8.0), ('east of 8.0 W', X > -8.0)))):
    for lab, reg in regs:
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum():
            A = GY[..., aa].sum() / KM2[aa].sum(); B = GY[..., bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells '
                  f'{int(aa.sum())} against {int(bb.sum())}')
for nm, a, b in MAIN:
    A = GY[..., a].sum(axis=(1, 2)) / KM2[a].sum()
    B = GY[..., b].sum(axis=(1, 2)) / KM2[b].sum()
    yr = A / B
    print(f'{nm} cells {int(a.sum())} | pooled {A.sum() / B.sum():.2f} | '
          f'mean of yearly ratios {yr.mean():.2f} | years above 1: '
          f'{(yr > 1).sum()} of {len(years)} | yearly ratios '
          + ' '.join(f'{v:.2f}' for v in yr))

def dens(m):
    return total[m].sum() / KM2[m].sum()

# Paired land against sea, fixed pairing order in the docstring.
pairs, used = [], set()
for i, j in zip(*np.where(coast)):
    for di_, dj_ in ((2, 0), (2, 2), (0, 2), (-2, 2), (-2, 0), (-2, -2), (0, -2), (2, -2)):
        a, b = i + di_, j + dj_
        if 0 <= a < sea.shape[0] and 0 <= b < sea.shape[1] and sea[a, b] and (a, b) not in used:
            pairs.append(((i, j), (a, b))); used.add((a, b)); break
la = np.array([total[p[0]] / KM2[p[0]] for p in pairs])
se = np.array([total[p[1]] / KM2[p[1]] for p in pairs])
real_ls = la.sum() / se.sum()
swap = np.array([np.where(f := RNG.random(len(pairs)) < .5, se, la).sum()
                 / np.where(f, la, se).sum() for _ in range(2000)])
print(f'land-sea pairs {len(pairs)} of {int(coast.sum())} coast cells | land '
      f'{la.sum() / len(years):.3f} against sea {se.sum() / len(years):.3f} strokes '
      f'per km2 a year summed over pairs | pooled land/sea {real_ls:.2f} | mean pair '
      f'ratio {(la / se).mean():.2f} | pairs land ahead {(la > se).sum()} of {len(pairs)} '
      f'| swapped labels: middle {np.median(swap):.2f}, 95 % range '
      f'{np.percentile(swap, 2.5):.2f} to {np.percentile(swap, 97.5):.2f}, maximum '
      f'{swap.max():.2f} | as high as the real one: {(swap >= real_ls).sum()} of 2000')
for label, sel in SEASONS:
    tt = GY[:, sel].sum(axis=(0, 1))
    print(f'land/sea {label}: pooled '
          f'{sum(tt[p[0]] / KM2[p[0]] for p in pairs) / sum(tt[p[1]] / KM2[p[1]] for p in pairs):.2f}')

def chance(name, feat):
    real = dens(feat) / dens(land & ~feat)
    P = np.argwhere(feat); P0 = P.copy(); P = P - P.min(0)
    land_total, land_km2 = total[land].sum(), KM2[land].sum()
    R = []
    for a in range(land.shape[0] - P[:, 0].max()):
        for b in range(land.shape[1] - P[:, 1].max()):
            i, j = P[:, 0] + a, P[:, 1] + b
            if land[i, j].all() and not ((i == P0[:, 0]).all() and (j == P0[:, 1]).all()):
                t, k = total[i, j].sum(), KM2[i, j].sum()
                R.append((t / k) / ((land_total - t) / (land_km2 - k)))
    R = np.array(R)
    if len(R) == 0:
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Ireland')
        return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle '
          f'{np.median(R):.2f}, 95 % range {np.percentile(R, 2.5):.2f} to '
          f'{np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | as high as the '
          f'real one: {(R >= real).sum()}')

chance('pooled range cells', ranges)
chance('pooled lough cells', lakes)
chance('pooled plain cells', plains)
chance('coast cells', coast)

land_idx = np.argwhere(land)
pos = {tuple(p): k for k, p in enumerate(land_idx)}
total_l, km2_l = total[land], KM2[land]
land_total, land_km2 = total_l.sum(), km2_l.sum()

def fake_ratio(sel, base_total=land_total, base_km2=land_km2):
    t, k = total_l[sel].sum(), km2_l[sel].sum()
    return (t / k) / ((base_total - t) / (base_km2 - k))

def pool_of(m):
    return np.array([pos[tuple(p)] for p in np.argwhere(m)])

def report_fake(name, real, F, what):
    print(f'{name}: real {real:.2f} | 2000 {what}: middle {np.median(F):.2f}, '
          f'95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
          f'maximum {F.max():.2f} | as high as the real one: {(F >= real).sum()}')

pool = pool_of(land & (elev < 200))
real_h = dens(high) / dens(land & ~high)
F = np.array([fake_ratio(RNG.choice(pool, int(high.sum()), replace=False))
              for _ in range(2000)])
report_fake('fake high grounds', real_h, F,
            'same-size sets from cells under 200 m')
band_edges = [(200, 1e9), (100, 200), (50, 100), (0, 50)]
for nm, feat, outside in (('fake pooled ranges', ranges, False),
                          ('fake pooled loughs', lakes, True),
                          ('fake pooled plains', plains, True)):
    real_f = dens(feat) / dens(land & ~feat)
    wants, pools = [], []
    for lo_e, hi_e in band_edges:
        wants.append(int((feat & (elev >= lo_e) & (elev < hi_e)).sum()))
        pools.append(pool_of(land & (~feat if outside else True)
                             & (elev >= lo_e) & (elev < hi_e)))
    F = np.array([fake_ratio(np.concatenate(
        [RNG.choice(p, w, replace=False) for p, w in zip(pools, wants) if w]))
        for _ in range(2000)])
    report_fake(nm, real_f, F, 'elevation-band-matched sets from '
                + ('the land outside the group' if outside else 'all the land'))
pool_c = pool_of(inland & (elev < 100))
real_c = dens(coast) / dens(inland)
F = np.array([fake_ratio(RNG.choice(pool_c, int(coast.sum()), replace=False))
              for _ in range(2000)])
report_fake('fake coasts', real_c, F,
            'same-size sets from inland cells under 100 m')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.3f} strokes per '
      f'km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.3f} strokes per '
      f'km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('at least 200 m', high), ('named ranges pooled', ranges),
              ('coast', coast), ('Atlantic coast', atlantic),
              ('Irish Sea coast', irish_sea), ('pooled loughs', lakes),
              ('pooled plains', plains), ('border plain', border_plain),
              ('north of 53.5 N', north), ('west of 8.0 W', west)):
    print(f'{nm}: strokes {int(total[m].sum())} | stroke share '
          f'{float(total[m].sum() / total[land].sum()):.3f} | area share '
          f'{float(KM2[m].sum() / KM2[land].sum()):.3f} | cells {int(m.sum())} | '
          f'density {dens(m) / len(years):.3f} per km2 a year')
print('grid cells', int(land.sum()), 'strokes', int(total[land].sum()),
      'years', len(years), '| sea cells in box', int(sea.sum()))
print('strokes by calendar month %',
      [round(100 * float(GY[:, mm][:, land].sum() / total[land].sum()), 1)
       for mm in range(12)])
print('strokes by year', [(y, int(GY[yi][:, land].sum()))
                          for yi, y in enumerate(years)])
day_land = GD[:, land.ravel()].sum(1)
top = np.argsort(day_land)[::-1][:10]
print('busiest days in land cells',
      [(str(days_sorted[i]), int(day_land[i])) for i in top])
print('share of strokes on 10 busiest days',
      round(float(day_land[top].sum() / day_land.sum()), 3))
# Sensitivity without the anomalous capped day, 13 July 2025 (UTC).
keep_day = days_sorted != '2025-07-13'
tot_ex = GD[keep_day].sum(0).reshape(land.shape)
print(f'13 July 2025: strokes in land cells {int(total[land].sum() - tot_ex[land].sum())} '
      f'of {int(total[land].sum())} | share '
      f'{float((total[land].sum() - tot_ex[land].sum()) / total[land].sum()):.3f}')
for nm, a, b in MAIN:
    print(f'without 13 July 2025 {nm}: pooled '
          f'{(tot_ex[a].sum() / KM2[a].sum()) / (tot_ex[b].sum() / KM2[b].sum()):.2f} '
          f'| with it {dens(a) / dens(b):.2f}')

# Power framing, recomputed from the counted strokes above.
obs, exp = mast_counts[('Structures of 150 m or more', 1.0)]
print(f'power masts 150 m and over within 1 km: counted {int(obs)} | by chance '
      f'{exp:.1f} | at Lithuania\'s 3.8 times chance {round(exp * 3.8)} | at '
      f'Estonia\'s 4.5 times chance {round(exp * 4.5)}')
print(f'power high ground: counted {int(total[high].sum())} | at parity with the '
      f'lower land {round(float(total[high].sum()) / real_h)} | at 1.42 times the '
      f'lower land (Austria high ground, hours) '
      f'{round(float(total[high].sum()) * 1.42 / real_h)} | at 0.76 times the lower '
      f'land (Italy high ground) {round(float(total[high].sum()) * 0.76 / real_h)}')
real_l = dens(lakes) / dens(land & ~lakes)
print(f'power pooled loughs: counted {int(total[lakes].sum())} | at parity '
      f'{round(float(total[lakes].sum()) / real_l)} | at 2 times the rest (the big '
      f'lakes of Tanzania) {round(float(total[lakes].sum()) * 2 / real_l)}')
print(f'power coast: counted {int(total[coast].sum())} | at parity with the inland '
      f'{round(float(total[coast].sum()) / real_c)} | at 1.68 times the inland '
      f'(Croatia and Slovenia coast) {round(float(total[coast].sum()) * 1.68 / real_c)}')
rings = BORDERS['IE']['rings']
allpts = np.concatenate([np.array(r) for r in rings])
print(f'forensics: centre-inside cells {int(land.sum())} | grid cell strokes min '
      f'{int(total[land].min())} max {int(total[land].max())} | empty cells '
      f'{int((land & (total <= 0)).sum())} | border rings {len(rings)} points '
      f'{[len(r) for r in rings]} | outline span {allpts[:, 0].min():.2f} to '
      f'{allpts[:, 0].max():.2f} E, {allpts[:, 1].min():.2f} to '
      f'{allpts[:, 1].max():.2f} N | land-share under 0.99 cells '
      f'{int((land & (share < 0.99)).sum())} | land-share under 0.5 cells '
      f'{int((land & (share < 0.5)).sum())} | highest cell mean '
      f'{float(elev[land].max()):.0f} m')
