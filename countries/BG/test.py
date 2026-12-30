"""Bulgaria: does lightning prefer the Balkan Mountains, Rila and Pirin, or the Black Sea coast? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that fetch.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested; the minimum
feature these cells can show is a mountain range or a coastline. Three questions, all picked
before any figures were looked at: the high ground against the low land, as in Greece, Serbia,
Croatia, Montenegro, Albania and North Macedonia; the three named ranges separately and pooled
-- the Balkan Mountains (cells centred 42.55-43.45 N, 22.4-27.6 E, mean elevation at least
700 m), Rila (41.95-42.35 N, 23.15-23.95 E, at least 700 m) and Pirin (41.55-41.95 N,
23.15-23.75 E, at least 700 m), boxes and threshold fixed in advance from the map of the
ranges, the pooled group being their union and no other range; and the Black Sea coast against
the inland and against the sea beside it, as in Greece, Montenegro, Albania, Croatia and
Australia, the paired sea cell fixed in advance as the cell two cells east of each coast cell,
because this coast faces east.
Method: the 0.1 degree cells of the grid are grouped by their mean elevation
(elevation.csv, from the Copernicus DEM, see test.md; sampled points above sea level count as
land), each band shown separately. Coast cells are land cells with a sea cell among their four
neighbours, sea being cells inside no country outline in the repo border file, fixed in
advance. Each group is compared pooled and as a mean of yearly ratios, because grouping can
flip a result. Land against sea is paired: each coast cell is paired with the sea cell two
cells east where that cell is sea, no sea cell used twice, and chance is swapping the land
and sea labels inside the pairs. The ranges (95 %) come from resampling whole years, and
separately whole months, 2,000 times: strokes arrive in storms, so single strokes are not
independent, and with monthly data the year and the month are the clusters that can be
resampled. That is the monthly-data adaptation of resampling whole storm days.
Chance: the Rila, Pirin, pooled-range and coast outlines are each moved to every other place
they fit inside the country outline (range and maximum reported separately); fake high
grounds are same-size sets drawn from the cells under 700 m; fake pooled ranges are same-size
sets drawn from all the land matched band by band on the pooled cells' elevation bands; fake
coasts are same-size sets drawn from inland cells under 500 m, the coast cells' own low band.
Each fake is compared in the same way as the real group.
Sensitivity: the pooled high, pooled-range and coast ratios are also shown for the two period
halves 2010-2017 and 2018-2025, the high ratio north and south of 42.7 N, the pooled-range
ratio west and east of 25.0 E, and the coast ratio north and south of 42.7 N.
No two elevation bands overlap, and the three range boxes do not overlap, so no stroke is
counted twice within either grouping."""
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
# in the repo border file. On this box that is the Black Sea, east of the coast.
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
# The three ranges, boxes and 700 m threshold fixed in advance; the boxes do not overlap.
balkan = land & (elev >= 700) & (Y >= 42.55) & (Y <= 43.45) & (X >= 22.4) & (X <= 27.6)
rila = land & (elev >= 700) & (Y >= 41.95) & (Y <= 42.35) & (X >= 23.15) & (X <= 23.95)
pirin = land & (elev >= 700) & (Y >= 41.55) & (Y <= 41.95) & (X >= 23.15) & (X <= 23.75)
pooled = balkan | rila | pirin
print('land cells', int(land.sum()), '| Balkan cells', int(balkan.sum()), '| Rila cells', int(rila.sum()),
      '| Pirin cells', int(pirin.sum()), '| pooled range cells', int(pooled.sum()),
      '| coast cells', int(coast.sum()), '| sea cells in box', int(sea.sum()),
      '| mean elevation Balkan/Rila/Pirin/coast',
      [round(float(elev[m].mean())) for m in (balkan, rila, pirin, coast)])


def ratio_range(a, b, sel=slice(None)):
    """Strokes per km2 in cells a against cells b, with year- and month-resampled ranges."""
    A = GY[:, sel][..., a].sum(axis=(1, 2)); B = GY[:, sel][..., b].sum(axis=(1, 2))
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(len(years), np.full(len(years), 1 / len(years)), 2000)
    r = (pick @ A / ka) / (pick @ B / kb); r = r[np.isfinite(r)]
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


bands = [('At least 1500 m', land & (elev >= 1500)),
         ('1000 to 1500 m', land & (elev >= 1000) & (elev < 1500)),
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

for nm, m in (('Balkan Mountains', balkan), ('Rila', rila), ('Pirin', pirin)):
    show(f'{nm} (at least 700 m in its box) against the under-200 m land', m, low)
show('**Balkan, Rila and Pirin pooled, against under 700 m**', pooled, land & (elev < 700))
show('Balkan, Rila and Pirin pooled, against the rest of the country', pooled, land & ~pooled)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'Pooled ranges, {label}', pooled, land & ~pooled, sel)

show('Black Sea coast cells against the inland', coast, inland)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'Coast against the inland, {label}', coast, inland, sel)

