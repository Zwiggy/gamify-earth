"""North Macedonia: does lightning prefer the high ground, or the big lakes Ohrid and Prespa? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that fetch.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested; the minimum
feature these cells can show is a mountain range or a large lake. North Macedonia is landlocked,
so there is no coast or land-sea test here. Two questions, both picked before any figures were
looked at: the high ground against the low land, as in Albania, Serbia, Bosnia and Herzegovina
and Greece; and Lakes Ohrid and Prespa against the rest of the country, as the big African lakes
are tested in countries/TZ, Lake Sevan in countries/AM and Lake Ohrid's Albanian shore cells in
countries/AL. Lake cells are fixed in advance by rectangles, cell centres 40.85-41.15 N and
20.65-20.85 E for Ohrid and 40.85-41.05 N and 20.95-21.15 E for Prespa, inside the country
outline: the North Macedonian shore and water cells, the only ones the outline holds.
Method: the 0.1 degree cells of the grid are grouped by their mean elevation
(elevation.csv, from the Copernicus DEM, see test.md; sampled points above sea level
count as land, so the lake surfaces, at about 695 m and 853 m, count too), each band shown
separately. Each group is compared pooled and as a mean of yearly ratios, because grouping
can flip a result. The ranges (95 %) come from resampling whole years, and separately whole
months, 2,000 times: strokes arrive in storms, so single strokes are not independent, and with
monthly data the year and the month are the clusters that can be resampled. That is the
monthly-data adaptation of resampling whole storm days.
Chance: each lake outline, and the two pooled, is moved to every other place it fits inside
the country outline (range and maximum reported separately); fake lakes are same-size sets
drawn from the non-lake land matched band by band on the lake cells' elevation bands; fake
high grounds are same-size sets drawn from the cells under 1000 m. Each fake is compared
with the rest of the country in the same way as the real group.
Sensitivity: the pooled high and lake ratios are also shown for the two period halves
2010-2017 and 2018-2025, the high ratio west and east of 21.7 E separately, and a pooled
at-least-700 m ratio for comparison with Serbia.
No two bands overlap, so no stroke is counted twice."""
import csv, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from fetch import read
from grid import keep, regrid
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

ohrid = land & (Y >= 40.85) & (Y <= 41.15) & (X >= 20.65) & (X <= 20.85)
prespa = land & (Y >= 40.85) & (Y <= 41.05) & (X >= 20.95) & (X <= 21.15)
lakes = ohrid | prespa
print('land cells', int(land.sum()), '| Ohrid cells', int(ohrid.sum()), '| Prespa cells', int(prespa.sum()),
      '| Ohrid mean elevation', round(float(elev[ohrid].mean())), '| Prespa mean elevation', round(float(elev[prespa].mean())))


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
         ('Under 500 m', land & (elev < 500))]
low = bands[-1][1]
print('| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|')
for name, m in bands[:-1]:
    show(name, m, low)
high = land & (elev >= 1000)
show('**At least 1000 m, pooled, against under 1000 m**', high, land & ~high)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'At least 1000 m, {label}', high, land & ~high, sel)

show('Lake Ohrid cells against the rest of the country', ohrid, land & ~ohrid)
show('Lake Prespa cells against the rest of the country', prespa, land & ~prespa)
show('Both lakes pooled against the rest of the country', lakes, land & ~lakes)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'Both lakes against the rest, {label}', lakes, land & ~lakes, sel)

# Sensitivity splits: period halves, geography, and the Serbian 700 m line, pooled ratios only.
for nm, a, b in (('high', high, land & ~high), ('lakes', lakes, land & ~lakes)):
    for lab, ys in (('2010-2017', range(0, 8)), ('2018-2025', range(8, 16))):
        A = GY[list(ys)][..., a].sum() / KM2[a].sum(); B = GY[list(ys)][..., b].sum() / KM2[b].sum()
        print(f'sensitivity {nm} {lab}: pooled {A / B:.2f}')
for lab, reg in (('west of 21.7 E', X < 21.7), ('east of 21.7 E', X >= 21.7)):
    aa, bb = high & reg, (land & ~high) & reg
    if aa.sum() and bb.sum():
        A = GY[..., aa].sum() / KM2[aa].sum(); B = GY[..., bb].sum() / KM2[bb].sum()
        print(f'sensitivity high {lab}: pooled {A / B:.2f} | cells {int(aa.sum())} against {int(bb.sum())}')
h700 = land & (elev >= 700)
A = GY[..., h700].sum() / KM2[h700].sum(); B = GY[..., land & ~h700].sum() / KM2[land & ~h700].sum()
print(f'sensitivity at least 700 m pooled against under 700 m: {A / B:.2f} | cells {int(h700.sum())} against {int((land & ~h700).sum())}')
# Pooled against mean of yearly ratios, and years above 1.
for nm, a, b in (('high', high, land & ~high), ('ohrid', ohrid, land & ~ohrid),
                 ('prespa', prespa, land & ~prespa), ('lakes', lakes, land & ~lakes)):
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside North Macedonia'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')


chance('Lake Ohrid cells', ohrid)
chance('Lake Prespa cells', prespa)
chance('both lakes pooled', lakes)
# Fake lakes: same size, drawn from the non-lake land, matched band by band on the lake
# cells' elevation bands, compared with the rest of the country.
band_edges = [(1500, 1e9), (1000, 1500), (700, 1000), (500, 700), (0, 500)]
real_l = dens(lakes) / dens(land & ~lakes)
F = []
for _ in range(2000):
    m = np.zeros(land.shape, bool)
    for lo_e, hi_e in band_edges:
        want = int((lakes & (elev >= lo_e) & (elev < hi_e)).sum())
        pool = np.argwhere(land & ~lakes & (elev >= lo_e) & (elev < hi_e))
        if want:
            sel = pool[RNG.choice(len(pool), want, replace=False)]
            m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(land & ~m))
F = np.array(F)
print(f'fake lakes: real {real_l:.2f} | 2000 elevation-band-matched sets from the non-lake land: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_l).sum()}')
# Fake high grounds: same number of cells, drawn from the cells under 1000 m,
# compared with the rest of the country.
pool = np.argwhere(land & (elev < 1000))
real_h = dens(high) / dens(land & ~high)
F = []
for _ in range(2000):
    sel = pool[RNG.choice(len(pool), int(high.sum()), replace=False)]
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(land & ~m))
F = np.array(F)
print(f'fake high grounds: real {real_h:.2f} | 2000 same-size sets from cells under 1000 m: '
      f'middle {np.median(F):.2f}, 95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, '
      f'maximum {F.max():.2f} | as high as the real one: {(F >= real_h).sum()}')
t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
print('share of grid strokes on cells of at least 1000 m:', round(float(total[high].sum() / total[land].sum()), 3),
      '| their share of the area:', round(float(KM2[high].sum() / KM2[land].sum()), 3),
      '| counted strokes there', round(float(total[high].sum())))
for nm, m in (('ohrid', ohrid), ('prespa', prespa), ('lakes', lakes)):
    print(nm, 'cells', int(m.sum()), 'counted strokes', round(float(total[m].sum())),
          'area share', round(float(KM2[m].sum() / KM2[land].sum()), 3),
          'mean elevation', round(float(elev[m].mean())))
print('grid cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years))
print('strokes by calendar month %', [round(100 * float(G[[k for k, (y, m) in enumerate(months) if m == mm]][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(G[[k for k, (yy, m) in enumerate(months) if yy == y]][:, land].sum()))) for y in years])
