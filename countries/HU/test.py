"""Hungary: does lightning prefer the Bükk and Mátra high ground, Lake Balaton, or the Danube and Tisza plains? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that fetch.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested; the minimum
feature these cells can show is a mountain range, a large lake or a plain. Questions, all
picked before any figures were looked at: the high ground against the low land, as in
Romania, Bulgaria, Serbia and Greece, with Hungary's lower bands (at least 500 m, then
400-500, 300-400, 200-300 and 150-200 m, against the under-150 m land, pooled at least
300 m against under 300 m); the Bükk (cells centred 47.95-48.15 N, 20.35-20.75 E, mean
elevation at least 300 m) and the Mátra (47.75-47.95 N, 19.65-20.15 E, at least 300 m)
separately and pooled, boxes and threshold fixed in advance from the map of the ranges;
Lake Balaton against the rest of the country, as the big lakes are tested in North
Macedonia, Albania, Armenia and Tanzania, its cells fixed in advance by two rectangles
following the lake's axis, the western basin (centres 46.65-46.85 N, 17.25-17.75 E) and
the eastern basin (46.85-47.05 N, 17.85-18.15 E), shore and water cells together; and
the Danube plain (mean elevation under 150 m, centres 18.3-20.3 E and at or south of
47.3 N) and the Tisza plain (under 150 m, centres at or east of 20.3 E and at or south
of 48.0 N) separately, pooled, against each other and against the other under-150 m land,
the 20.3 E split and thresholds fixed in advance from the map of the two river plains.
Hungary is landlocked, so there is no coast or land-sea test here.
Method: the 0.1 degree cells of the grid are grouped by their mean elevation
(elevation.csv, from the Copernicus DEM, see test.md; sampled points above sea level count
as land, so Lake Balaton's surface, at about 104 m, counts too), each band shown
separately. Each group is compared pooled and as a mean of yearly ratios, because
grouping can flip a result. The ranges (95 %) come from resampling whole years, and
separately whole months, 2,000 times: strokes arrive in storms, so single strokes are not
independent, and with monthly data the year and the month are the clusters that can be
resampled. That is the monthly-data adaptation of resampling whole storm days.
Chance: the Bükk, Mátra, pooled-range, Balaton, Danube-plain, Tisza-plain and pooled-plain
outlines are each moved to every other place they fit inside the country outline (range
and maximum reported separately); fake high grounds are same-size sets drawn from the
cells under 300 m; fake pooled ranges are same-size sets drawn from all the land matched
band by band on the pooled cells' elevation bands (the pooled cells hold most of Hungary's
highest cells, so a matched set cannot be drawn from outside them alone); fake Balatons
are same-size sets drawn from the non-Balaton land matched band by band on the Balaton
cells' elevation bands; fake Danube and Tisza plains are same-size sets drawn from the under-150 m land outside
each plain (the pooled plains are most of the low land, so no same-size fake pooled plain
fits in the low land outside them). Each fake is compared
in the same way as the real group.
Sensitivity: the main ratios are also shown for the two period halves 2010-2017 and
2018-2025, the high ratio west and east of 19.5 E, the Balaton ratio for its western and
eastern basins, and the pooled-plain ratio north and south of 47.0 N.
No two elevation bands overlap, the Bükk and Mátra boxes do not overlap, the two Balaton
rectangles do not overlap and the two plains do not overlap, so no stroke is counted
twice within any of those groupings."""
import csv, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from fetch import read
from grid import keep, regrid
RNG = np.random.default_rng(1)
E = 1e-6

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

# Groups fixed in advance; see the docstring. E keeps a centre that is meant to sit
# exactly on a box edge from falling outside it through binary rounding.
bukk = land & (elev >= 300) & (Y >= 47.95 - E) & (Y <= 48.15 + E) & (X >= 20.35 - E) & (X <= 20.75 + E)
matra = land & (elev >= 300) & (Y >= 47.75 - E) & (Y <= 47.95 + E) & (X >= 19.65 - E) & (X <= 20.15 + E)
pooled = bukk | matra
bal_w = land & (Y >= 46.65 - E) & (Y <= 46.85 + E) & (X >= 17.25 - E) & (X <= 17.75 + E)
bal_e = land & (Y >= 46.85 - E) & (Y <= 47.05 + E) & (X >= 17.85 - E) & (X <= 18.15 + E)
balaton = bal_w | bal_e
danube = land & (elev < 150) & (X >= 18.3 - E) & (X < 20.3 - E) & (Y <= 47.3 + E)
tisza = land & (elev < 150) & (X >= 20.3 - E) & (Y <= 48.0 + E)
plains = danube | tisza
print('land cells', int(land.sum()), '| Bükk cells', int(bukk.sum()), '| Mátra cells', int(matra.sum()),
      '| pooled range cells', int(pooled.sum()), '| Balaton west cells', int(bal_w.sum()),
      '| Balaton east cells', int(bal_e.sum()), '| Balaton cells', int(balaton.sum()),
      '| Danube plain cells', int(danube.sum()), '| Tisza plain cells', int(tisza.sum()),
      '| pooled plain cells', int(plains.sum()),
      '| mean elevation Bükk/Mátra/Balaton/Danube/Tisza',
      [round(float(elev[m].mean())) for m in (bukk, matra, balaton, danube, tisza)])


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