# Sensitivity splits: period halves and geography, pooled ratios only.
for nm, a, b in (('high', high, land & ~high), ('pooled ranges', pooled, land & ~pooled),
                 ('coast', coast, inland), ('Balkan', balkan, low), ('Rila', rila, low), ('Pirin', pirin, low)):
    for lab, ys in (('2010-2017', range(0, 8)), ('2018-2025', range(8, 16))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b, regs in (('high', high, land & ~high, (('north of 42.7 N', Y >= 42.7), ('south of 42.7 N', Y < 42.7))),
                       ('pooled ranges', pooled, land & ~pooled, (('west of 25.0 E', X < 25.0), ('east of 25.0 E', X >= 25.0))),
                       ('coast', coast, inland, (('north of 42.7 N', Y >= 42.7), ('south of 42.7 N', Y < 42.7)))):
    for lab, reg in regs:
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum():
            A = GY[..., aa].sum() / KM2[aa].sum(); B = GY[..., bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
# Pooled against mean of yearly ratios, and years above 1.
for nm, a, b in (('high', high, land & ~high), ('Balkan', balkan, low), ('Rila', rila, low),
                 ('Pirin', pirin, low), ('pooled ranges', pooled, land & ~pooled), ('coast', coast, inland)):
    A = GY[..., a].sum(axis=(1, 2)) / KM2[a].sum()
    B = GY[..., b].sum(axis=(1, 2)) / KM2[b].sum()
    yr = A / B
    print(f'{nm} cells {int(a.sum())} | pooled {A.sum() / B.sum():.2f} | mean of yearly ratios {yr.mean():.2f} '
          f'| years above 1: {(yr > 1).sum()} of {len(years)} | yearly ratios ' + ' '.join(f'{v:.2f}' for v in yr))

total = G.sum(0)
# Paired land against sea: coast cell with the sea cell two cells east (this coast faces
# east, fixed in advance), no sea cell twice.
pairs, used = [], set()
for i, j in zip(*np.where(coast)):
    if j + 2 < land.shape[1] and sea[i, j + 2] and (i, j + 2) not in used:
        pairs.append(((i, j), (i, j + 2))); used.add((i, j + 2))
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Bulgaria'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')


chance('Rila cells', rila)
chance('Pirin cells', pirin)
chance('pooled range cells', pooled)
chance('coast cells', coast)
# Fake high grounds: same number of cells, drawn from the cells under 700 m,
# compared with the rest of the country.
pool = np.argwhere(land & (elev < 700))
real_h = dens(high) / dens(land & ~high)
F = []
for _ in range(2000):
    sel = pool[RNG.choice(len(pool), int(high.sum()), replace=False)]
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(land & ~m))
F = np.array(F)
print(f'fake high grounds: real {real_h:.2f} | 2000 same-size sets from cells under 700 m: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_h).sum()}')
# Fake pooled ranges: same size, drawn from all the land, matched band by band on the
# pooled cells' elevation bands, compared with the rest of the country.
band_edges = [(1500, 1e9), (1000, 1500), (700, 1000), (500, 700), (200, 500), (0, 200)]
real_p = dens(pooled) / dens(land & ~pooled)
F = []
for _ in range(2000):
    m = np.zeros(land.shape, bool)
    for lo_e, hi_e in band_edges:
        want = int((pooled & (elev >= lo_e) & (elev < hi_e)).sum())
        pool_b = np.argwhere(land & (elev >= lo_e) & (elev < hi_e))
        if want:
            sel = pool_b[RNG.choice(len(pool_b), want, replace=False)]
            m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(land & ~m))
F = np.array(F)
print(f'fake pooled ranges: real {real_p:.2f} | 2000 elevation-band-matched sets from all the land: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_p).sum()}')
# Fake coasts: same number of cells, drawn from inland cells under 500 m, the coast
# cells' own low band, compared with the inland.
pool_c = np.argwhere(inland & (elev < 500))
real_c = dens(coast) / dens(inland)
F = []
for _ in range(2000):
    sel = pool_c[RNG.choice(len(pool_c), int(coast.sum()), replace=False)]
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(inland))
F = np.array(F)
print(f'fake coasts: real {real_c:.2f} | 2000 same-size sets from inland cells under 500 m: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_c).sum()}')
t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('at least 700 m', high), ('Balkan', balkan), ('Rila', rila), ('Pirin', pirin),
              ('pooled ranges', pooled), ('coast', coast)):
    print(f'{nm}: counted strokes {round(float(total[m].sum()))} | stroke share {float(total[m].sum() / total[land].sum()):.3f} '
          f'| area share {float(KM2[m].sum() / KM2[land].sum()):.3f} | density {dens(m) / len(years):.2f} per km2 a year')
print('grid cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years),
      '| sea cells in box', int(sea.sum()))
print('strokes by calendar month %', [round(100 * float(G[[k for k, (y, m) in enumerate(months) if m == mm]][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(G[[k for k, (yy, m) in enumerate(months) if yy == y]][:, land].sum()))) for y in years])
# Power framing for the quiet coast, recomputed from the counted strokes above: what the
# coast cells would hold at parity with the inland, and at Greece's winter coast ratio.
print(f'power coast: counted {round(float(total[coast].sum()))} | at parity with the inland '
      f'{round(float(total[coast].sum()) / real_c)} | at 2.19 times the inland (Greece winter coast) '
      f'{round(float(total[coast].sum()) * 2.19 / real_c)}')
print(f'power pooled ranges: counted {round(float(total[pooled].sum()))} | at parity with the rest '
      f'{round(float(total[pooled].sum()) / real_p)}')
