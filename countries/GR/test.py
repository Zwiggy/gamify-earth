"""Greece: does lightning prefer the mountains? Needs netCDF4, numpy and matplotlib.
usage: python3 test.py FILE        (the WGLC file that fetch.py keeps)
The data is a count per month and cell of about 9 km, so masts cannot be tested. Mountains can.
Method: the 0.1 degree cells of the grid are grouped by their mean land elevation (elevation.csv,
from the Copernicus DEM, see test.md), and coastal cells (part sea) are compared with inland cells.
Strokes per km2 in each elevation band are compared with the lowest band. The ranges (95 %) come from resampling whole years, and separately whole months,
2,000 times: strokes arrive in storms, so single strokes are not independent, and with monthly
data the year and the month are the clusters that can be resampled. That is the monthly-data
adaptation of resampling whole storm days. Each band is shown separately, so a pooled
"mountains" figure cannot hide where an effect lives.
Chance: the outline of the coastal cells, and separately of the 200 to 500 m cells, is moved to
every other place it fits inside the country outline, and each place is compared with the rest of
the country in the same way. The high cells are most of Greece, so their outline fits nowhere
else. No two test features overlap, so no stroke is counted twice."""
import csv, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from fetch import read
from grid import keep, regrid
from common import BORDERS
from matplotlib.path import Path
RNG = np.random.default_rng(1)

lat, lon, months, n, _ = read(sys.argv[1])
years = sorted({y for y, m in months})
G = np.array([regrid(lat, lon, n[k])[0] for k in range(len(months))])   # month, lat, lon on the 0.1 degree grid
_, S, W = regrid(lat, lon, n[0])
land = keep(S, W)
X, Y = np.meshgrid(W + .05, S + .05)
KM2 = 111.19 ** 2 * .01 * np.cos(np.radians(Y))                          # area of each cell

elev = np.full(land.shape, np.nan); share = np.zeros(land.shape)
for r in csv.DictReader(open(HERE + '/elevation.csv')):
    i = int(round((float(r['lat_south']) - S[0]) * 10)); j = int(round((float(r['lon_west']) - W[0]) * 10))
    elev[i, j] = float(r['mean_elev_m']); share[i, j] = float(r['land_share'])
assert np.isfinite(elev[land]).all(), 'elevation.csv must cover every centre-inside cell'

# Island cells: centre inside any border ring except the largest (mainland) ring.
rings = BORDERS['GR']['rings']
mainland_ring = max(rings, key=lambda r: (max(p[0] for p in r)-min(p[0] for p in r))*(max(p[1] for p in r)-min(p[1] for p in r)))
in_main = Path(mainland_ring).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
island = land & ~in_main
mainland = land & in_main
GY = G.reshape(len(years), 12, *land.shape)                              # year, month, lat, lon


def ratio_range(a, b, sel=slice(None)):
    """Strokes per km2 in cells a against cells b, with year- and month-resampled ranges."""
    A = GY[:, sel][..., a].sum(axis=(1, 2)); B = GY[:, sel][..., b].sum(axis=(1, 2))   # per year
    ka, kb = KM2[a].sum(), KM2[b].sum()
    pick = RNG.multinomial(len(years), np.full(len(years), 1 / len(years)), 2000)
    lo, hi = np.percentile((pick @ A / ka) / (pick @ B / kb), [2.5, 97.5])
    ks = [k for k, (y, m) in enumerate(months) if isinstance(sel, slice) or (m - 1) in sel]
    Am = G[ks][:, a].sum(1); Bm = G[ks][:, b].sum(1)                     # per month, selected months only
    pick = RNG.multinomial(len(ks), np.full(len(ks), 1 / len(ks)), 2000)
    mlo, mhi = np.percentile((pick @ Am / ka) / (pick @ Bm / kb), [2.5, 97.5])
    return (A.sum() / ka / len(years), B.sum() / kb / len(years),
            (A.sum() / ka) / (B.sum() / kb), lo, hi, mlo, mhi)


def show(name, a, b, sel=slice(None)):
    da, db, r, lo, hi, mlo, mhi = ratio_range(a, b, sel)
    print(f'| {name} | {a.sum()} | {da:.2f} | {b.sum()} | {db:.2f} | {r:.2f} | {lo:.2f}-{hi:.2f} | {mlo:.2f}-{mhi:.2f} |')
    return r


bands = [('At least 1000 m', land & (elev >= 1000)),
         ('500 to 1000 m', land & (elev >= 500) & (elev < 1000)),
         ('200 to 500 m', land & (elev >= 200) & (elev < 500)),
         ('Under 200 m', land & (elev < 200))]
low = bands[-1][1]
print('| Mean elevation of cell | Cells | Strokes per km2 a year | Low cells | Strokes per km2 a year | Times the low land | Range, years resampled | Range, months resampled |')
print('|---|---|---|---|---|---|---|---|')
for name, m in bands[:-1]:
    show(name, m, low)
high = land & (elev >= 500)
r_high = show('**At least 500 m, pooled, against under 500 m**', high, land & ~high)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]),
                   ('December to February', [11, 0, 1]), ('March to May', [2, 3, 4])):
    show(f'At least 500 m, {label}', high, land & ~high, sel)

coast, inland = land & (share < 0.99), land & (share >= 0.99)
show('Coastal cells (part sea) against inland cells', coast, inland)
show('Coastal against inland, June to August', coast, inland, [5, 6, 7])
show('Coastal against inland, September to November', coast, inland, [8, 9, 10])
show('Coastal against inland, December to February', coast, inland, [11, 0, 1])

show('Island cells against mainland cells', island, mainland)
for label, sel in (('June to August', [5, 6, 7]), ('September to November', [8, 9, 10]), ('December to February', [11, 0, 1])):
    show(f'Island against mainland, {label}', island, mainland, sel)
print('island cells', int(island.sum()), 'mainland cells', int(mainland.sum()))
# Chance: move a feature outline to every place it fits inside the country.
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
        print(f'chance {name}: real {real:.2f} | outline fits nowhere else inside Greece'); return
    print(f'chance {name}: real {real:.2f} | {len(R)} other places: middle {np.median(R):.2f}, '
          f'95 % between {np.percentile(R, 2.5):.2f} and {np.percentile(R, 97.5):.2f}, highest {R.max():.2f} | '
          f'as high as the real one: {(R >= real).sum()}')
euboea = island & (Y > 37.9) & (Y < 39.1) & (X > 23.2) & (X < 24.7)
print('Euboea and Skyros cells', int(euboea.sum()))
chance('Euboea and Skyros cells', euboea)
t = total / KM2 / len(years)
k = np.unravel_index(np.where(land, t, 0).argmax(), t.shape)
print(f'busiest cell: {S[k[0]]:.1f} N, {W[k[1]]:.1f} E, {t[k]:.2f} strokes per km2 a year, mean elevation {elev[k]:.0f} m')
print('share of grid strokes on cells of at least 500 m:', round(float(total[high].sum() / total[land].sum()), 3),
      '| their share of the area:', round(float(KM2[high].sum() / KM2[land].sum()), 3))
print('grid cells', int(land.sum()), 'strokes', round(float(total[land].sum())), 'years', len(years))
