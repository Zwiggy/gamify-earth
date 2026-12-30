"""Croatia: does lightning prefer the Dinaric high ground, the Adriatic coast, or the islands? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that fetch.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested; the minimum
feature these cells can show is a mountain range, a coastline or a large island. Three
questions, all picked before any figures were looked at: the Dinaric high ground against
the low land, as in Bosnia and Herzegovina, Montenegro, Albania and Greece; the Adriatic
coast against the inland and against the sea beside it, as in those countries and
Australia; and the island cells against the mainland coast cells, as in Greece.
Method: the 0.1 degree cells of the grid are grouped by their mean elevation
(elevation.csv, from the Copernicus DEM, see test.md; sampled points above sea level
count as land, so the sea surface is out), each band shown separately. Coast cells are
land cells with a sea cell among their four neighbours, sea being cells inside no country
outline in the repo border file, fixed in advance; island cells are land cells outside
the largest connected land component (four-neighbour connection), fixed in advance, and
mainland coast cells are coast cells inside that component. Each group is compared pooled
and as a mean of yearly ratios, because grouping can flip a result. Land against sea is
paired: each coast or island cell is paired with the sea cell two cells south-west on the
same diagonal where that cell is sea, no sea cell used twice, and chance is swapping the
land and sea labels inside the pairs. The ranges (95 %) come from resampling whole years,
and separately whole months, 2,000 times: strokes arrive in storms, so single strokes are
not independent, and with monthly data the year and the month are the clusters that can be
resampled. That is the monthly-data adaptation of resampling whole storm days.
Chance for the coast and island strips: each is moved to every other place it fits inside
the country outline (range and maximum reported separately), and same-size random sets
are drawn as fake coasts and fake islands from inland and mainland-coast cells under
500 m, the coast and island cells' own low band.
Sensitivity: the pooled high, coast and island ratios are also shown for the two period
halves 2010-2017 and 2018-2025 and for north and south of 44.5 N separately.
No two bands overlap, so no stroke is counted twice."""
import csv, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from fetch import read
from grid import keep, regrid
from matplotlib.path import Path
RNG = np.random.default_rng(1)

lat, lon, months, n, _ = read(sys.argv[1])
years = sorted({y for y, m in months})
G = np.array([regrid(lat, lon, n[k])[0] for k in range(len(months))])
_, S, W = regrid(lat, lon, n[0])
land = keep(S, W)
X, Y = np.meshgrid(W + .05, S + .05)
KM2 = 111.19 ** 2 * .01 * np.cos(np.radians(Y))

elev = np.full(land.shape, np.nan); share = np.zeros(land.shape)
for r in csv.DictReader(open(HERE + '/elevation.csv')):
    i = int(round((float(r['lat_south']) - S[0]) * 10)); j = int(round((float(r['lon_west']) - W[0]) * 10))
    elev[i, j] = float(r['mean_elev_m']); share[i, j] = float(r['land_share'])
assert np.isfinite(elev[land]).all(), 'elevation.csv must cover every centre-inside cell'
GY = G.reshape(len(years), 12, *land.shape)

# Sea, fixed before looking at any figures: cells whose centre is inside no country outline
# in the repo border file. On this box that is the Adriatic Sea, south-west of the Neum coast.
from common import BORDERS as ALL_BORDERS
any_land = np.zeros(len(X.ravel()), bool)
pts = np.c_[X.ravel(), Y.ravel()]
for b in ALL_BORDERS.values():
    for r in b['rings']:
        r = np.array(r)
        if r[:, 0].max() < W[0] or r[:, 0].min() > W[-1] + .1 or r[:, 1].max() < S[0] or r[:, 1].min() > S[-1] + .1:
            continue
        any_land |= Path(r).contains_points(pts)
sea = ~any_land.reshape(X.shape)
near_sea = np.zeros(land.shape, bool)
near_sea[1:, :] |= sea[:-1, :]; near_sea[:-1, :] |= sea[1:, :]
near_sea[:, 1:] |= sea[:, :-1]; near_sea[:, :-1] |= sea[:, 1:]
coast = land & near_sea
inland = land & ~coast
# Island cells: land outside the largest four-connected land component, fixed in advance.
seen = np.zeros(land.shape, bool); comps = []
for i0, j0 in zip(*np.where(land)):
    if seen[i0, j0]:
        continue
    stack, cells = [(i0, j0)], []
    seen[i0, j0] = True
    while stack:
        i, j = stack.pop(); cells.append((i, j))
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = i + di, j + dj
            if 0 <= a < land.shape[0] and 0 <= b < land.shape[1] and land[a, b] and not seen[a, b]:
                seen[a, b] = True; stack.append((a, b))
    comps.append(cells)
