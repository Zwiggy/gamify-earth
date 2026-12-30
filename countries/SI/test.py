"""Slovenia: does lightning prefer the Julian Alps, Karawanks and Kamnik-Savinja Alps, the Adriatic coast, or lakes Bled, Bohinj and Cerknica? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that fetch.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested; the minimum
feature these cells can show is a mountain range, a coastline, a large lake or a plain.
Questions, all picked before any figures were looked at, boxes and thresholds fixed in
advance from the map of the ranges, coast, lakes and plain: the high ground against the low
land, with Slovenia's own bands (at least 1,200 m, then 900-1,200, 650-900 and 400-650 m,
against the under-400 m land, pooled at least 900 m against under 900 m); three named ranges
at least 900 m, the Julian Alps (Julijske Alpe, cells centred 46.1-46.45 N, 13.4-14.0 E),
the Karawanks (Karavanke, 46.4-46.6 N, 14.0-15.1 E) and the Kamnik-Savinja Alps
(Kamnisko-Savinjske Alpe, 46.15-46.4 N, 14.4-15.1 E), separately and pooled against the rest
of the country; the Adriatic coast cells against the inland, and paired land against sea,
as in Croatia, Bosnia and Herzegovina, Albania, Montenegro and Australia; the three big
lakes against the rest of the country, as the big lakes are tested in North Macedonia,
Albania, Armenia and Tanzania, their cells fixed in advance by rectangles following each
lake, shore and water cells together: Lake Bled (Blejsko jezero, 46.3-46.45 N, 14.0-14.2 E),
Lake Bohinj (Bohinjsko jezero, 46.25-46.35 N, 13.8-14.0 E) and Lake Cerknica
(Cerknisko jezero, 45.7-45.85 N, 14.3-14.5 E), separately and pooled; the Pannonian plain
in the north-east (Pomurje and Prekmurje, under 250 m, 46.5-46.9 N, 15.9-16.65 E) against
the other under-400 m land; and the west of the country (centres west of 14.8 E) against
the east, all heights together and within the high and low land separately. Coast cells
are land cells with a sea cell among their four neighbours, sea being cells inside no
country outline in the repo border file and connected to the edge of the box, fixed in
advance, so a sliver between simplified border rings inland does not make a coast.
Land against sea is paired:
each coast cell is paired with the sea cell two cells south-west on the same diagonal
where that cell is sea, no sea cell used twice, and chance is swapping the land and sea
labels inside the pairs. The three range boxes do not overlap and the three lake
rectangles do not overlap; the Bled and Bohinj rectangles touch the range boxes on the
map, but the lake cells are low and the range cells at least 900 m, so no cell is in both
groups.
Method: the 0.1 degree cells of the grid are grouped by their mean elevation
(elevation.csv, from the Copernicus DEM, see test.md; sampled points above sea level count
as land, so the lake surfaces count too and the sea surface is out), each band shown
separately. Each group is compared pooled and as a mean of yearly ratios, because grouping
can flip a result. The ranges (95 %) come from resampling whole years, and separately
whole months, 2,000 times: strokes arrive in storms, so single strokes are not
independent, and with monthly data the year and the month are the clusters that can be
resampled. That is the monthly-data adaptation of resampling whole storm days.
Chance: the pooled-range, pooled-lake, plain and coast outlines are each moved to every
other place they fit inside the country outline (range and maximum reported separately);
fake high grounds are same-size sets drawn from the cells under 900 m; fake pooled ranges
and fake pooled lakes are same-size sets matched band by band on the real group's
elevation bands (900 m and over, 650-900, 400-650, under 400 m), the ranges drawn from all
the land (they hold most of the highest cells, so a matched set cannot be drawn from
outside them alone) and the lakes from the non-lake land; fake plains are same-size sets
drawn from the under-400 m land outside the plain; fake coasts are same-size sets drawn
from inland cells under 500 m, the coast cells' own low band. Each fake is compared in
the same way as the real group.
Sensitivity: the main ratios are also shown for the two period halves 2010-2017 and
2018-2025, the high ratio west and east of 14.8 E and north and south of 46.1 N, and the
pooled-range ratio west and east of 14.8 E.
No two elevation bands overlap, so no stroke is counted twice within any grouping."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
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

# Sea, fixed before looking at any figures: cells whose centre is inside no country
# outline in the repo border file. On this box that is the Adriatic Sea, south-west of
# the coast, and the Gulf of Trieste.
any_land = np.zeros(len(X.ravel()), bool)
pts = np.c_[X.ravel(), Y.ravel()]
for b in BORDERS.values():
    for r in b['rings']:
        r = np.array(r)
        if r[:, 0].max() < W[0] or r[:, 0].min() > W[-1] + .1 or r[:, 1].max() < S[0] or r[:, 1].min() > S[-1] + .1:
            continue
        any_land |= Path(r).contains_points(pts)
sea = ~any_land.reshape(X.shape)
# Only the sea connected to the edge of the box counts: a cell inside no outline but
# ringed by land is a sliver between simplified border rings, not the Adriatic.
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
print('cells inside no outline', int(sea.sum()), '| of those, sea connected to the box edge', int(reach.sum()))
sea = reach
near_sea = np.zeros(land.shape, bool)
near_sea[1:, :] |= sea[:-1, :]; near_sea[:-1, :] |= sea[1:, :]
near_sea[:, 1:] |= sea[:, :-1]; near_sea[:, :-1] |= sea[:, 1:]
coast = land & near_sea
inland = land & ~coast

# Groups fixed in advance; see the docstring. E keeps a centre that is meant to sit
# exactly on a box edge from falling outside it through binary rounding.
def box(la0, la1, lo0, lo1):
    return land & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)

julian = box(46.1, 46.45, 13.4, 14.0) & (elev >= 900)
karawanks = box(46.4, 46.6, 14.0, 15.1) & (elev >= 900)
kamnik = box(46.15, 46.4, 14.4, 15.1) & (elev >= 900)
ranges = julian | karawanks | kamnik
bled = box(46.3, 46.45, 14.0, 14.2)
bohinj = box(46.25, 46.35, 13.8, 14.0)
cerknica = box(45.7, 45.85, 14.3, 14.5)
lakes = bled | bohinj | cerknica
low = land & (elev < 400)
plain = box(46.5, 46.9, 15.9, 16.65) & (elev < 250)
west = land & (X < 14.8)
high = land & (elev >= 900)
print('land cells', int(land.sum()), '| Julian Alps cells', int(julian.sum()),
      '| Karawanks cells', int(karawanks.sum()), '| Kamnik-Savinja Alps cells', int(kamnik.sum()),
      '| pooled range cells', int(ranges.sum()), '| coast cells', int(coast.sum()),
      '| Lake Bled cells', int(bled.sum()), '| Lake Bohinj cells', int(bohinj.sum()),
      '| Lake Cerknica cells', int(cerknica.sum()), '| pooled lake cells', int(lakes.sum()),
      '| Pannonian plain cells', int(plain.sum()), '| west cells', int(west.sum()),
      '| high cells', int(high.sum()),
      '| mean elevation ranges/coast/lakes/plain/west',
      [round(float(elev[m].mean())) for m in (ranges, coast, lakes, plain, west)])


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


SEASONS = (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
           ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4]))
bands = [('At least 1,200 m', land & (elev >= 1200)),
         ('900 to 1,200 m', land & (elev >= 900) & (elev < 1200)),
         ('650 to 900 m', land & (elev >= 650) & (elev < 900)),
         ('400 to 650 m', land & (elev >= 400) & (elev < 650)),
         ('Under 400 m', low)]
print('| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|')
for name, m in bands[:-1]:
    show(name, m, low)
show('**At least 900 m, pooled, against under 900 m**', high, land & ~high)
for label, sel in SEASONS:
    show(f'At least 900 m, {label}', high, land & ~high, sel)

for nm, m in (('Julian Alps', julian), ('Karawanks', karawanks), ('Kamnik-Savinja Alps', kamnik)):
    show(f'{nm} (at least 900 m in its box) against the under-400 m land', m, low)
show('**Named ranges pooled, against under 900 m**', ranges, land & (elev < 900))
show('Named ranges pooled, against the rest of the country', ranges, land & ~ranges)
for label, sel in SEASONS:
    show(f'Named ranges pooled, {label}', ranges, land & ~ranges, sel)
show('Named ranges pooled against the Pannonian plain', ranges, plain)

show('**Adriatic coast cells against the inland**', coast, inland)
for label, sel in SEASONS:
    show(f'Coast against the inland, {label}', coast, inland, sel)

for nm, m in (('Lake Bled', bled), ('Lake Bohinj', bohinj), ('Lake Cerknica', cerknica)):
    show(f'{nm} cells against the rest of the country', m, land & ~m)
show('**Pooled big lakes against the rest of the country**', lakes, land & ~lakes)
for label, sel in SEASONS:
    show(f'Pooled big lakes against the rest, {label}', lakes, land & ~lakes, sel)

show('**Pannonian plain against the other under-400 m land**', plain, low & ~plain)
show('Pannonian plain against the rest of the country', plain, land & ~plain)
for label, sel in SEASONS:
    show(f'Pannonian plain against the other low land, {label}', plain, low & ~plain, sel)

show('**West of 14.8 E against the east**', west, land & ~west)
show('West against east, high land only (at least 900 m)', west & high, high & ~west)
show('West against east, low land only (under 400 m)', west & low, low & ~west)
for label, sel in SEASONS:
    show(f'West against east, {label}', west, land & ~west, sel)

MAIN = (('high', high, land & ~high), ('Julian Alps', julian, low),
        ('Karawanks', karawanks, low), ('Kamnik-Savinja Alps', kamnik, low),
        ('pooled ranges', ranges, land & ~ranges), ('coast', coast, inland),
        ('Lake Bled', bled, land & ~bled), ('Lake Bohinj', bohinj, land & ~bohinj),
        ('Lake Cerknica', cerknica, land & ~cerknica),
        ('pooled lakes', lakes, land & ~lakes),
        ('Pannonian plain', plain, low & ~plain), ('west against east', west, land & ~west))
# Sensitivity splits: period halves and geography, pooled ratios only.
for nm, a, b in MAIN:
    for lab, ys in (('2010-2017', range(0, 8)), ('2018-2025', range(8, 16))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b, regs in (('high', high, land & ~high, (('west of 14.8 E', X < 14.8), ('east of 14.8 E', X >= 14.8),
                                                     ('south of 46.1 N', Y < 46.1), ('north of 46.1 N', Y >= 46.1))),
                       ('pooled ranges', ranges, land & ~ranges, (('west of 14.8 E', X < 14.8), ('east of 14.8 E', X >= 14.8))),
                       ('coast', coast, inland, (('south of 46.1 N', Y < 46.1), ('north of 46.1 N', Y >= 46.1)))):
    for lab, reg in regs:
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum():
            A = GY[..., aa].sum() / KM2[aa].sum(); B = GY[..., bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
# Pooled against mean of yearly ratios, and years above 1.
for nm, a, b in MAIN:
    A = GY[..., a].sum(axis=(1, 2)) / KM2[a].sum()
    B = GY[..., b].sum(axis=(1, 2)) / KM2[b].sum()
    yr = A / B
    print(f'{nm} cells {int(a.sum())} | pooled {A.sum() / B.sum():.2f} | mean of yearly ratios {yr.mean():.2f} '
          f'| years above 1: {(yr > 1).sum()} of {len(years)} | yearly ratios ' + ' '.join(f'{v:.2f}' for v in yr))

total = G.sum(0)


def dens(m):
    return total[m].sum() / KM2[m].sum()


# Paired land against sea: coast cell with the sea cell two cells south-west, no sea cell twice.
pairs, used = [], set()
for i, j in zip(*np.where(coast)):
    if i - 2 >= 0 and j - 2 >= 0 and sea[i - 2, j - 2] and (i - 2, j - 2) not in used:
        pairs.append(((i, j), (i - 2, j - 2))); used.add((i - 2, j - 2))
la = np.array([total[p[0]] / KM2[p[0]] for p in pairs])
se = np.array([total[p[1]] / KM2[p[1]] for p in pairs])
real_ls = la.sum() / se.sum()
swap = []
for _ in range(2000):
    flip = RNG.random(len(pairs)) < .5
    swap.append(np.where(flip, se, la).sum() / np.where(flip, la, se).sum())
swap = np.array(swap)
print(f'land-sea pairs {len(pairs)} of {int(coast.sum())} coast cells | land {la.sum() / len(years):.2f} against sea '
      f'{se.sum() / len(years):.2f} strokes per km2 a year summed over pairs | pooled land/sea {real_ls:.2f} | '
      f'mean pair ratio {(la / se).mean():.2f} | pairs land ahead {(la > se).sum()} of {len(pairs)} | '
      f'swapped labels: middle {np.median(swap):.2f}, 95 % range {np.percentile(swap, 2.5):.2f} to '
      f'{np.percentile(swap, 97.5):.2f}, maximum {swap.max():.2f} | as high as the real one: {(swap >= real_ls).sum()} of 2000')
for label, sel in SEASONS:
    tt = GY[:, sel].sum(axis=(0, 1))
    print(f'land/sea {label}: pooled {sum(tt[p[0]] / KM2[p[0]] for p in pairs) / sum(tt[p[1]] / KM2[p[1]] for p in pairs):.2f}')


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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Slovenia'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')


chance('pooled range cells', ranges)
chance('pooled lake cells', lakes)
chance('Pannonian plain cells', plain)
chance('coast cells', coast)
# Fake high grounds: same number of cells, drawn from the cells under 900 m,
# compared with the rest of the country.
pool = np.argwhere(land & (elev < 900))
real_h = dens(high) / dens(land & ~high)
F = []
for _ in range(2000):
    sel = pool[RNG.choice(len(pool), int(high.sum()), replace=False)]
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(land & ~m))
F = np.array(F)
print(f'fake high grounds: real {real_h:.2f} | 2000 same-size sets from cells under 900 m: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_h).sum()}')
# Fake pooled ranges and fake pooled lakes: same size, matched band by band on the
# real group's elevation bands, compared with the rest. Fake ranges are drawn from all
# the land, because the pooled cells hold most of Slovenia's highest cells and a matched
# set cannot be drawn from outside them alone; fake lakes from the non-lake land.
band_edges = [(900, 1e9), (650, 900), (400, 650), (0, 400)]
for nm, feat, outside in (('fake pooled ranges', ranges, False), ('fake pooled lakes', lakes, True)):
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
    print(f'{nm}: real {real_f:.2f} | 2000 elevation-band-matched sets from {"the land outside the group" if outside else "all the land"}: '
          f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
          f'maximum {F.max():.2f} | as high as the real one: {(F >= real_f).sum()}')
# Fake plains: same number of cells, drawn from the under-400 m land outside the
# plain, compared with the remaining under-400 m land.
pool_f = np.argwhere(low & ~plain)
real_l = dens(plain) / dens(low & ~plain)
if len(pool_f) >= int(plain.sum()):
    F = []
    for _ in range(2000):
        sel = pool_f[RNG.choice(len(pool_f), int(plain.sum()), replace=False)]
        m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
        F.append(dens(m) / dens(low & ~m))
    F = np.array(F)
    print(f'fake plains: real {real_l:.2f} | 2000 same-size sets from the under-400 m land outside the plain: '
          f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
          f'maximum {F.max():.2f} | as high as the real one: {(F >= real_l).sum()}')
else:
    print(f'fake plains: real {real_l:.2f} | the plain is most of the low land, so no same-size fake '
          f'plain fits in the low land outside it ({len(pool_f)} cells outside, {int(plain.sum())} in the plain)')
# Fake coasts: same number of cells, drawn from inland cells under 500 m, the coast
# cells' own low band, compared with the rest of the country.
pool_c = np.argwhere(inland & (elev < 500))
real_c = dens(coast) / dens(inland)
F = []
for _ in range(2000):
    sel = pool_c[RNG.choice(len(pool_c), int(coast.sum()), replace=False)]
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(land & ~m))
F = np.array(F)
print(f'fake coasts: real {real_c:.2f} | 2000 same-size sets from inland cells under 500 m: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_c).sum()}')
t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('at least 900 m', high), ('named ranges pooled', ranges), ('coast', coast),
              ('pooled lakes', lakes), ('Pannonian plain', plain),
              ('west of 14.8 E', west),
              ('inside the DWD grid (centre west of 15 E and north of 46 N)', land & (X < 15.0) & (Y > 46.0)),
              ('outside the DWD grid', land & ~((X < 15.0) & (Y > 46.0)))):
    print(f'{nm}: counted strokes {round(float(total[m].sum()))} | stroke share {float(total[m].sum() / total[land].sum()):.3f} '
          f'| area share {float(KM2[m].sum() / KM2[land].sum()):.3f} | cells {int(m.sum())} '
          f'| density {dens(m) / len(years):.2f} per km2 a year')
print('grid cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years),
      '| sea cells in box', int(sea.sum()))
print('strokes by calendar month %', [round(100 * float(G[[k for k, (y, m) in enumerate(months) if m == mm]][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(G[[k for k, (yy, m) in enumerate(months) if yy == y]][:, land].sum()))) for y in years])
# Power framing, recomputed from the counted strokes above: what the high ground would
# hold at parity and at Croatia's, Hungary's and Austria's high-ground ratios, what the
# pooled lake cells would hold at parity and at North Macedonia's pooled-lakes and
# Hungary's Balaton ratios, what the coast cells would hold at parity and at Croatia's
# coast ratio, and what the plain would hold at parity.
print(f'power high ground: counted {round(float(total[high].sum()))} | at parity with the lower land '
      f'{round(float(total[high].sum()) / real_h)} | at 1.22 times the lower land (Croatia high ground) '
      f'{round(float(total[high].sum()) * 1.22 / real_h)} | at 1.25 times the lower land (Hungary high ground) '
      f'{round(float(total[high].sum()) * 1.25 / real_h)} | at 1.42 times the lower land (Austria high ground, hours) '
      f'{round(float(total[high].sum()) * 1.42 / real_h)}')
real_r = dens(lakes) / dens(land & ~lakes)
print(f'power pooled lakes: counted {round(float(total[lakes].sum()))} | at parity with the rest '
      f'{round(float(total[lakes].sum()) / real_r)} | at 0.59 times the rest (North Macedonia pooled lakes) '
      f'{round(float(total[lakes].sum()) * 0.59 / real_r)} | at 0.93 times the rest (Hungary Lake Balaton) '
      f'{round(float(total[lakes].sum()) * 0.93 / real_r)}')
print(f'power coast: counted {round(float(total[coast].sum()))} | at parity with the inland '
      f'{round(float(total[coast].sum()) / real_c)} | at 1.68 times the inland (Croatia coast) '
      f'{round(float(total[coast].sum()) * 1.68 / real_c)}')
print(f'power Pannonian plain: counted {round(float(total[plain].sum()))} | at parity with the other low land '
      f'{round(float(total[plain].sum()) / real_l)}')
# Quality forensics: source cell-months in the box, months present, grid cell extremes,
# and the repo border outline as drawn.
rings = BORDERS['SI']['rings']
allpts = np.concatenate([np.array(r) for r in rings])
print(f'forensics: months {len(months)} from {months[0]} to {months[-1]} | largest source cell-month in box '
      f'{round(float(n.max()))} counted strokes | centre-inside cells {int(land.sum())} | '
      f'grid cell strokes min {round(float(total[land].min()))} max {round(float(total[land].max()))} | '
      f'empty centre-inside cells {int((land & (total <= 0)).sum())} | '
      f'border rings {len(rings)} points {[len(r) for r in rings]} | '
      f'outline span {allpts[:, 0].min():.2f}-{allpts[:, 0].max():.2f} E, {allpts[:, 1].min():.2f}-{allpts[:, 1].max():.2f} N | '
      f'land-share under 0.99 cells {int((land & (share < 0.99)).sum())} | '
      f'highest cell mean {float(elev[land].max()):.0f} m')
