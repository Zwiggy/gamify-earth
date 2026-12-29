"""Guatemala: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, years, months, the busiest cells. Part 2 puts WGLC on the same 0.25 degree cells
(three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by region."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import BOX, read
import wglc

S, W, days, n = read(sys.argv[1])
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
gt = np.zeros(X.size, bool)
for r in BORDERS['GT']['rings']:
    gt |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
gt = gt.reshape(X.shape)
area = KM2[gt].sum()
d = n[:, gt].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Guatemala:', int(gt.sum()), '| their area, km2:', round(area))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
print('days with no stroke in the whole country, by calendar month (of about 217 days in each):', [int(((d.sum(1) == 0) & (mo == m)).sum()) for m in range(1, 13)])
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(gt, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {-X[i, j]:.3f} W, {tot[i, j]:.1f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[gt], [5, 50, 95]), 2))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, gt]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., gt], G[..., gt]
print('PART 2. 2019-2025 inside Guatemala: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 2))
print('the same over the whole box read (Guatemala and parts of its neighbours), FLASHMAP:', np.round(F.sum(axis=(1, 2, 3)) / KM2.sum(), 2), '| WGLC:', np.round(G.sum(axis=(1, 2, 3)) / KM2.sum(), 2))
for y in range(7):
    print(f'{2019 + y} per km2 by month, FLASHMAP:', np.round(f[y].sum(1) / area, 2), '| WGLC:', np.round(g[y].sum(1) / area, 3))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 2))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 2))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
print('lowest cells:', [(f'{Y[i, j]:.3f} N {-X[i, j]:.3f} W', round(float(tot[i, j]), 2)) for i, j in [divmod(int(k), X.shape[1]) for k in np.argsort(np.where(gt, tot, 1e9).ravel())[:5]]])
# Regions by cell centre, in this order; a cell goes to the first that fits. They follow the land roughly, not departments.
# The Pacific: cells whose centre is in none of the five countries of the box, south of 14.75 N and west of 89.75 W (the
# Caribbean, in the Gulf of Honduras, lies far to the north-east of that corner).
landbox = np.zeros(X.size, bool)
for c in ('GT', 'MX', 'SV', 'HN', 'BZ'):
    for r in BORDERS[c]['rings']:
        landbox |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
pac = ~landbox.reshape(X.shape) & (Y < 14.75) & (X < -89.75)
dpac = np.full(X.shape, 1e9)
for y, x in zip(Y[pac], X[pac]):
    dpac = np.minimum(dpac, np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))))
REG = [('Peten, the northern lowland (north of 16 N)', Y >= 16),
       ('the Pacific slope and plain (centre within 60 km of a Pacific cell centre)', dpac <= 60),
       ('the east, towards the Caribbean and Honduras (east of 89.5 W)', X >= -89.5),
       ('the western highlands (west of 90.75 W)', X < -90.75),
       ('the central highlands and the Verapaces (the rest)', np.ones(X.shape, bool))]
left = gt.copy()
for name, m in REG:
    m = m & left
    left &= ~m
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / a:.2f} per km2 a year, WGLC {gm.sum() / 7 / a:.2f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}'
          f' | Nov-Apr share of year FLASHMAP {fm.sum(0)[[10, 11, 0, 1, 2, 3]].sum() / fm.sum():.2f}, WGLC {gm.sum(0)[[10, 11, 0, 1, 2, 3]].sum() / gm.sum():.2f}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fm.ravel(), gm.ravel())[0, 1]:.2f}')
print('cells left over:', int(left.sum()))
# Where does WGLC see Guatemala better or worse? Its share of FLASHMAP in each cell, over seven years.
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
print('WGLC share by cell: percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[gt], [5, 25, 50, 75, 95]), 3))
for lab, ks in (('lowest', np.argsort(np.where(gt, sh, 9).ravel())[:5]), ('highest', np.argsort(np.where(gt, sh, -9).ravel())[::-1][:5])):
    print(f'cells where WGLC\'s share is {lab}:', [(f'{Y[i, j]:.3f} N {-X[i, j]:.3f} W', round(float(sh[i, j]), 3)) for i, j in [divmod(int(k), X.shape[1]) for k in ks]])
print('correlation of WGLC share with FLASHMAP density over the cells:', round(float(np.corrcoef(sh[gt], tot[gt])[0, 1]), 2),
      '| with latitude:', round(float(np.corrcoef(sh[gt], Y[gt])[0, 1]), 2), '| with longitude:', round(float(np.corrcoef(sh[gt], X[gt])[0, 1]), 2))
wt = G.sum(axis=(0, 1)) / 7 / KM2
for k in np.argsort(np.where(gt, wt, 1e9).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'quietest cells in WGLC: centre {Y[i, j]:.3f} N {-X[i, j]:.3f} W, WGLC {wt[i, j]:.2f}, FLASHMAP {tot[i, j]:.2f} per km2 a year')
# Late 2025: the source seems short of strokes from about 21 October 2025, most over Africa and Europe (found while doing Zambia).
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 2) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 2) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 3) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December as a share of each year of this grid:', [round(float(x), 3) for x in f[:, 10:].sum((1, 2)) / f.sum((1, 2))], '| WGLC:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / g.sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3))
dd = d.sum(1)
for a, b in (('2025-10-01', '2025-10-21'), ('2025-10-21', '2025-11-11')):
    import datetime as DT
    A, B = DT.date.fromisoformat(a), DT.date.fromisoformat(b)
    print(f'strokes per day, {a} to {b} (end not included), by year:', [round(float(np.mean([dd[k] for k, x in enumerate(days) if x.year == y and A.replace(year=y) <= x < B.replace(year=y)]))) for y in range(2019, 2026)])
