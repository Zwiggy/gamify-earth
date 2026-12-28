"""Botswana: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, years, months, the busiest and darkest cells. Part 2 puts WGLC on the same 0.25 degree cells
(three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by region, and looks at the end of 2025."""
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
bw = np.zeros(X.size, bool)
for r in BORDERS['BW']['rings']:
    bw |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
bw = bw.reshape(X.shape)
a = np.vstack(BORDERS['BW']['rings'])
print('border inside the box:', bool(a[:, 0].min() > BOX[0] and a[:, 0].max() < BOX[2] and a[:, 1].min() > BOX[1] and a[:, 1].max() < BOX[3]),
      '| border spans', a.min(0), 'to', a.max(0), '| box', BOX)
area = KM2[bw].sum()
d = n[:, bw].astype(float)                                   # day x cell, inside the country
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
print('PART 1. cells with their centre inside Botswana:', int(bw.sum()), '| their area, km2:', round(area))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('days with no stroke, by calendar month (of 7 years of that month):', {m: int(((d.sum(1) == 0) & (mo == m)).sum()) for m in range(1, 13)})
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
for k in np.argsort(np.where(bw, tot, -1).ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {-Y[i, j]:.3f} S {X[i, j]:.3f} E, {tot[i, j]:.2f} per km2 a year')
for k in np.argsort(np.where(bw, tot, 1e9).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'darkest cells: centre {-Y[i, j]:.3f} S {X[i, j]:.3f} E, {tot[i, j]:.2f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[bw], [5, 50, 95]), 2))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, bw]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
assert abs(lat[0] - S[0] - 1 / 24) < 1e-6 and abs(lon[0] - W[0] - 1 / 24) < 1e-6   # three by three WGLC cells make one cell here
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., bw], G[..., bw]
print('PART 2. 2019-2025 inside Botswana: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 3))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 3))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 3))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 3))
print('share of the year in each month, FLASHMAP:', np.round(f.sum(axis=(0, 2)) / f.sum(), 3))
print('share of the year in each month, WGLC:    ', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
gt = G.sum(axis=(0, 1)) / 7 / KM2
for k in np.argsort(np.where(bw, gt, 1e9).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'quietest cells in WGLC: centre {-Y[i, j]:.3f} S {X[i, j]:.3f} E, WGLC {gt[i, j]:.3f}, FLASHMAP {tot[i, j]:.2f} per km2 a year')
# Regions by cell centre, in this order; a cell goes to the first that fits. They follow the land roughly, not district borders.
REG = [('the north, north of 20 S (Okavango, Chobe)', Y > -20),
       ('the south-west, south of 22.5 S and west of 24 E (Kgalagadi)', (Y <= -22.5) & (X < 24)),
       ('the south-east, south of 23 S and east of 24 E (Gaborone, Kanye, Mahalapye)', (Y <= -23) & (X >= 24)),
       ('the east, east of 26 E, 20 S to 23 S (Francistown, Selebi-Phikwe, Tuli)', (X >= 26) & (Y > -23)),
       ('the centre, the rest (Central Kalahari, Ghanzi, Makgadikgadi)', np.ones(X.shape, bool))]
left = bw.copy()
for name, m in REG:
    m = m & left
    left &= ~m
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / a:.2f} per km2 a year, WGLC {gm.sum() / 7 / a:.3f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}')
print('cells left over:', int(left.sum()))
print('share by latitude band:', '; '.join(f'{-b:.0f}-{-b + 1:.0f} S: {int((bw & (Y <= b) & (Y > b - 1)).sum())} cells, {G[..., bw & (Y <= b) & (Y > b - 1)].sum() / F[..., bw & (Y <= b) & (Y > b - 1)].sum():.3f}' for b in range(-17, -27, -1) if (bw & (Y <= b) & (Y > b - 1)).any()))
print('share by longitude band:', '; '.join(f'{b}-{b + 1} E: {int((bw & (X >= b) & (X < b + 1)).sum())} cells, {G[..., bw & (X >= b) & (X < b + 1)].sum() / F[..., bw & (X >= b) & (X < b + 1)].sum():.3f}' for b in range(19, 30) if (bw & (X >= b) & (X < b + 1)).any()))
# Where does WGLC see Botswana better or worse? Its share of FLASHMAP in each cell, over seven years.
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
print('WGLC share by cell: percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[bw], [5, 25, 50, 75, 95]), 3))
for lab, ks in (('lowest', np.argsort(np.where(bw, sh, 9).ravel())[:5]), ('highest', np.argsort(np.where(bw, sh, -9).ravel())[::-1][:5])):
    print(f'cells where WGLC\'s share is {lab}:', [(f'{-Y[i, j]:.3f} S {X[i, j]:.3f} E', round(float(sh[i, j]), 3)) for i, j in [divmod(int(k), X.shape[1]) for k in ks]])
print('correlation of WGLC share with FLASHMAP density over the cells:', round(float(np.corrcoef(sh[bw], tot[bw])[0, 1]), 2),
      '| with latitude:', round(float(np.corrcoef(sh[bw], Y[bw])[0, 1]), 2), '| with longitude:', round(float(np.corrcoef(sh[bw], X[bw])[0, 1]), 2))
# Does the share drift over the years differently in the north and the south?
for name, m in (('north of 22 S', bw & (Y > -22)), ('south of 22 S', bw & (Y <= -22))):
    print(f'share by year, {name}:', np.round(G[..., m].sum(axis=(1, 2)) / F[..., m].sum(axis=(1, 2)), 3))

# Late 2025: the source has far fewer strokes over Africa from late October 2025 than in any other year (found while doing Zambia).
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 2) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 2) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 3) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3))
print('October by year, this grid:', [round(float(x), 2) for x in f[:, 9].sum(1) / area], '| WGLC:', [round(float(x), 3) for x in g[:, 9].sum(1) / area])
k21 = [k for k, x in enumerate(days) if x.month == 10]
for y in range(2019, 2026):
    e = [k for k in k21 if days[k].year == y]
    print(f'  {y}: October 1-20 {d[e[:20]].sum() / area:.2f}, October 21-31 {d[e[20:]].sum() / area:.2f} per km2', end='')
print()
print('the whole box read (Botswana and parts of its neighbours), November plus December per km2 by year, FLASHMAP:',
      np.round(F[:, 10:].sum(axis=(1, 2, 3)) / KM2.sum(), 2), '| WGLC:', np.round(G[:, 10:].sum(axis=(1, 2, 3)) / KM2.sum(), 3))