bands = [('At least 500 m', land & (elev >= 500)),
         ('400 to 500 m', land & (elev >= 400) & (elev < 500)),
         ('300 to 400 m', land & (elev >= 300) & (elev < 400)),
         ('200 to 300 m', land & (elev >= 200) & (elev < 300)),
         ('150 to 200 m', land & (elev >= 150) & (elev < 200)),
         ('Under 150 m', land & (elev < 150))]
low = bands[-1][1]
print('| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|')
for name, m in bands[:-1]:
    show(name, m, low)
high = land & (elev >= 300)
show('**At least 300 m, pooled, against under 300 m**', high, land & ~high)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'At least 300 m, {label}', high, land & ~high, sel)

for nm, m in (('Bükk', bukk), ('Mátra', matra)):
    show(f'{nm} (at least 300 m in its box) against the under-150 m land', m, low)
show('**Bükk and Mátra pooled, against under 300 m**', pooled, land & (elev < 300))
show('Pooled ranges, against the rest of the country', pooled, land & ~pooled)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'Pooled ranges, {label}', pooled, land & ~pooled, sel)
show('Pooled ranges against the pooled plains', pooled, plains)

show('Lake Balaton cells against the rest of the country', balaton, land & ~balaton)
show('Balaton western basin against the rest of the country', bal_w, land & ~bal_w)
show('Balaton eastern basin against the rest of the country', bal_e, land & ~bal_e)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'Lake Balaton against the rest, {label}', balaton, land & ~balaton, sel)

show('Danube plain against the other under-150 m land', danube, low & ~danube)
show('Tisza plain against the other under-150 m land', tisza, low & ~tisza)
show('**Danube and Tisza plains pooled, against the other under-150 m land**', plains, low & ~plains)
show('Pooled plains against the rest of the country', plains, land & ~plains)
show('Danube plain against the Tisza plain', danube, tisza)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'Pooled plains against the other low land, {label}', plains, low & ~plains, sel)
    show(f'Danube plain against the Tisza plain, {label}', danube, tisza, sel)

# Sensitivity splits: period halves and geography, pooled ratios only.
for nm, a, b in (('high', high, land & ~high), ('Bükk', bukk, low), ('Mátra', matra, low),
                 ('pooled ranges', pooled, land & ~pooled), ('Balaton', balaton, land & ~balaton),
                 ('Danube plain', danube, low & ~danube), ('Tisza plain', tisza, low & ~tisza),
                 ('pooled plains', plains, low & ~plains), ('Danube against Tisza', danube, tisza)):
    for lab, ys in (('2010-2017', range(0, 8)), ('2018-2025', range(8, 16))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b, regs in (('high', high, land & ~high, (('west of 19.5 E', X < 19.5), ('east of 19.5 E', X >= 19.5))),
                       ('pooled plains', plains, low & ~plains, (('north of 47.0 N', Y >= 47.0), ('south of 47.0 N', Y < 47.0)))):
    for lab, reg in regs:
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum():
            A = GY[..., aa].sum() / KM2[aa].sum(); B = GY[..., bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
# Pooled against mean of yearly ratios, and years above 1.
for nm, a, b in (('high', high, land & ~high), ('Bükk', bukk, low), ('Mátra', matra, low),
                 ('pooled ranges', pooled, land & ~pooled), ('Balaton', balaton, land & ~balaton),
                 ('Danube plain', danube, low & ~danube), ('Tisza plain', tisza, low & ~tisza),
                 ('pooled plains', plains, low & ~plains), ('Danube against Tisza', danube, tisza)):
    A = GY[..., a].sum(axis=(1, 2)) / KM2[a].sum()
    B = GY[..., b].sum(axis=(1, 2)) / KM2[b].sum()
    yr = A / B
    print(f'{nm} cells {int(a.sum())} | pooled {A.sum() / B.sum():.2f} | mean of yearly ratios {yr.mean():.2f} '
          f'| years above 1: {(yr > 1).sum()} of {len(years)} | yearly ratios ' + ' '.join(f'{v:.2f}' for v in yr))

total = G.sum(0)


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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Hungary'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')


chance('Bükk cells', bukk)
chance('Mátra cells', matra)
chance('pooled range cells', pooled)
chance('Balaton cells', balaton)
chance('Danube plain cells', danube)
chance('Tisza plain cells', tisza)
chance('pooled plain cells', plains)
# Fake high grounds: same number of cells, drawn from the cells under 300 m,
# compared with the rest of the country.
pool = np.argwhere(land & (elev < 300))
real_h = dens(high) / dens(land & ~high)
F = []
for _ in range(2000):
    sel = pool[RNG.choice(len(pool), int(high.sum()), replace=False)]
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(land & ~m))
F = np.array(F)
print(f'fake high grounds: real {real_h:.2f} | 2000 same-size sets from cells under 300 m: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_h).sum()}')
# Fake pooled ranges and fake Balatons: same size, matched band by band on the real
# group's elevation bands, compared with the rest. Fake ranges are drawn from all the
# land, because the pooled cells hold most of Hungary's highest cells and a matched set
# cannot be drawn from outside them alone; fake Balatons from the non-Balaton land.
band_edges = [(500, 1e9), (400, 500), (300, 400), (200, 300), (150, 200), (0, 150)]
for nm, feat, outside in (('fake pooled ranges', pooled, False), ('fake Balatons', balaton, True)):
    real_f = dens(feat) / dens(land & ~feat)
    F = []
    for _ in range(2000):
        m = np.zeros(land.shape, bool)
        for lo_e, hi_e in band_edges:
            want = int((feat & (elev >= lo_e) & (elev < hi_e)).sum())
            pool_b = np.argwhere(land & (~feat if outside else True) & (elev >= lo_e) & (elev < hi_e))
            if want:
                sel = pool_b[RNG.choice(len(pool_b), want, replace=False)]
                m[sel[:, 0], sel[:, 1]] = True
        F.append(dens(m) / dens(land & ~m))
    F = np.array(F)
    print(f'{nm}: real {real_f:.2f} | 2000 elevation-band-matched sets from {'the land outside the group' if outside else 'all the land'}: '
          f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
          f'maximum {F.max():.2f} | as high as the real one: {(F >= real_f).sum()}')
