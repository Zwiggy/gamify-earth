"""Armenia: does lightning prefer the high ground, or Lake Sevan? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that fetch.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested; the minimum
feature these cells can see is a mountain massif or a large lake. Lake Sevan was picked as the
place test before any figures were looked at, because it is the country's largest water body.
Method: the 0.1 degree cells of the grid are grouped by their mean elevation (elevation.csv,
from the Copernicus DEM, see test.md), each band shown separately. Lake Sevan cells (centre
inside the lake outline below, fixed in advance) are compared with the rest of the country,
pooled and as a mean of yearly ratios, because grouping can flip a result. The ranges (95 %)
come from resampling whole years, and separately whole months, 2,000 times: strokes arrive in
storms, so single strokes are not independent, and with monthly data the year and the month are
the clusters that can be resampled. That is the monthly-data adaptation of resampling whole
storm days. Chance: the Sevan outline is moved to every other place it fits inside the country
outline (range and maximum reported separately), and same-size random sets of cells matched to
the Sevan cells' elevation band are drawn as fake lakes. No two bands overlap, so no stroke
is counted twice."""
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

# Lake Sevan outline (lon, lat), fixed before looking at any figures.
SEVAN = [(44.95, 40.62), (45.05, 40.72), (45.35, 40.68), (45.75, 40.55), (45.95, 40.35),
         (45.85, 40.18), (45.45, 40.15), (45.05, 40.28), (44.90, 40.45)]
sevan = land & Path(SEVAN).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)


def ratio_range(a, b, sel=slice(None)):
    """Strokes per km2 in cells a against cells b, with year- and month-resampled ranges."""
    A = GY[:, sel][..., a].sum(axis=(1, 2)); B = GY[:, sel][..., b].sum(axis=(1, 2))
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(len(years), np.full(len(years), 1 / len(years)), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    ks = [k for k, (y, m) in enumerate(months) if isinstance(sel, slice) or (m - 1) in sel]
    Am = G[ks][:, a].sum(1); Bm = G[ks][:, b].sum(1)
    pick = RNG.multinomial(len(ks), np.full(len(ks), 1 / len(ks)), 2000)
    mlo, mhi = np.percentile((pick @ Am / ka) / (pick @ Bm / kb), [2.5, 97.5])
    return (A.sum() / ka / len(years), B.sum() / kb / len(years),
            (A.sum() / ka) / (B.sum() / kb), lo, hi, mlo, mhi)


def show(name, a, b, sel=slice(None)):
    da, db, r, lo, hi, mlo, mhi = ratio_range(a, b, sel)
    print(f'| {name} | {a.sum()} | {da:.2f} | {b.sum()} | {db:.2f} | {r:.2f} | {lo:.2f}-{hi:.2f} | {mlo:.2f}-{mhi:.2f} |')
    return r


bands = [('At least 2500 m', land & (elev >= 2500)),
         ('2000 to 2500 m', land & (elev >= 2000) & (elev < 2500)),
         ('1500 to 2000 m', land & (elev >= 1500) & (elev < 2000)),
         ('Under 1500 m', land & (elev < 1500))]
low = bands[-1][1]
print('| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|')
for name, m in bands[:-1]:
    show(name, m, low)
high = land & (elev >= 2000)
show('**At least 2000 m, pooled, against under 2000 m**', high, land & ~high)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'At least 2000 m, {label}', high, land & ~high, sel)

show('Lake Sevan cells against the rest of the country', sevan, land & ~sevan)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'Lake Sevan against the rest, {label}', sevan, land & ~sevan, sel)
# Pooled against mean of yearly ratios, and years above 1.
A = GY[..., sevan].sum(axis=(1, 2)) / KM2[sevan].sum()
B = GY[..., land & ~sevan].sum(axis=(1, 2)) / KM2[land & ~sevan].sum()
yr = A / B
print(f'Sevan cells {int(sevan.sum())} | pooled {A.sum() / B.sum():.2f} | mean of yearly ratios {yr.mean():.2f} '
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Armenia'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % range {np.percentile(R, 2.5):.2f} to {np.percentile(R, 97.5):.2f}, maximum {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')
chance('Lake Sevan cells', sevan)
# Fake lakes: same number of cells, drawn from the Sevan cells' elevation band (1500-2500 m).
pool = np.argwhere(land & (elev >= 1500) & (elev < 2500) & ~sevan)
real = dens(sevan) / dens(land & ~sevan)
F = []
for _ in range(2000):
    sel = pool[RNG.choice(len(pool), int(sevan.sum()), replace=False)]
    m = np.zeros(land.shape, bool); m[sel[:, 0], sel[:, 1]] = True
    F.append(dens(m) / dens(land & ~m))
F = np.array(F)
print(f'fake lakes: real {real:.2f} | 2000 same-size sets from 1500-2500 m cells: middle {np.median(F):.2f}, '
      f'95 % range {np.percentile(F, 2.5):.2f} to {np.percentile(F, 97.5):.2f}, maximum {F.max():.2f} | '
      f'as high as the real one: {(F >= real).sum()}')
t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
print('share of grid strokes on cells of at least 2000 m:', round(float(total[high].sum() / total[land].sum()), 3),
      '| their share of the area:', round(float(KM2[high].sum() / KM2[land].sum()), 3),
      '| counted strokes there', round(float(total[high].sum())))
print('Sevan counted strokes', round(float(total[sevan].sum())), 'area share', round(float(KM2[sevan].sum()/KM2[land].sum()),3))
print('grid cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years))
print('strokes by calendar month %', [round(100 * float(G[[k for k, (y, m) in enumerate(months) if m == mm]][:, land].sum() / total[land].sum()), 1) for mm in range(1, 13)])
print('strokes by year', [(y, round(float(G[[k for k, (yy, m) in enumerate(months) if yy == y]][:, land].sum()))) for y in years])
