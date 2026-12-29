"""Suriname: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once (wglc.py has the address).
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
sr = np.zeros(X.size, bool)
for r in BORDERS['SR']['rings']:
    sr |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
sr = sr.reshape(X.shape)
area = KM2[sr].sum()
d = n[:, sr].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Suriname:', int(sr.sum()), '| their area, km2:', round(area))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
z = d.sum(1) == 0
print('days with no stroke in the whole country, by calendar month:', [int((z & (mo == m)).sum()) for m in range(1, 13)])
run = best = 0
for k in range(len(days)):
    run = run + 1 if z[k] else 0
    best = max(best, run)
print('longest run of days with no stroke in the whole country:', best)
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(sr, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {-X[i, j]:.3f} W, {tot[i, j]:.1f} per km2 a year')
for k in np.argsort(np.where(sr, tot, np.inf).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'darkest cells: centre {Y[i, j]:.3f} N {-X[i, j]:.3f} W, {tot[i, j]:.2f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[sr], [5, 50, 95]), 2))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, sr]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., sr], G[..., sr]
print('PART 2. 2019-2025 inside Suriname: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('WGLC per km2 by year:', np.round(g.sum(axis=(1, 2)) / area, 2))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 2))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 2))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
gt = np.where(sr, G.sum(axis=(0, 1)) / 7 / KM2, 0)
for k in np.argsort(gt.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'WGLC busiest cells: centre {Y[i, j]:.3f} N {-X[i, j]:.3f} W, {gt[i, j]:.2f} per km2 a year')
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
# Regions by cell centre. The coast runs west to east along the north, so the country is cut into bands by distance from the
# sea: a cell is sea if its centre is in no country (Suriname, Guyana, Venezuela, Brazil, France for French Guiana). The sea is
# looked for in a wider box than fetch.py's, 0 to 9 N, 61 W to 50 W, so the south-east finds the sea off French Guiana too.
# Then the coast band split at 55.5 W, and three patches seen on the map: the dark south-centre, the brighter south-west, and
# the dark corner at the mouth of the Marowijne in the north-east.
WX, WY = np.meshgrid(np.arange(-61, -50, .25) + .125, np.arange(0, 9, .25) + .125)
land = np.zeros(WX.size, bool)
for c in ('SR', 'GY', 'VE', 'BR', 'FR'):
    for r in BORDERS[c]['rings']:
        land |= Path(r).contains_points(np.c_[WX.ravel(), WY.ravel()])
sy, sx = WY.ravel()[~land], WX.ravel()[~land]
dist = np.array([np.hypot((sy - y) * 111.19, (sx - x) * 111.19 * np.cos(np.radians(y))).min() for y, x in zip(Y.ravel(), X.ravel())]).reshape(X.shape)
print('cells of Suriname by distance from the sea (km, cell centre to nearest sea cell centre):')
for name, m in (('the coast band, under 50 km from the sea', dist < 50), ('50 to 100 km', (dist >= 50) & (dist < 100)),
                ('100 to 150 km', (dist >= 100) & (dist < 150)), ('150 to 200 km', (dist >= 150) & (dist < 200)),
                ('200 to 300 km', (dist >= 200) & (dist < 300)), ('300 to 400 km', (dist >= 300) & (dist < 400)), ('400 km or more', dist >= 400),
                ('the coast band west of 55.5 W', (dist < 50) & (X < -55.5)), ('the coast band east of 55.5 W', (dist < 50) & (X >= -55.5)),
                ('the dark south-centre, 2.5 to 4.0 N, 56.75 to 55.5 W', (Y > 2.5) & (Y < 4.0) & (X > -56.75) & (X < -55.5)),
                ('the south-west, south of 3.5 N, west of 56.75 W', (Y < 3.5) & (X < -56.75)),
                ('the dark north-east corner, north of 5.5 N, east of 54.5 W', (Y > 5.5) & (X > -54.5))):
    m = m & sr
    print(f'{name}: {int(m.sum())} cells, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f} per km2 a year, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.2f}, share {G[..., m].sum() / F[..., m].sum():.3f}, share by year',
          np.round(G[..., m].sum(axis=(1, 2)) / F[..., m].sum(axis=(1, 2)), 3))

# Late 2025: the source has far fewer strokes over Africa and Europe from about 21 October 2025 than in any other year (found while doing
# Zambia). Does Suriname show it too?
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 2) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 2) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 3) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3))
late = np.array([x.month > 10 or (x.month == 10 and x.day >= 21) for x in days])
print('this grid, strokes per km2 from 21 October to 31 December, by year:', [round(float(d[late & (yr == y)].sum() / area), 2) for y in range(2019, 2026)])
# The same for the north of South America and the sea around it, 10 S to 13 N, 82 W to 34 W, all cells, land and sea.
NB = -82.0, -10.0, -34.0, 13.0
S2, W2, days2, n2 = read(sys.argv[1], box=NB)
t2 = n2.sum(axis=(1, 2)) / 1e6
del n2
print('NORTH OF SOUTH AMERICA, 10 S to 13 N, 82 W to 34 W. this grid, million strokes in November by year:', [round(float(t2[(yr == y) & (mo == 11)].sum()), 2) for y in range(2019, 2026)],
      '| December:', [round(float(t2[(yr == y) & (mo == 12)].sum()), 2) for y in range(2019, 2026)])
print('million strokes from 21 October to 31 December, by year:', [round(float(t2[late & (yr == y)].sum()), 2) for y in range(2019, 2026)])
lat2, lon2, months2, w2, _ = wglc.read(sys.argv[2], box=NB)
m2 = w2.sum(axis=(1, 2)) / 1e6
del w2
ym = {k: v for k, v in zip(months2, m2)}
print('WGLC, million strokes in November by year:', [round(float(ym[(y, 11)]), 2) for y in range(2019, 2026)], '| December:', [round(float(ym[(y, 12)]), 2) for y in range(2019, 2026)])
print('WGLC as a share of this grid in November and December together, by year:',
      [round(float((ym[(y, 11)] + ym[(y, 12)]) / t2[(yr == y) & (mo >= 11)].sum()), 3) for y in range(2019, 2026)])
