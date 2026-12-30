"""Switzerland: does lightning prefer the Alps, the Jura, the big lakes, or the Plateau? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that fetch.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested; the minimum
feature these cells can show is a mountain range, a large lake or a plain. Questions, all
picked before any figures were looked at, boxes and thresholds fixed in advance from the map
of the ranges, lakes and Plateau: the high ground against the low land, with Switzerland's
own bands (at least 2,000 m, then 1,500-2,000, 1,000-1,500 and 700-1,000 m, against the
under-700 m land, pooled at least 1,500 m against under 1,500 m); the Jura (cells centred
46.95-47.65 N, 6.05-7.85 E, mean elevation at least 700 m) against the under-700 m land;
three named Alpine groups at least 1,500 m, the Bernese Alps (46.35-46.85 N, 7.35-8.35 E),
the Pennine Alps (45.85-46.35 N, 7.05-8.15 E) and the Graubünden Alps (46.35-46.95 N,
9.35-10.45 E), separately and pooled against the rest of the country; the big lakes against
the rest of the country, as the big lakes are tested in North Macedonia, Albania, Armenia
and Tanzania, their cells fixed in advance by rectangles following each lake, shore and
water cells together: Geneva (46.15-46.55 N, 6.05-6.95 E), Neuchâtel (46.75-47.15 N,
6.65-7.15 E), Constance (47.45-47.75 N, 9.05-9.65 E), Lucerne (46.85-47.15 N, 8.15-8.65 E)
and Zurich (47.25-47.35 N, 8.45-8.95 E), separately and pooled; the Plateau (mean elevation
under 700 m, centres at or north of 46.85 N) against the other under-700 m land; the southern
low land (under 700 m, centres south of 46.35 N) against the Plateau; and the south of the
country (centres south of 46.35 N) against the north, all heights together and within the
high and low land separately. Switzerland is landlocked, so there is no coast or land-sea
test here; Lake Constance is shared with Germany and Austria, so only its Swiss shore cells
are in the grid.
Method: the 0.1 degree cells of the grid are grouped by their mean elevation
(elevation.csv, from the Copernicus DEM, see test.md; sampled points above sea level count
as land, so the lake surfaces count too), each band shown separately. Each group is compared
pooled and as a mean of yearly ratios, because grouping can flip a result. The ranges (95 %)
come from resampling whole years, and separately whole months, 2,000 times: strokes arrive
in storms, so single strokes are not independent, and with monthly data the year and the
month are the clusters that can be resampled. That is the monthly-data adaptation of
resampling whole storm days.
Chance: the Jura, pooled-Alps, Geneva, Constance, pooled-lake and Plateau outlines are each
moved to every other place they fit inside the country outline (range and maximum reported
separately); fake high grounds are same-size sets drawn from the cells under 1,500 m; fake
pooled Alps and fake pooled lakes are same-size sets matched band by band on the real
group's elevation bands, the Alps drawn from all the land (they hold most of the highest
cells, so a matched set cannot be drawn from outside them alone) and the lakes from the
non-lake land; fake Plateaus are same-size sets drawn from the under-700 m land outside the
Plateau. Each fake is compared in the same way as the real group.
Sensitivity: the main ratios are also shown for the two period halves 2010-2017 and
2018-2025, the high ratio west and east of 8.2 E and north and south of 46.35 N, the pooled
lake ratio west and east of 8.2 E, and the Plateau ratio west and east of 8.2 E.
No two elevation bands overlap, the three Alpine boxes do not overlap and the five lake
rectangles do not overlap, so no stroke is counted twice within any of those groupings."""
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
def box(la0, la1, lo0, lo1):
    return land & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)

jura = box(46.95, 47.65, 6.05, 7.85) & (elev >= 700)
bernese = box(46.35, 46.85, 7.35, 8.35) & (elev >= 1500)
pennine = box(45.85, 46.35, 7.05, 8.15) & (elev >= 1500)
graubunden = box(46.35, 46.95, 9.35, 10.45) & (elev >= 1500)
alps = bernese | pennine | graubunden
geneva = box(46.15, 46.55, 6.05, 6.95)
neuchatel = box(46.75, 47.15, 6.65, 7.15)
constance = box(47.45, 47.75, 9.05, 9.65)
lucerne = box(46.85, 47.15, 8.15, 8.65)
zurich = box(47.25, 47.35, 8.45, 8.95)
lakes = geneva | neuchatel | constance | lucerne | zurich
low = land & (elev < 700)
plateau = low & (Y >= 46.85 - E)
south_low = low & (Y < 46.35 - E)
south = land & (Y < 46.35 - E)
high = land & (elev >= 1500)
print('land cells', int(land.sum()), '| Jura cells', int(jura.sum()),
      '| Bernese cells', int(bernese.sum()), '| Pennine cells', int(pennine.sum()),
      '| Graubünden cells', int(graubunden.sum()), '| pooled Alps cells', int(alps.sum()),
      '| Geneva cells', int(geneva.sum()), '| Neuchâtel cells', int(neuchatel.sum()),
      '| Constance cells', int(constance.sum()), '| Lucerne cells', int(lucerne.sum()),
      '| Zurich cells', int(zurich.sum()), '| pooled lake cells', int(lakes.sum()),
      '| Plateau cells', int(plateau.sum()), '| southern low cells', int(south_low.sum()),
      '| south cells', int(south.sum()), '| high cells', int(high.sum()),
      '| mean elevation Jura/Alps/lakes/Plateau/south',
      [round(float(elev[m].mean())) for m in (jura, alps, lakes, plateau, south)])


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
bands = [('At least 2,000 m', land & (elev >= 2000)),
         ('1,500 to 2,000 m', land & (elev >= 1500) & (elev < 2000)),
         ('1,000 to 1,500 m', land & (elev >= 1000) & (elev < 1500)),
         ('700 to 1,000 m', land & (elev >= 700) & (elev < 1000)),
         ('Under 700 m', low)]