comps.sort(key=len, reverse=True)
mainland = np.zeros(land.shape, bool)
for i, j in comps[0]:
    mainland[i, j] = True
islands = land & ~mainland
main_coast = coast & mainland
print('land components', [len(c) for c in comps], '| island cells', int(islands.sum()),
      '| mainland coast cells', int(main_coast.sum()), '| coast cells', int(coast.sum()))


def ratio_range(a, b, sel=slice(None)):
    """Strokes per km2 in cells a against cells b, with year- and month-resampled ranges."""
    A = GY[:, sel][..., a].sum(axis=(1, 2)); B = GY[:, sel][..., b].sum(axis=(1, 2))
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(len(years), np.full(len(years), 1 / len(years)), 2000)
    r = (pick @ A / ka) / (pick @ B / kb); r = r[np.isfinite(r)]   # summer resamples can hold no strokes at all
    lo, hi = np.percentile(r, [2.5, 97.5])
    ks = [k for k, (y, m) in enumerate(months) if isinstance(sel, slice) or (m - 1) in sel]
    Am = G[ks][:, a].sum(1); Bm = G[ks][:, b].sum(1)
    pick = RNG.multinomial(len(ks), np.full(len(ks), 1 / len(ks)), 2000)
    r = (pick @ Am / ka) / (pick @ Bm / kb); r = r[np.isfinite(r)]
    mlo, mhi = np.percentile(r, [2.5, 97.5])
    return (A.sum() / ka / len(years), B.sum() / kb / len(years),
            (A.sum() / ka) / (B.sum() / kb), lo, hi, mlo, mhi)


def show(name, a, b, sel=slice(None)):
    da, db, r, lo, hi, mlo, mhi = ratio_range(a, b, sel)
    print(f'| {name} | {a.sum()} | {da:.2f} | {b.sum()} | {db:.2f} | {r:.2f} | {lo:.2f}-{hi:.2f} | {mlo:.2f}-{mhi:.2f} |')
    return r


# Only 10 cells average at least 1000 m and none 1500 m, so the top band is at least
# 1000 m and the pooled high ground is at least 700 m, stated in test.md.
bands = [('At least 1000 m', land & (elev >= 1000)),
         ('700 to 1000 m', land & (elev >= 700) & (elev < 1000)),
         ('500 to 700 m', land & (elev >= 500) & (elev < 700)),
         ('200 to 500 m', land & (elev >= 200) & (elev < 500)),
         ('Under 200 m', land & (elev < 200))]
low = bands[-1][1]
print('| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|')
for name, m in bands[:-1]:
    show(name, m, low)
high = land & (elev >= 700)
show('**At least 700 m, pooled, against under 700 m**', high, land & ~high)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'At least 700 m, {label}', high, land & ~high, sel)

