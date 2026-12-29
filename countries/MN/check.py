"""Mongolia: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Fetch it once.
Part 1 looks at the grid alone: days, years, months, the busiest cells. Part 2 puts WGLC on the same 0.25 degree cells
(three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by region, and looks for a part of
the country that one network sees less than the other: by band of longitude and latitude, and region by region over the years.
Areas: a 0.25 degree cell is 111.19 km x 0.25 north-south and that times the cosine of its latitude east-west."""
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
br = np.zeros(X.size, bool)
for r in BORDERS['MN']['rings']:
    br |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
br = br.reshape(X.shape)
area = KM2[br].sum()
d = n[:, br].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Mongolia:', int(br.sum()), '| their area, km2:', round(area))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
mo = np.array([x.month for x in days])
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| by calendar month:', [int(((d.sum(1) == 0) & (mo == m)).sum()) for m in range(1, 13)])
print('days with any stroke, by calendar month, out of all days of that month:', [f'{int(((d.sum(1) > 0) & (mo == m)).sum())}/{int((mo == m).sum())}' for m in range(1, 13)])
print('fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
yr = np.array([x.year for x in days])
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(br, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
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
print('PART 2. 2019-2025 inside Mongolia: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 3), '| share', round(g.sum() / f.sum(), 3))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 2))
fm = f.sum(axis=(0, 2))
print('the same by calendar month (- where FLASHMAP has none):', [f'{v:.2f}' if c else '-' for v, c in zip(g.sum(axis=(0, 2)) / np.where(fm, fm, 1), fm)])
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
REG = (('west, Altai and the lakes basin (west of 98 E)', X < 98), ('Gobi (98 E and east, south of 45 N)', (X >= 98) & (Y < 45)),
       ('north, Khangai, Khovsgol, Khentii (98-110 E, 45 N and north)', (X >= 98) & (X < 110) & (Y >= 45)),
       ('eastern steppe (110 E and east, 45 N and north)', (X >= 110) & (Y >= 45)))
for name, m in REG:
    m = m & br
    print(f'{name}: cells {int(m.sum())}, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.3f} per km2 a year, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.3f}, share {G[..., m].sum() / F[..., m].sum():.2f}')
    print('   share by year:', np.round(G[..., m].sum(axis=(1, 2)) / F[..., m].sum(axis=(1, 2)), 2), '| FLASHMAP per km2 by year:', np.round(F[..., m].sum(axis=(1, 2)) / KM2[m].sum(), 3))
print('by band of longitude, 2 degrees wide (west edge: FLASHMAP per km2 a year, WGLC, share):')
for x0 in range(88, 120, 2):
    m = br & (X >= x0) & (X < x0 + 2)
    if m.any():
        print(f'   {x0} E: {F[..., m].sum() / 7 / KM2[m].sum():.3f} {G[..., m].sum() / 7 / KM2[m].sum():.3f} {G[..., m].sum() / F[..., m].sum():.2f}')
print('the same in the north only (47-50 N), band 1 degree wide:')
for x0 in range(98, 120):
    m = br & (X >= x0) & (X < x0 + 1) & (Y >= 47) & (Y < 50)
    if m.any():
        print(f'   {x0} E: {F[..., m].sum() / 7 / KM2[m].sum():.3f} {G[..., m].sum() / 7 / KM2[m].sum():.3f} {G[..., m].sum() / F[..., m].sum():.2f}')
print('by band of latitude, 1 degree wide (south edge: FLASHMAP, WGLC, share):')
for y0 in range(41, 53):
    m = br & (Y >= y0) & (Y < y0 + 1)
    if m.any():
        print(f'   {y0} N: {F[..., m].sum() / 7 / KM2[m].sum():.3f} {G[..., m].sum() / 7 / KM2[m].sum():.3f} {G[..., m].sum() / F[..., m].sum():.2f}')
print('WGLC per km2 by year:', np.round(g.sum(axis=(1, 2)) / area, 3))
e, w_ = br & (X >= 108) & (X < 111) & (Y >= 47) & (Y < 50), br & (X >= 103) & (X < 106) & (Y >= 47) & (Y < 50)
print('north, 108-111 E over 103-106 E (47-50 N), strokes per km2, by year. FLASHMAP:',
      np.round((F[..., e].sum(axis=(1, 2)) / KM2[e].sum()) / (F[..., w_].sum(axis=(1, 2)) / KM2[w_].sum()), 2),
      '| WGLC:', np.round((G[..., e].sum(axis=(1, 2)) / KM2[e].sum()) / (G[..., w_].sum(axis=(1, 2)) / KM2[w_].sum()), 2))
