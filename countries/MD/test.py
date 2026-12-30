"""Moldova: does lightning prefer the Codri hills, the Prut and Dniester river corridors, the big reservoirs, or the north over the Bugeac steppe south? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that fetch.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested; the minimum
feature these cells can show is a hill range, a river corridor, a large reservoir or a steppe.
Questions, all picked before any figures were looked at, boxes, thresholds and river lines
fixed in advance from the map of the hills, rivers, reservoirs and steppe: the high ground
against the low land, with Moldova's own bands (at least 250 m, then 200-250, 150-200 and
100-150 m, against the under-100 m land, pooled at least 200 m against under 200 m, and at
least 250 m against under 250 m); the Codri hills (Codrii, cells centred 46.9-47.6 N,
27.9-28.9 E, mean elevation at least 200 m) and the northern plateau hills (48.0-48.55 N,
26.9-28.3 E, at least 200 m), separately and pooled against the rest of the country; the
Prut and Dniester (Nistru) river corridors, cells whose centre lies within 0.12 degrees of
a fixed line down each river (the points are in the code), separately and pooled against
the rest; the two big reservoirs, Costesti-Stanca on the Prut (47.75-47.95 N, 27.1-27.4 E)
and Dubasari on the Dniester (47.2-47.5 N, 29.1-29.4 E), shore and water cells together,
separately and pooled against the rest; the north (centres at or north of 47.8 N) against
the south (at or south of 46.3 N) and against the centre between them; and the Bugeac
steppe in the south (45.4-46.3 N, 28.0-30.0 E, under 150 m) against the other under-150 m
land. The border outline is taken as drawn in the repo border file, the whole of it,
including the land east of the Dniester that the outline includes; no cell is added or
removed by hand. The two hill boxes do not overlap; the reservoir rectangles lie on the
rivers, so reservoir and river cells can overlap and are never added together.
Method: the 0.1 degree cells of the grid are grouped by their mean elevation
(elevation.csv, from the Copernicus DEM, see test.md; sampled points above sea level count
as land, so reservoir surfaces count too), each band shown separately. Each group is
compared pooled and as a mean of yearly ratios, because grouping can flip a result. The
ranges (95 %) come from resampling whole years, and separately whole months, 2,000 times:
strokes arrive in storms, so single strokes are not independent, and with monthly data the
year and the month are the clusters that can be resampled. That is the monthly-data
adaptation of resampling whole storm days.
Chance: the pooled-hill, Codri, reservoir, Bugeac and river outlines are each moved to
every other place they fit inside the country outline (range and maximum reported
separately); fake high grounds are same-size sets drawn from the cells under 200 m; fake
Codri hills, fake pooled hills, fake reservoirs and fake river corridors are same-size
sets matched band by band on the real group's elevation bands (200 m and over, 150-200,
100-150, under 100 m), drawn from the land outside the group where a matched set fits
there and from all the land where it does not (the script says which); fake Bugeacs are
same-size sets drawn from the under-150 m land outside the Bugeac; fake norths are
same-size sets drawn from the rest of the country. Each fake is compared in the same way
as the real group.
Sensitivity: the main ratios are also shown for the two period halves 2010-2017 and
2018-2025, the high ratio in the north, centre and south, the river ratio north and south
of 47 N, and the Bugeac ratio west and east of 29 E.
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


def box(la0, la1, lo0, lo1):
    return land & (Y >= la0 - E) & (Y <= la1 + E) & (X >= lo0 - E) & (X <= lo1 + E)


def corridor(points):
    """Land cells whose centre is within 0.12 degrees of the line through the points (lat, lon)."""
    d = np.full(land.shape, 1e9)
    px, py = X * np.cos(np.radians(47.0)), Y
    for (a0, o0), (a1, o1) in zip(points, points[1:]):
        x0, y0 = o0 * np.cos(np.radians(47.0)), a0
        x1, y1 = o1 * np.cos(np.radians(47.0)), a1
        t = np.clip(((px - x0) * (x1 - x0) + (py - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        d = np.minimum(d, np.hypot(px - (x0 + t * (x1 - x0)), py - (y0 + t * (y1 - y0))))
    return land & (d <= 0.12)


PRUT = [(48.25, 26.65), (47.85, 27.25), (47.45, 27.45), (47.05, 27.75),
        (46.65, 28.05), (46.2, 28.15), (45.75, 28.25), (45.5, 28.2)]
DNIESTER = [(48.45, 27.75), (48.1, 28.35), (47.75, 28.8), (47.35, 29.25),
            (46.95, 29.45), (46.55, 29.8), (46.2, 29.95), (45.85, 30.05)]
codri = box(46.9, 47.6, 27.9, 28.9) & (elev >= 200)
north_hills = box(48.0, 48.55, 26.9, 28.3) & (elev >= 200)
hills = codri | north_hills
prut = corridor(PRUT); dniester = corridor(DNIESTER); rivers = prut | dniester
costesti = box(47.75, 47.95, 27.1, 27.4)
dubasari = box(47.2, 47.5, 29.1, 29.4)
reservoirs = costesti | dubasari
low = land & (elev < 100)
high = land & (elev >= 200)
north = land & (Y >= 47.8 - E); south = land & (Y <= 46.3 + E)
centre = land & ~north & ~south
bugeac = box(45.4, 46.3, 28.0, 30.0) & (elev < 150)
print('land cells', int(land.sum()), '| Codri cells', int(codri.sum()),
      '| northern plateau hill cells', int(north_hills.sum()), '| pooled hill cells', int(hills.sum()),
      '| Prut corridor cells', int(prut.sum()), '| Dniester corridor cells', int(dniester.sum()),
      '| pooled river cells', int(rivers.sum()), '| Costesti-Stanca cells', int(costesti.sum()),
      '| Dubasari cells', int(dubasari.sum()), '| pooled reservoir cells', int(reservoirs.sum()),
      '| north cells', int(north.sum()), '| south cells', int(south.sum()),
      '| centre cells', int(centre.sum()), '| Bugeac cells', int(bugeac.sum()),
      '| high cells', int(high.sum()),
      '| mean elevation codri/north-hills/prut/dniester/reservoirs/north/south/bugeac',
      [round(float(elev[m].mean())) for m in (codri, north_hills, prut, dniester, reservoirs, north, south, bugeac)])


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
bands = [('At least 250 m', land & (elev >= 250)),
         ('200 to 250 m', land & (elev >= 200) & (elev < 250)),
         ('150 to 200 m', land & (elev >= 150) & (elev < 200)),
         ('100 to 150 m', land & (elev >= 100) & (elev < 150)),
         ('Under 100 m', low)]
print('| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|')
for name, m in bands[:-1]:
    show(name, m, low)
show('**At least 200 m, pooled, against under 200 m**', high, land & ~high)
show('At least 250 m, pooled, against under 250 m', land & (elev >= 250), land & (elev < 250))
for label, sel in SEASONS:
    show(f'At least 200 m, {label}', high, land & ~high, sel)

for nm, m in (('Codri hills', codri), ('Northern plateau hills', north_hills)):
    show(f'{nm} (at least 200 m in its box) against the under-100 m land', m, low)
show('**Named hills pooled, against under 200 m**', hills, land & (elev < 200))
show('Named hills pooled, against the rest of the country', hills, land & ~hills)
for label, sel in SEASONS:
    show(f'Named hills pooled, {label}', hills, land & ~hills, sel)
show('Named hills pooled against the Bugeac steppe', hills, bugeac)

for nm, m in (('Prut corridor', prut), ('Dniester corridor', dniester)):
    show(f'{nm} against the rest of the country', m, land & ~m)
show('**Pooled river corridors against the rest of the country**', rivers, land & ~rivers)
for label, sel in SEASONS:
    show(f'Pooled river corridors, {label}', rivers, land & ~rivers, sel)

for nm, m in (('Costesti-Stanca reservoir', costesti), ('Dubasari reservoir', dubasari)):
    show(f'{nm} cells against the rest of the country', m, land & ~m)
show('**Pooled big reservoirs against the rest of the country**', reservoirs, land & ~reservoirs)
for label, sel in SEASONS:
    show(f'Pooled big reservoirs, {label}', reservoirs, land & ~reservoirs, sel)

show('**North (at or north of 47.8 N) against the south (at or south of 46.3 N)**', north, south)
show('North against the centre', north, centre)
show('South against the centre', south, centre)
for label, sel in SEASONS:
    show(f'North against south, {label}', north, south, sel)
show('**Bugeac steppe against the other under-150 m land**', bugeac, land & (elev < 150) & ~bugeac)
show('Bugeac steppe against the rest of the country', bugeac, land & ~bugeac)
for label, sel in SEASONS:
    show(f'Bugeac steppe against the other low land, {label}', bugeac, land & (elev < 150) & ~bugeac, sel)

MAIN = (('high', high, land & ~high), ('Codri hills', codri, low),
        ('northern plateau hills', north_hills, low), ('pooled hills', hills, land & ~hills),
        ('Prut corridor', prut, land & ~prut), ('Dniester corridor', dniester, land & ~dniester),
        ('pooled rivers', rivers, land & ~rivers),
        ('Costesti-Stanca reservoir', costesti, land & ~costesti),
        ('Dubasari reservoir', dubasari, land & ~dubasari),
        ('pooled reservoirs', reservoirs, land & ~reservoirs),
        ('north against south', north, south),
        ('Bugeac steppe', bugeac, land & (elev < 150) & ~bugeac))
for nm, a, b in MAIN:
    for lab, ys in (('2010-2017', range(0, 8)), ('2018-2025', range(8, 16))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for nm, a, b, regs in (('high', high, land & ~high, (('north of 47.8 N', Y >= 47.8),
                                                     ('centre 46.3-47.8 N', (Y > 46.3) & (Y < 47.8)),
                                                     ('south of 46.3 N', Y <= 46.3))),
                       ('pooled rivers', rivers, land & ~rivers, (('north of 47 N', Y >= 47.0), ('south of 47 N', Y < 47.0))),
                       ('Bugeac steppe', bugeac, land & (elev < 150) & ~bugeac,
                        (('west of 29 E', X < 29.0), ('east of 29 E', X >= 29.0)))):
    for lab, reg in regs:
        aa, bb = a & reg, b & reg
        if aa.sum() and bb.sum():
            A = GY[..., aa].sum() / KM2[aa].sum(); B = GY[..., bb].sum() / KM2[bb].sum()
            print(f'sensitivity {nm} {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Moldova'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')


chance('pooled hill cells', hills)
chance('Codri hill cells', codri)
chance('pooled reservoir cells', reservoirs)
chance('Bugeac steppe cells', bugeac)
chance('pooled river corridor cells', rivers)
chance('Prut corridor cells', prut)
chance('Dniester corridor cells', dniester)

pool = np.argwhere(land & (elev < 200))
real_h = dens(high) / dens(land & ~high)
F = []
for _ in range(2000):
    sel = pool[RNG.choice(len(pool), int(high.sum()), replace=False)]
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(land & ~m))
F = np.array(F)
print(f'fake high grounds: real {real_h:.2f} | 2000 same-size sets from cells under 200 m: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_h).sum()}')
band_edges = [(200, 1e9), (150, 200), (100, 150), (0, 100)]
for nm, feat in (('fake Codri hills', codri), ('fake pooled hills', hills),
                 ('fake pooled reservoirs', reservoirs), ('fake pooled river corridors', rivers)):
    real_f = dens(feat) / dens(land & ~feat)
    outside = all(int((land & ~feat & (elev >= lo_e) & (elev < hi_e)).sum()) >=
                  int((feat & (elev >= lo_e) & (elev < hi_e)).sum()) for lo_e, hi_e in band_edges)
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
pool_f = np.argwhere(land & (elev < 150) & ~bugeac)
real_l = dens(bugeac) / dens(land & (elev < 150) & ~bugeac)
F = []
for _ in range(2000):
    sel = pool_f[RNG.choice(len(pool_f), int(bugeac.sum()), replace=False)]
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(land & (elev < 150) & ~m))
F = np.array(F)
print(f'fake Bugeacs: real {real_l:.2f} | 2000 same-size sets from the under-150 m land outside the Bugeac: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_l).sum()}')
pool_n = np.argwhere(land & ~north)
real_n = dens(north) / dens(south)
F = []
for _ in range(2000):
    sel = pool_n[RNG.choice(len(pool_n), int(north.sum()), replace=False)]
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(south))
F = np.array(F)
print(f'fake norths: real {real_n:.2f} | 2000 same-size sets from the land outside the north, against the south: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_n).sum()}')

t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
k = np.unravel_index(np.where(land, t, 1e9).argmin(), t.shape)
print(f'quietest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
for nm, m in (('at least 200 m', high), ('named hills pooled', hills), ('Codri hills', codri),
              ('pooled river corridors', rivers), ('Prut corridor', prut), ('Dniester corridor', dniester),
              ('pooled reservoirs', reservoirs), ('north', north), ('south', south),
              ('Bugeac steppe', bugeac)):
    print(f'{nm}: counted strokes {round(float(total[m].sum()))} | stroke share {float(total[m].sum() / total[land].sum()):.3f} '
          f'| area share {float(KM2[m].sum() / KM2[land].sum()):.3f} | cells {int(m.sum())} '
          f'| density {dens(m) / len(years):.2f} per km2 a year')
print('grid cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years))
print('strokes by calendar month %', [round(100 * float(G[[k for k, (y, m) in enumerate(months) if m == mm]][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(G[[k for k, (yy, m) in enumerate(months) if yy == y]][:, land].sum()))) for y in years])
# Power framing, recomputed from the counted strokes above.
print(f'power high ground: counted {round(float(total[high].sum()))} | at parity with the lower land '
      f'{round(float(total[high].sum()) / real_h)} | at 1.25 times the lower land (Hungary high ground) '
      f'{round(float(total[high].sum()) * 1.25 / real_h)} | at 1.45 times the lower land (Romania at least 700 m) '
      f'{round(float(total[high].sum()) * 1.45 / real_h)}')
real_r = dens(reservoirs) / dens(land & ~reservoirs)
print(f'power pooled reservoirs: counted {round(float(total[reservoirs].sum()))} | at parity with the rest '
      f'{round(float(total[reservoirs].sum()) / real_r)} | at 0.59 times the rest (North Macedonia pooled lakes) '
      f'{round(float(total[reservoirs].sum()) * 0.59 / real_r)} | at 0.93 times the rest (Hungary Lake Balaton) '
      f'{round(float(total[reservoirs].sum()) * 0.93 / real_r)}')
real_v = dens(rivers) / dens(land & ~rivers)
print(f'power pooled river corridors: counted {round(float(total[rivers].sum()))} | at parity with the rest '
      f'{round(float(total[rivers].sum()) / real_v)}')
print(f'power Bugeac steppe: counted {round(float(total[bugeac].sum()))} | at parity with the other low land '
      f'{round(float(total[bugeac].sum()) / real_l)} | at 0.51 times the other low land (Romania Danube delta against the rest) '
      f'{round(float(total[bugeac].sum()) * 0.51 / real_l)} | at 0.57 times the other low land (Slovenia Pannonian plain) '
      f'{round(float(total[bugeac].sum()) * 0.57 / real_l)}')
rings = BORDERS['MD']['rings']
allpts = np.concatenate([np.array(r) for r in rings])
print(f'forensics: months {len(months)} from {months[0]} to {months[-1]} | largest source cell-month in box '
      f'{round(float(n.max()))} counted strokes | centre-inside cells {int(land.sum())} | '
      f'grid cell strokes min {round(float(total[land].min()))} max {round(float(total[land].max()))} | '
      f'empty centre-inside cells {int((land & (total <= 0)).sum())} | '
      f'border rings {len(rings)} points {[len(r) for r in rings]} | '
      f'outline span {allpts[:, 0].min():.2f}-{allpts[:, 0].max():.2f} E, {allpts[:, 1].min():.2f}-{allpts[:, 1].max():.2f} N | '
      f'land-share under 0.99 cells {int((land & (share < 0.99)).sum())} | '
      f'highest cell mean {float(elev[land].max()):.0f} m')
