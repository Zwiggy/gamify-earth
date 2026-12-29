"""Papua New Guinea: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Fetch it once (countries/VE/fetch.py does it).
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
rings = BORDERS['PG']['rings']
main = Path(max(rings, key=len)).contains_points(PTS).reshape(X.shape)     # the mainland: the longest ring
br = np.zeros(X.size, bool)
for r in rings:
    br |= Path(r).contains_points(PTS)
br = br.reshape(X.shape)
isl = br & ~main
ni = [r for r in rings if r is not max(rings, key=len) and min(p[0] for p in r) < 152 < max(p[0] for p in r) and min(p[1] for p in r) < -3.6 < max(p[1] for p in r)]
new_ireland = Path(ni[0]).contains_points(PTS).reshape(X.shape)                # the ring around 152.0 E 3.6 S
area = KM2[br].sum()
d = n[:, br].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Papua New Guinea:', int(br.sum()), '| their area, km2:', round(area), '| of them on islands:', int(isl.sum()))
print('rings of the border:', len(rings), '| rings with no cell centre inside (small islands, left out of the figures below):',
      sum(1 for r in rings if not Path(r).contains_points(PTS).any()))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), [str(days[k]) for k in np.nonzero(d.sum(1) == 0)[0]], '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
import netCDF4
ds = netCDF4.Dataset(sys.argv[1])
for k in np.nonzero(d.sum(1) == 0)[0]:
    world = [float(np.ma.filled(ds['CG_negative_stroke_count'][q], 0).sum() + np.ma.filled(ds['CG_positive_stroke_count'][q], 0).sum()) for q in (k - 1, k, k + 1)]
    print(f'{days[k]}: strokes in the whole world the day before, that day, the day after: {world[0]:.0f} {world[1]:.0f} {world[2]:.0f}'
          f' | in the country the day before and after: {d[k - 1].sum():.0f} {d[k + 1].sum():.0f}')
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(br, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
dark = np.argsort(np.where(br, tot, np.inf).ravel())[:5]
for k in dark:
    i, j = divmod(int(k), X.shape[1])
    print(f'darkest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.2f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[br], [5, 50, 95]), 2))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, br]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., br], G[..., br]
print('PART 2. 2019-2025 inside Papua New Guinea: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('WGLC per km2 by year:', np.round(g.sum(axis=(1, 2)) / area, 2))
print('WGLC per km2 a year in the five darkest cells above:', np.round(G.sum(axis=(0, 1)).ravel()[dark] / 7 / KM2.ravel()[dark], 2))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 2))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 2))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
for name, m in (('mainland west of 146 E, south of 6.5 S (the southern lowlands)', main & (X < 146) & (Y < -6.5)),
                ('mainland west of 146 E, 6.5 S to 5 S (roughly the highlands)', main & (X < 146) & (Y >= -6.5) & (Y <= -5)),
                ('mainland west of 146 E, north of 5 S (the Sepik and the north coast)', main & (X < 146) & (Y > -5)),
                ('mainland east of 146 E (Huon, Morobe, Oro, Central, Milne Bay)', main & (X >= 146)),
                ('the islands (New Britain, New Ireland, Bougainville, Manus and others)', isl),
                ('the central range crest, 5.5 S to 5 S, west of 144 E', main & (X < 144) & (Y > -5.5) & (Y < -5)),
                ('New Ireland (the cells with their centre on it)', new_ireland)):
    print(f'{name}: FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f} per km2 a year, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.2f}, share {G[..., m].sum() / F[..., m].sum():.2f}')
