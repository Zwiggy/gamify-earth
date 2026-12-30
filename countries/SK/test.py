"""Slovakia: does lightning prefer the High and Low Tatras, the big reservoirs, or the Danube and East Slovak plains? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that fetch.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested; the minimum
feature these cells can show is a mountain range, a large reservoir or a plain. Questions, all
picked before any figures were looked at, boxes and thresholds fixed in advance from the map
of the ranges, reservoirs and plains: the high ground against the low land, with Slovakia's
own bands (at least 1,200 m, then 900-1,200, 650-900 and 400-650 m, against the under-400 m
land, pooled at least 900 m against under 900 m); the two Tatras at least 900 m, the High
Tatras (Vysoke Tatry, cells centred 49.05-49.35 N, 19.75-20.45 E) and the Low Tatras
(Nizke Tatry, 48.85-49.0 N, 19.25-20.35 E), separately and pooled against the rest of the
country; the big reservoirs against the rest of the country, as the big lakes are tested in
North Macedonia, Albania, Armenia and Tanzania, their cells fixed in advance by rectangles
following each reservoir, shore and water cells together: Oravska priehrada (49.35-49.55 N,
19.35-19.75 E), Liptovska Mara (49.0-49.2 N, 19.3-19.7 E), Gabcikovo (47.85-48.05 N,
17.25-17.8 E), Zemplinska sirava (48.75-48.95 N, 21.8-22.15 E) and Domasa (49.0-49.2 N,
21.6-21.85 E), separately and pooled; two plains under 250 m, the Danube plain
(Podunajska nizina, 47.7-48.4 N, 16.9-18.4 E) and the East Slovak plain
(Vychodoslovenska nizina, 48.3-48.8 N, 21.5-22.65 E), separately and pooled against the
other under-400 m land; and the west of the country (centres west of 19.7 E) against the
east, all heights together and within the high and low land separately. Slovakia is
landlocked, so there is no coast or land-sea test here. The Liptovska Mara rectangle
touches the Low Tatras box on the map, but the reservoir cells are low and the range cells
at least 900 m, so no cell is in both groups; the Gabcikovo cells sit inside the Danube
plain box, which is a different grouping.
Method: the 0.1 degree cells of the grid are grouped by their mean elevation
(elevation.csv, from the Copernicus DEM, see test.md; sampled points above sea level count
as land, so the reservoir surfaces count too), each band shown separately. Each group is
compared pooled and as a mean of yearly ratios, because grouping can flip a result. The
ranges (95 %) come from resampling whole years, and separately whole months, 2,000 times:
strokes arrive in storms, so single strokes are not independent, and with monthly data the
year and the month are the clusters that can be resampled. That is the monthly-data
adaptation of resampling whole storm days.
Chance: the pooled-Tatras, Liptovska Mara, pooled-reservoir and pooled-plain outlines are
each moved to every other place they fit inside the country outline (range and maximum
reported separately); fake high grounds are same-size sets drawn from the cells under
900 m; fake pooled Tatras and fake pooled reservoirs are same-size sets matched band by
band on the real group's elevation bands (900 m and over, 650-900, 400-650, under 400 m),
the Tatras drawn from all the land (they hold most of the highest cells, so a matched set
cannot be drawn from outside them alone) and the reservoirs from the non-reservoir land;
fake plains are same-size sets drawn from the under-400 m land outside the pooled plains.
Each fake is compared in the same way as the real group.
Sensitivity: the main ratios are also shown for the two period halves 2010-2017 and
2018-2025, the high ratio west and east of 19.7 E and north and south of 48.7 N, the pooled
Tatras ratio west and east of 19.7 E, and the pooled reservoir ratio west and east of
19.7 E.
No two elevation bands overlap, the two Tatra boxes do not overlap and the five reservoir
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

high_tatras = box(49.05, 49.35, 19.75, 20.45) & (elev >= 900)
low_tatras = box(48.85, 49.0, 19.25, 20.35) & (elev >= 900)
ranges = high_tatras | low_tatras
orava = box(49.35, 49.55, 19.35, 19.75)
mara = box(49.0, 49.2, 19.3, 19.7)
gabcikovo = box(47.85, 48.05, 17.25, 17.8)
sirava = box(48.75, 48.95, 21.8, 22.15)
domasa = box(49.0, 49.2, 21.6, 21.85)
reservoirs = orava | mara | gabcikovo | sirava | domasa
low = land & (elev < 400)
danube_plain = box(47.7, 48.4, 16.9, 18.4) & (elev < 250)
east_plain = box(48.3, 48.8, 21.5, 22.65) & (elev < 250)
lowlands = danube_plain | east_plain
west = land & (X < 19.7)
high = land & (elev >= 900)
print('land cells', int(land.sum()), '| High Tatras cells', int(high_tatras.sum()),
      '| Low Tatras cells', int(low_tatras.sum()),
      '| pooled Tatras cells', int(ranges.sum()),
      '| Oravska priehrada cells', int(orava.sum()), '| Liptovska Mara cells', int(mara.sum()),
      '| Gabcikovo cells', int(gabcikovo.sum()), '| Zemplinska sirava cells', int(sirava.sum()),
      '| Domasa cells', int(domasa.sum()), '| pooled reservoir cells', int(reservoirs.sum()),
      '| Danube plain cells', int(danube_plain.sum()), '| East Slovak plain cells', int(east_plain.sum()),
      '| pooled plain cells', int(lowlands.sum()), '| west cells', int(west.sum()),
      '| high cells', int(high.sum()),
      '| mean elevation ranges/reservoirs/plains/west',
      [round(float(elev[m].mean())) for m in (ranges, reservoirs, lowlands, west)])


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

for nm, m in (('High Tatras', high_tatras), ('Low Tatras', low_tatras)):
    show(f'{nm} (at least 900 m in its box) against the under-400 m land', m, low)
show('**Tatras pooled, against under 900 m**', ranges, land & (elev < 900))
show('Tatras pooled, against the rest of the country', ranges, land & ~ranges)
for label, sel in SEASONS:
    show(f'Tatras pooled, {label}', ranges, land & ~ranges, sel)
show('Tatras pooled against the pooled plains', ranges, lowlands)

for nm, m in (('Oravska priehrada reservoir', orava), ('Liptovska Mara reservoir', mara),
              ('Gabcikovo reservoir', gabcikovo), ('Zemplinska sirava reservoir', sirava),
              ('Domasa reservoir', domasa)):
    show(f'{nm} cells against the rest of the country', m, land & ~m)
show('**Pooled big reservoirs against the rest of the country**', reservoirs, land & ~reservoirs)
for label, sel in SEASONS:
    show(f'Pooled big reservoirs against the rest, {label}', reservoirs, land & ~reservoirs, sel)

show('Danube plain against the other under-400 m land', danube_plain, low & ~danube_plain)
show('East Slovak plain against the other under-400 m land', east_plain, low & ~east_plain)
show('**Pooled plains against the other under-400 m land**', lowlands, low & ~lowlands)
show('Pooled plains against the rest of the country', lowlands, land & ~lowlands)
show('Danube plain against the East Slovak plain', danube_plain, east_plain)
for label, sel in SEASONS:
    show(f'Pooled plains against the other low land, {label}', lowlands, low & ~lowlands, sel)

show('**West of 19.7 E against the east**', west, land & ~west)
show('West against east, high land only (at least 900 m)', west & high, high & ~west)
show('West against east, low land only (under 400 m)', west & low, low & ~west)
for label, sel in SEASONS:
    show(f'West against east, {label}', west, land & ~west, sel)

MAIN = (('high', high, land & ~high), ('High Tatras', high_tatras, low),
        ('Low Tatras', low_tatras, low),
        ('pooled Tatras', ranges, land & ~ranges), ('Oravska priehrada', orava, land & ~orava),
        ('Liptovska Mara', mara, land & ~mara), ('Gabcikovo', gabcikovo, land & ~gabcikovo),
        ('Zemplinska sirava', sirava, land & ~sirava), ('Domasa', domasa, land & ~domasa),
        ('pooled reservoirs', reservoirs, land & ~reservoirs),
        ('Danube plain', danube_plain, low & ~danube_plain), ('East Slovak plain', east_plain, low & ~east_plain),
        ('pooled plains', lowlands, low & ~lowlands), ('west against east', west, land & ~west))
# Sensitivity splits: period halves and geography, pooled ratios only.
for nm, a, b in MAIN:
    for lab, ys in (('2010-2017', range(0, 8)), ('2018-2025', range(8, 16))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b, regs in (('high', high, land & ~high, (('west of 19.7 E', X < 19.7), ('east of 19.7 E', X >= 19.7),
                                                     ('south of 48.7 N', Y < 48.7), ('north of 48.7 N', Y >= 48.7))),
                       ('pooled Tatras', ranges, land & ~ranges, (('west of 19.7 E', X < 19.7), ('east of 19.7 E', X >= 19.7))),
                       ('pooled reservoirs', reservoirs, land & ~reservoirs, (('west of 19.7 E', X < 19.7), ('east of 19.7 E', X >= 19.7))),
                       ('pooled plains', lowlands, low & ~lowlands, (('west of 19.7 E', X < 19.7), ('east of 19.7 E', X >= 19.7)))):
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Slovakia'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')


chance('pooled Tatras cells', ranges)
chance('Liptovska Mara cells', mara)
chance('pooled reservoir cells', reservoirs)
chance('pooled plain cells', lowlands)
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
# Fake pooled Tatras and fake pooled reservoirs: same size, matched band by band on the
# real group's elevation bands, compared with the rest. Fake ranges are drawn from all the
# land, because the pooled cells hold most of Slovakia's highest cells and a matched set
# cannot be drawn from outside them alone; fake reservoirs from the non-reservoir land.
band_edges = [(900, 1e9), (650, 900), (400, 650), (0, 400)]
for nm, feat, outside in (('fake pooled Tatras', ranges, False), ('fake pooled reservoirs', reservoirs, True)):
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
# pooled lowlands, compared with the remaining under-400 m land.
pool_f = np.argwhere(low & ~lowlands)
real_l = dens(lowlands) / dens(low & ~lowlands)
if len(pool_f) >= int(lowlands.sum()):
    F = []
    for _ in range(2000):
        sel = pool_f[RNG.choice(len(pool_f), int(lowlands.sum()), replace=False)]
        m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
        F.append(dens(m) / dens(low & ~m))
    F = np.array(F)
    print(f'fake plains: real {real_l:.2f} | 2000 same-size sets from the under-400 m land outside the pooled plains: '
          f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
          f'maximum {F.max():.2f} | as high as the real one: {(F >= real_l).sum()}')
else:
    print(f'fake plains: real {real_l:.2f} | the pooled plains are most of the low land, so no same-size fake '
          f'plain fits in the low land outside them ({len(pool_f)} cells outside, {int(lowlands.sum())} in the pooled plains)')
t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('at least 900 m', high), ('Tatras pooled', ranges),
              ('pooled reservoirs', reservoirs), ('pooled plains', lowlands),
              ('west of 19.7 E', west), ('west of 15.0 E (inside the DWD grid)', land & (X < 15.0)),
              ('east of 15.0 E (outside the DWD grid)', land & (X >= 15.0))):
    print(f'{nm}: counted strokes {round(float(total[m].sum()))} | stroke share {float(total[m].sum() / total[land].sum()):.3f} '
          f'| area share {float(KM2[m].sum() / KM2[land].sum()):.3f} | cells {int(m.sum())} '
          f'| density {dens(m) / len(years):.2f} per km2 a year')
print('grid cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years))
print('strokes by calendar month %', [round(100 * float(G[[k for k, (y, m) in enumerate(months) if m == mm]][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(G[[k for k, (yy, m) in enumerate(months) if yy == y]][:, land].sum()))) for y in years])
# Power framing, recomputed from the counted strokes above: what the high ground would
# hold at parity and at Hungary's, Austria's and Czechia's high-ground ratios, what the
# pooled reservoir cells would hold at parity and at North Macedonia's pooled-lakes and
# Hungary's Balaton ratios, and what the pooled plains would hold at parity.
print(f'power high ground: counted {round(float(total[high].sum()))} | at parity with the lower land '
      f'{round(float(total[high].sum()) / real_h)} | at 1.25 times the lower land (Hungary high ground) '
      f'{round(float(total[high].sum()) * 1.25 / real_h)} | at 1.42 times the lower land (Austria high ground, hours) '
      f'{round(float(total[high].sum()) * 1.42 / real_h)} | at 1.16 times the lower land (Czechia high ground) '
      f'{round(float(total[high].sum()) * 1.16 / real_h)}')
real_r = dens(reservoirs) / dens(land & ~reservoirs)
print(f'power pooled reservoirs: counted {round(float(total[reservoirs].sum()))} | at parity with the rest '
      f'{round(float(total[reservoirs].sum()) / real_r)} | at 0.59 times the rest (North Macedonia pooled lakes) '
      f'{round(float(total[reservoirs].sum()) * 0.59 / real_r)} | at 0.93 times the rest (Hungary Lake Balaton) '
      f'{round(float(total[reservoirs].sum()) * 0.93 / real_r)}')
print(f'power pooled plains: counted {round(float(total[lowlands].sum()))} | at parity with the other low land '
      f'{round(float(total[lowlands].sum()) / real_l)}')
# Quality forensics: source cell-months in the box, months present, grid cell extremes.
print(f'forensics: months {len(months)} from {months[0]} to {months[-1]} | largest source cell-month in box '
      f'{round(float(n.max()))} counted strokes | centre-inside cells {int(land.sum())} | '
      f'grid cell strokes min {round(float(total[land].min()))} max {round(float(total[land].max()))} | '
      f'empty centre-inside cells {int((land & (total <= 0)).sum())}')
