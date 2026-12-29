"""Sri Lanka: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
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
PTS = np.c_[X.ravel(), Y.ravel()]
mg = np.zeros(X.size, bool)
for r in BORDERS['LK']['rings']:
    mg |= Path(r).contains_points(PTS)
mg = mg.reshape(X.shape)
area = KM2[mg].sum()
d = n[:, mg].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Sri Lanka:', int(mg.sum()), '| their area, km2:', round(area))
print('rings of the border:', len(BORDERS['LK']['rings']), '| rings with no cell centre inside (small islands, left out of the figures below):',
      sum(1 for r in BORDERS['LK']['rings'] if not Path(r).contains_points(PTS).any()))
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
print('strokes per km2 in each calendar month, the average over seven years:', np.round([d[mo == m].sum() / 7 / area for m in range(1, 13)], 2))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(mg, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
dark = np.argsort(np.where(mg, tot, np.inf).ravel())[:5]
for k in dark:
    i, j = divmod(int(k), X.shape[1])
    print(f'darkest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.2f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[mg], [5, 50, 95]), 2))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, mg]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., mg], G[..., mg]
print('PART 2. 2019-2025 inside Sri Lanka: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('WGLC per km2 by year:', np.round(g.sum(axis=(1, 2)) / area, 2))
print('WGLC per km2 a year in the five darkest cells above:', np.round(G.sum(axis=(0, 1)).ravel()[dark] / 7 / KM2.ravel()[dark], 2))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 2))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 2))
print('share of the year in each month, FLASHMAP:', np.round(f.sum(axis=(0, 2)) / f.sum(), 3))
print('share of the year in each month, WGLC:    ', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('strokes per km2 in each calendar month, average, FLASHMAP:', np.round(f.sum(axis=(0, 2)) / 7 / area, 2))
print('strokes per km2 in each calendar month, average, WGLC:    ', np.round(g.sum(axis=(0, 2)) / 7 / area, 3))
for y in range(7):
    print(f'{2019 + y}, biggest month: FLASHMAP {int(f[y].sum(1).argmax()) + 1}, WGLC {int(g[y].sum(1).argmax()) + 1}'
          f' | share of the year in March-May and October-November (the months between the monsoons): FLASHMAP {f[y, [2, 3, 4, 9, 10]].sum() / f[y].sum():.2f}, WGLC {g[y, [2, 3, 4, 9, 10]].sum() / g[y].sum():.2f}')
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
bd = days[int(d.sum(1).argmax())]
print(f'the busiest day, {bd}, and the days around it:', [int(d[k].sum()) for k in range(int(d.sum(1).argmax()) - 3, int(d.sum(1).argmax()) + 4)])
print(f'its month ({bd.month}) in each year, per km2: FLASHMAP', np.round(f[:, bd.month - 1].sum(1) / area, 2), '| WGLC', np.round(g[:, bd.month - 1].sum(1) / area, 3))
# Regions by cell centre. The wet zone is roughly the south-west quarter of the island; the dry zone is the north and east.
for name, m in (('the north, north of 8.75 N (Jaffna and the north of the Vanni)', Y > 8.75),
                ('the north-central and east dry zone, 7.5 to 8.75 N', (Y > 7.5) & (Y <= 8.75)),
                ('the wet south-west, south of 7.5 N and west of 80.5 E (Colombo, Kalutara, Galle, Ratnapura)', (Y <= 7.5) & (X < 80.5)),
                ('the hills and the south below them, south of 7.5 N, 80.5 to 81 E', (Y <= 7.5) & (X >= 80.5) & (X < 81)),
                ('the south-east and east, south of 7.5 N and east of 81 E', (Y <= 7.5) & (X >= 81)),
                ('the dark patch in the hills, 6.75 to 7.25 N, 80.5 to 81 E', (Y > 6.75) & (Y < 7.25) & (X >= 80.5) & (X < 81)),
                ('the coast: cells within 30 km of a cell centre outside the border', None),
                ('the rest, further inland', False)):
    if m is None or m is False:
        out = ~mg
        nearsea = np.zeros(X.shape, bool)
        for y, x in zip(Y[out], X[out]):
            nearsea |= np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= 30
        m = nearsea if m is None else ~nearsea
    m = m & mg
    by_year = G[..., m].sum(axis=(1, 2)) / F[..., m].sum(axis=(1, 2))
    print(f'{name}: {int(m.sum())} cells, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f} per km2 a year, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.2f}, share {G[..., m].sum() / F[..., m].sum():.3f}, share by year {np.round(by_year, 3)}')

# Late 2025: the source has far fewer strokes over Africa and Europe from about 21 October 2025 than in any other year (found while doing Zambia).
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 2) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 2) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 3) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3))