print('| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|')
for name, m in bands[:-1]:
    show(name, m, low)
show('**At least 1,500 m, pooled, against under 1,500 m**', high, land & ~high)
for label, sel in SEASONS:
    show(f'At least 1,500 m, {label}', high, land & ~high, sel)

show('Jura (at least 700 m in its box) against the under-700 m land', jura, low)
for label, sel in SEASONS:
    show(f'Jura, {label}', jura, low, sel)
for nm, m in (('Bernese Alps', bernese), ('Pennine Alps', pennine), ('Graubünden Alps', graubunden)):
    show(f'{nm} (at least 1,500 m in its box) against the under-700 m land', m, low)
show('**Named Alps pooled, against under 1,500 m**', alps, land & (elev < 1500))
show('Named Alps pooled, against the rest of the country', alps, land & ~alps)
for label, sel in SEASONS:
    show(f'Named Alps pooled, {label}', alps, land & ~alps, sel)
show('Named Alps pooled against the Plateau', alps, plateau)
show('Jura against the named Alps pooled', jura, alps)

for nm, m in (('Lake Geneva', geneva), ('Lake Neuchâtel', neuchatel), ('Lake Constance', constance),
              ('Lake Lucerne', lucerne), ('Lake Zurich', zurich)):
    show(f'{nm} cells against the rest of the country', m, land & ~m)
show('**Pooled big lakes against the rest of the country**', lakes, land & ~lakes)
for label, sel in SEASONS:
    show(f'Pooled big lakes against the rest, {label}', lakes, land & ~lakes, sel)

show('Plateau against the other under-700 m land', plateau, low & ~plateau)
show('Plateau against the rest of the country', plateau, land & ~plateau)
show('Southern low land against the Plateau', south_low, plateau)
for label, sel in SEASONS:
    show(f'Plateau against the other low land, {label}', plateau, low & ~plateau, sel)
    show(f'Southern low land against the Plateau, {label}', south_low, plateau, sel)

show('**South of 46.35 N against the north**', south, land & ~south)
show('South against north, high land only (at least 1,500 m)', south & high, high & ~south)
show('South against north, low land only (under 700 m)', south & low, low & ~south)
for label, sel in SEASONS:
    show(f'South against north, {label}', south, land & ~south, sel)

MAIN = (('high', high, land & ~high), ('Jura', jura, low), ('Bernese', bernese, low),
        ('Pennine', pennine, low), ('Graubünden', graubunden, low),
        ('pooled Alps', alps, land & ~alps), ('Geneva', geneva, land & ~geneva),
        ('Neuchâtel', neuchatel, land & ~neuchatel), ('Constance', constance, land & ~constance),
        ('Lucerne', lucerne, land & ~lucerne), ('Zurich', zurich, land & ~zurich),
        ('pooled lakes', lakes, land & ~lakes), ('Plateau', plateau, low & ~plateau),
        ('southern low against Plateau', south_low, plateau), ('south against north', south, land & ~south))
# Sensitivity splits: period halves and geography, pooled ratios only.
for nm, a, b in MAIN:
    for lab, ys in (('2010-2017', range(0, 8)), ('2018-2025', range(8, 16))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b, regs in (('high', high, land & ~high, (('west of 8.2 E', X < 8.2), ('east of 8.2 E', X >= 8.2),
                                                     ('south of 46.35 N', Y < 46.35), ('north of 46.35 N', Y >= 46.35))),
                       ('pooled lakes', lakes, land & ~lakes, (('west of 8.2 E', X < 8.2), ('east of 8.2 E', X >= 8.2))),
                       ('Plateau', plateau, low & ~plateau, (('west of 8.2 E', X < 8.2), ('east of 8.2 E', X >= 8.2)))):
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Switzerland'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')