# Fake Danube and Tisza plains: same number of cells, drawn from the under-150 m land
# outside each plain, compared with the remaining under-150 m land. The pooled plains
# are most of the low land, so no same-size fake pooled plain fits outside them.
for nm, feat in (('fake Danube plains', danube), ('fake Tisza plains', tisza)):
    pool_f = np.argwhere(low & ~feat)
    real_f = dens(feat) / dens(low & ~feat)
    F = []
    for _ in range(2000):
        sel = pool_f[RNG.choice(len(pool_f), int(feat.sum()), replace=False)]
        m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
        F.append(dens(m) / dens(low & ~m))
    F = np.array(F)
    print(f'{nm}: real {real_f:.2f} | 2000 same-size sets from the under-150 m land outside the plain: '
          f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
          f'maximum {F.max():.2f} | as high as the real one: {(F >= real_f).sum()}')
t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('at least 300 m', high), ('Bükk', bukk), ('Mátra', matra), ('pooled ranges', pooled),
              ('Balaton', balaton), ('Danube plain', danube), ('Tisza plain', tisza), ('pooled plains', plains)):
    print(f'{nm}: counted strokes {round(float(total[m].sum()))} | stroke share {float(total[m].sum() / total[land].sum()):.3f} '
          f'| area share {float(KM2[m].sum() / KM2[land].sum()):.3f} | density {dens(m) / len(years):.2f} per km2 a year')
print('grid cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years))
print('strokes by calendar month %', [round(100 * float(G[[k for k, (y, m) in enumerate(months) if m == mm]][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(G[[k for k, (yy, m) in enumerate(months) if yy == y]][:, land].sum()))) for y in years])
# Power framing, recomputed from the counted strokes above: what the high ground would
# hold at parity and at Romania's and Bulgaria's high-ground ratios, what the Balaton
# cells would hold at parity and at North Macedonia's pooled-lakes ratio, and what the
# pooled plains would hold at parity with the other low land.
print(f'power high ground: counted {round(float(total[high].sum()))} | at parity with the lower land '
      f'{round(float(total[high].sum()) / real_h)} | at 1.45 times the lower land (Romania high ground) '
      f'{round(float(total[high].sum()) * 1.45 / real_h)} | at 1.81 times the lower land (Bulgaria) '
      f'{round(float(total[high].sum()) * 1.81 / real_h)}')
real_b = dens(balaton) / dens(land & ~balaton)
print(f'power Balaton: counted {round(float(total[balaton].sum()))} | at parity with the rest '
      f'{round(float(total[balaton].sum()) / real_b)} | at 0.59 times the rest (North Macedonia pooled lakes) '
      f'{round(float(total[balaton].sum()) * 0.59 / real_b)}')
real_pl = dens(plains) / dens(low & ~plains)
print(f'power pooled plains: counted {round(float(total[plains].sum()))} | at parity with the other low land '
      f'{round(float(total[plains].sum()) / real_pl)}')
# Quality forensics: source cell-months in the box, months present, grid cell extremes.
print(f'forensics: months {len(months)} from {months[0]} to {months[-1]} | largest source cell-month in box '
      f'{round(float(n.max()))} counted strokes | centre-inside cells {int(land.sum())} | '
      f'grid cell strokes min {round(float(total[land].min()))} max {round(float(total[land].max()))} | '
      f'empty centre-inside cells {int((land & (total <= 0)).sum())}')
