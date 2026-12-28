"""Nicaragua: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once by hand from that record.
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
ni = np.zeros(X.size, bool)
for r in BORDERS['NI']['rings']:
    ni |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
ni = ni.reshape(X.shape)
area = KM2[ni].sum()
d = n[:, ni].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Nicaragua:', int(ni.sum()), '| their area, km2:', round(area))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
z = d.sum(1) == 0
print('days with no stroke in the whole country, by calendar month:', [int((z & (mo == m)).sum()) for m in range(1, 13)])
wet = np.isin(mo, (5, 6, 7, 8, 9, 10))
run = best = 0
for k in range(len(days)):
    run = run + 1 if z[k] and wet[k] else 0
    best = max(best, run)
print('longest run of days with no stroke, May to October:', best)
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(d[yr == y].sum() / area, 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(ni, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[ni], [5, 50, 95]), 2))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, ni]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., ni], G[..., ni]
print('PART 2. 2019-2025 inside Nicaragua: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('WGLC per km2 by year:', np.round(g.sum(axis=(1, 2)) / area, 2))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 2))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 2))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
# Regions by cell centre, in whole quarter degrees. The north-west Pacific plain (Leon, Chinandega) and the dark hills of the
# north are the two ends of the map; the Caribbean side is split at 12.75 N.
A = (X < -86.25) & (Y < 13.25)
for name, m in (('the north-west Pacific plain: west of 86.25 W, south of 13.25 N', A),
                ('the northern hills: west of 85.25 W, north of 12.75 N, the rest', (X < -85.25) & (Y >= 12.75) & ~A),
                ('the south-west and the lakes: 86.25 W to 84.5 W, south of 12.75 N', (X >= -86.25) & (X < -84.5) & (Y < 12.75)),
                ('the north-east, to the Caribbean: east of 85.25 W, north of 12.75 N', (X >= -85.25) & (Y >= 12.75)),
                ('the south-east, to the Caribbean: east of 84.5 W, south of 12.75 N', (X >= -84.5) & (Y < 12.75))):
    m = m & ni
    print(f'{name}: cells {int(m.sum())}, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f} per km2 a year, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.2f}, share {G[..., m].sum() / F[..., m].sum():.3f}, share by year', np.round(G[:, :, m].sum((1, 2)) / F[:, :, m].sum((1, 2)), 3))
# Does one network see part of the country worse? WGLC's share of this grid cell by cell, and how it changes across the country.
sh = g.sum((0, 1)) / f.sum((0, 1))
print('WGLC share by cell: percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh, [5, 25, 50, 75, 95]), 3),
      '| correlation of the share with longitude:', round(float(np.corrcoef(sh, X[ni])[0, 1]), 2), '| with latitude:', round(float(np.corrcoef(sh, Y[ni])[0, 1]), 2),
      '| with this grid\'s density:', round(float(np.corrcoef(sh, tot[ni])[0, 1]), 2))
# Late 2025: the source has far fewer strokes over Africa from late October 2025 than in any other year (found while doing Zambia; it seems to be most over Africa and Europe).
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 2) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 2) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 3) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3))

# 2025 as a whole is low here, while the two last months hold almost nothing in this dry season. So: month by month, both grids.
print('2025 BY MONTH. this grid, strokes per km2, rows 2019 to 2025, columns January to December:')
for y in range(7):
    print(2019 + y, np.round(f[y].sum(1) / area, 2), '| WGLC', np.round(g[y].sum(1) / area, 2), '| WGLC share', np.round(g[y].sum(1) / np.maximum(f[y].sum(1), 1), 2))
# Is 2025 low only over Nicaragua? The same yearly totals for a wide box over Central America and the seas beside it, land and sea.
WIDE = -92.0, 7.0, -77.0, 18.0
S2, W2, days2, n2 = read(sys.argv[1], box=WIDE)
yr2 = np.array([x.year for x in days2])
fw = np.array([n2[yr2 == y].sum() for y in range(2019, 2026)])
mo2 = np.array([x.month for x in days2])
fw59 = np.array([n2[(yr2 == y) & (mo2 >= 5) & (mo2 <= 9)].sum() for y in range(2019, 2026)])
del n2
_, _, months2, w2, _ = wglc.read(sys.argv[2], box=WIDE)
gw = w2.reshape(len(months2) // 12, 12, -1).sum(2)[2019 - months2[0][0]:2026 - months2[0][0]]
del w2
print('WIDE BOX 92 W to 77 W, 7 N to 18 N. this grid, millions of strokes by year:', np.round(fw / 1e6, 2), '| WGLC:', np.round(gw.sum(1) / 1e6, 2), '| WGLC share:', np.round(gw.sum(1) / fw, 2))
print('the same, May to September only. this grid:', np.round(fw59 / 1e6, 2), '| WGLC:', np.round(gw[:, 4:9].sum(1) / 1e6, 2), '| WGLC share:', np.round(gw[:, 4:9].sum(1) / fw59, 2))