chance('Jura cells', jura)
chance('pooled Alps cells', alps)
chance('Geneva cells', geneva)
chance('Constance cells', constance)
chance('pooled lake cells', lakes)
chance('Plateau cells', plateau)
# Fake high grounds: same number of cells, drawn from the cells under 1,500 m,
# compared with the rest of the country.
pool = np.argwhere(land & (elev < 1500))
real_h = dens(high) / dens(land & ~high)
F = []
for _ in range(2000):
    sel = pool[RNG.choice(len(pool), int(high.sum()), replace=False)]
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(land & ~m))
F = np.array(F)
print(f'fake high grounds: real {real_h:.2f} | 2000 same-size sets from cells under 1,500 m: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_h).sum()}')
# Fake pooled Alps and fake pooled lakes: same size, matched band by band on the real
# group's elevation bands, compared with the rest. Fake Alps are drawn from all the
# land, because the pooled cells hold most of Switzerland's highest cells and a matched set
# cannot be drawn from outside them alone; fake lakes from the non-lake land.
band_edges = [(2000, 1e9), (1500, 2000), (1000, 1500), (700, 1000), (0, 700)]
for nm, feat, outside in (('fake pooled Alps', alps, False), ('fake pooled lakes', lakes, True)):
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
# Fake Plateaus: same number of cells, drawn from the under-700 m land outside the
# Plateau, compared with the remaining under-700 m land.
pool_f = np.argwhere(low & ~plateau)
real_p = dens(plateau) / dens(low & ~plateau)
if len(pool_f) >= int(plateau.sum()):
    F = []
    for _ in range(2000):
        sel = pool_f[RNG.choice(len(pool_f), int(plateau.sum()), replace=False)]
        m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
        F.append(dens(m) / dens(low & ~m))
    F = np.array(F)
    print(f'fake Plateaus: real {real_p:.2f} | 2000 same-size sets from the under-700 m land outside the Plateau: '
          f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
          f'maximum {F.max():.2f} | as high as the real one: {(F >= real_p).sum()}')
else:
    print(f'fake Plateaus: real {real_p:.2f} | the Plateau is most of the low land, so no same-size fake '
          f'Plateau fits in the low land outside it ({len(pool_f)} cells outside, {int(plateau.sum())} in the Plateau)')
t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('at least 1,500 m', high), ('Jura', jura), ('named Alps pooled', alps),
              ('pooled lakes', lakes), ('Plateau', plateau), ('south of 46.35 N', south),
              ('south of 46.0 N (outside the DWD grid)', land & (Y < 46.0))):
    print(f'{nm}: counted strokes {round(float(total[m].sum()))} | stroke share {float(total[m].sum() / total[land].sum()):.3f} '
          f'| area share {float(KM2[m].sum() / KM2[land].sum()):.3f} | cells {int(m.sum())} '
          f'| density {dens(m) / len(years):.2f} per km2 a year')
print('grid cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years))
print('strokes by calendar month %', [round(100 * float(G[[k for k, (y, m) in enumerate(months) if m == mm]][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(G[[k for k, (yy, m) in enumerate(months) if yy == y]][:, land].sum()))) for y in years])
# Power framing, recomputed from the counted strokes above: what the high ground would
# hold at parity and at Austria's and Hungary's high-ground ratios, what the pooled lake
# cells would hold at parity and at North Macedonia's pooled-lakes ratio, and what the
# Plateau would hold at parity with the other low land.
print(f'power high ground: counted {round(float(total[high].sum()))} | at parity with the lower land '
      f'{round(float(total[high].sum()) / real_h)} | at 1.25 times the lower land (Hungary high ground) '
      f'{round(float(total[high].sum()) * 1.25 / real_h)} | at 1.42 times the lower land (Austria high ground, hours) '
      f'{round(float(total[high].sum()) * 1.42 / real_h)}')
real_l = dens(lakes) / dens(land & ~lakes)
print(f'power pooled lakes: counted {round(float(total[lakes].sum()))} | at parity with the rest '
      f'{round(float(total[lakes].sum()) / real_l)} | at 0.59 times the rest (North Macedonia pooled lakes) '
      f'{round(float(total[lakes].sum()) * 0.59 / real_l)}')
print(f'power Plateau: counted {round(float(total[plateau].sum()))} | at parity with the other low land '
      f'{round(float(total[plateau].sum()) / real_p)}')
# Quality forensics: source cell-months in the box, months present, grid cell extremes.
print(f'forensics: months {len(months)} from {months[0]} to {months[-1]} | largest source cell-month in box '
      f'{round(float(n.max()))} counted strokes | centre-inside cells {int(land.sum())} | '
      f'grid cell strokes min {round(float(total[land].min()))} max {round(float(total[land].max()))} | '
      f'empty centre-inside cells {int((land & (total <= 0)).sum())}')