show('Adriatic Sea coast cells against the inland', coast, inland)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'Coast against the inland, {label}', coast, inland, sel)
show('Island cells against mainland coast cells', islands, main_coast)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'Islands against mainland coast, {label}', islands, main_coast, sel)
# Sensitivity splits: period halves and north/south, pooled ratios only.
for nm, a, b in (('high', high, land & ~high), ('coast', coast, inland), ('islands', islands, main_coast)):
    for lab, ys in (('2010-2017', range(0, 8)), ('2018-2025', range(8, 16))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
    for lab, reg in (('north of 44.5 N', Y >= 44.5), ('south of 44.5 N', Y < 44.5)):
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum():
            A = GY[..., aa].sum() / KM2[aa].sum(); B = GY[..., bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
# Pooled against mean of yearly ratios, and years above 1.
for nm, a, b in (('high', high, land & ~high), ('coast', coast, inland), ('islands', islands, main_coast)):
    A = GY[..., a].sum(axis=(1, 2)) / KM2[a].sum()
    B = GY[..., b].sum(axis=(1, 2)) / KM2[b].sum()
    yr = A / B
    print(f'{nm} cells {int(a.sum())} | pooled {A.sum() / B.sum():.2f} | mean of yearly ratios {yr.mean():.2f} '
          f'| years above 1: {(yr > 1).sum()} of {len(years)} | yearly ratios ' + ' '.join(f'{v:.2f}' for v in yr))

total = G.sum(0)
# Paired land against sea: coast cell with the sea cell two cells south-west, no sea cell twice.
pairs, used = [], set()
for i, j in zip(*np.where(coast)):
    if i - 2 >= 0 and j - 2 >= 0 and sea[i - 2, j - 2] and (i - 2, j - 2) not in used:
        pairs.append(((i, j), (i - 2, j - 2))); used.add((i - 2, j - 2))
la = np.array([total[p[0]] / KM2[p[0]] for p in pairs])
se = np.array([total[p[1]] / KM2[p[1]] for p in pairs])
real = la.sum() / se.sum()
swap = []
for _ in range(2000):
    flip = RNG.random(len(pairs)) < .5
    swap.append(np.where(flip, se, la).sum() / np.where(flip, la, se).sum())
swap = np.array(swap)
print(f'land-sea pairs {len(pairs)} of {int(coast.sum())} coast cells | land {la.sum() / len(years):.2f} against sea '
      f'{se.sum() / len(years):.2f} strokes per km2 a year summed over pairs | pooled land/sea {real:.2f} | '
      f'mean pair ratio {(la / se).mean():.2f} | pairs land ahead {(la > se).sum()} of {len(pairs)} | '
      f'swapped labels: middle {np.median(swap):.2f}, 95 % range {np.percentile(swap, 2.5):.2f} to '
      f'{np.percentile(swap, 97.5):.2f}, maximum {swap.max():.2f} | as high as the real one: {(swap >= real).sum()} of 2000')
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    tt = GY[:, sel].sum(axis=(0, 1))
    print(f'land/sea {label}: pooled {sum(tt[p[0]] / KM2[p[0]] for p in pairs) / sum(tt[p[1]] / KM2[p[1]] for p in pairs):.2f}')


def dens(m):
    return total[m].sum() / KM2[m].sum()
def chance(name, feat):
    real = dens(feat) / dens(land & ~feat)
    P = np.argwhere(feat); P = P - P.min(0)
    R = []
    for a in range(0, land.shape[0] - P[:, 0].max()):
        for b in range(0, land.shape[1] - P[:, 1].max()):
            i, j = P[:, 0] + a, P[:, 1] + b
            if land[i, j].all():
                m = np.zeros(land.shape, bool); m[i, j] = True
                if not (m == feat).all():
                    R.append(dens(m) / dens(land & ~m))
    R = np.array(R)
    if len(R) == 0:
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Croatia'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')
chance('coast cells', coast)
chance('island cells', islands)
# Fake coasts: same number of cells, drawn from inland cells under 500 m, the coast
# cells' own low band.
pool = np.argwhere(inland & (elev < 500))
real = dens(coast) / dens(inland)
F = []
for _ in range(2000):
    sel = pool[RNG.choice(len(pool), int(coast.sum()), replace=False)]
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(land & ~m))
F = np.array(F)
pool_i = np.argwhere(main_coast & (elev < 500))
real_i = dens(islands) / dens(main_coast)
F = []
for _ in range(2000):
    sel = pool_i[RNG.choice(len(pool_i), int(islands.sum()), replace=False)]
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(main_coast))
F = np.array(F); F = F[np.isfinite(F)]
print(f'fake islands: real {real_i:.2f} | 2000 same-size sets from mainland coast cells under 500 m: middle {np.median(F):.2f}, '
      f'95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, maximum {F.max():.2f} | '
      f'as high as the real one: {(F >= real_i).sum()}')
print(f'fake coasts: real {real:.2f} | 2000 same-size sets from inland cells under 500 m: middle {np.median(F):.2f}, '
      f'95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, maximum {F.max():.2f} | '
      f'as high as the real one: {(F >= real).sum()}')
t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
print('share of grid strokes on cells of at least 700 m:', round(float(total[high].sum() / total[land].sum()), 3),
      '| their share of the area:', round(float(KM2[high].sum() / KM2[land].sum()), 3),
      '| counted strokes there', round(float(total[high].sum())))
print('island counted strokes', round(float(total[islands].sum())), 'mainland coast counted', round(float(total[main_coast].sum())), '| island mean elevation', round(float(elev[islands].mean())), 'mainland coast mean', round(float(elev[main_coast].mean())))
print('coast counted strokes', round(float(total[coast].sum())), 'area share', round(float(KM2[coast].sum() / KM2[land].sum()), 3),
      '| coast mean elevation', round(float(elev[coast].mean())), 'inland mean elevation', round(float(elev[inland].mean())))
print('grid cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years),
      '| sea cells in outline', int(sea.sum()))
print('strokes by calendar month %', [round(100 * float(G[[k for k, (y, m) in enumerate(months) if m == mm]][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(G[[k for k, (yy, m) in enumerate(months) if yy == y]][:, land].sum()))) for y in years])
