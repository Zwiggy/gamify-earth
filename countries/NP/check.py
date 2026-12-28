"""Nepal: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, years, months, the busiest cells. Part 2 puts WGLC on the same 0.25 degree cells
(three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by region. The regions are the
southern, middle and northern third of the country (by latitude within each column of cells) and the west and east halves."""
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
np_ = np.zeros(X.size, bool)
for r in BORDERS['NP']['rings']:
    np_ |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
np_ = np_.reshape(X.shape)
area = KM2[np_].sum()
d = n[:, np_].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Nepal:', int(np_.sum()), '| their area, km2:', round(area))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
z = d.sum(1) == 0
print('days with no stroke in the whole country, by calendar month:', [int((z & (mo == m)).sum()) for m in range(1, 13)])
wet = np.isin(mo, (5, 6, 7, 8, 9))
run = best = 0
for k in range(len(days)):
    run = run + 1 if z[k] and wet[k] else 0
    best = max(best, run)
print('longest run of days with no stroke, May to September:', best)
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(np_, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
print('darkest cells:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(tot[i, j]), 2)) for i, j in [divmod(int(k), X.shape[1]) for k in np.argsort(np.where(np_, tot, 1e9).ravel())[:5]]])
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[np_], [5, 50, 95]), 2))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, np_]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
assert abs(lat[0] - S[0] - 1 / 24) < 1e-6 and abs(lon[0] - W[0] - 1 / 24) < 1e-6   # three by three WGLC cells make one cell here
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., np_], G[..., np_]
print('PART 2. 2019-2025 inside Nepal: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 3))
print('the same over the whole box read (Nepal and parts of India and China), FLASHMAP:', np.round(F.sum(axis=(1, 2, 3)) / KM2.sum(), 2), '| WGLC:', np.round(G.sum(axis=(1, 2, 3)) / KM2.sum(), 3))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 3))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 3))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
# Late 2025: the source has far fewer strokes over Africa and Europe from about 21 October 2025 than in any other year (found while doing Zambia).
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 3) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 4) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 4) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 4))
print('October by year, this grid:', [round(float(x), 3) for x in f[:, 9].sum(1) / area], '| WGLC:', [round(float(x), 4) for x in g[:, 9].sum(1) / area])
late = [int(d[(yr == y) & (mo == 10) & (np.array([x.day for x in days]) >= 21)].sum()) for y in range(2019, 2026)]
print('strokes in Nepal from 21 to 31 October, by year:', late)

# Regions. The belts run east-west, but the country slants: the border with India is near 26.5 N in the east and 28.7 N in the
# west. So each column of cells (0.25 degrees of longitude) is split into a southern, middle and northern third by rank of
# latitude, among its cells inside Nepal: third = floor(3 * rank / count), so a column of 7 cells gives 3, 2 and 2.
third = np.full(X.shape, -1)
for j in range(X.shape[1]):
    ii = np.where(np_[:, j])[0]
    for k, i in enumerate(ii):
        third[i, j] = 3 * k // len(ii)
mid = float(np.median(X[np_]))
REG = [('the southern third', third == 0), ('the middle third', third == 1), ('the northern third', third == 2),
       (f'the west half (cell centres west of {mid:.3f} E)', np_ & (X < mid)), (f'the east half (east of {mid:.3f} E)', np_ & (X >= mid))]
for b, bn in ((0, 'southern'), (2, 'northern')):
    for h, hn, hm in ((0, 'west', X < mid), (1, 'east', X >= mid)):
        REG.append((f'the {bn} third, {hn} half', (third == b) & hm))
for name, m in REG:
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells, centres {Y[m].min():.3f} to {Y[m].max():.3f} N | FLASHMAP {fm.sum() / 7 / a:.2f} per km2 a year, WGLC {gm.sum() / 7 / a:.3f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | FLASHMAP by year {np.round(fm.sum(1) / a, 2)}'
          f' | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}'
          f' | Mar-May share of year FLASHMAP {fm.sum(0)[2:5].sum() / fm.sum():.2f}, WGLC {gm.sum(0)[2:5].sum() / gm.sum():.2f}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fm.ravel(), gm.ravel())[0, 1]:.2f}')
print('cells in no third:', int((np_ & (third < 0)).sum()))
for b in range(3):
    m = third == b
    print(f'third {b} (0 south, 2 north): FLASHMAP over the southern third by year:',
          np.round((F[..., m].sum((1, 2)) / KM2[m].sum()) / (F[..., third == 0].sum((1, 2)) / KM2[third == 0].sum()), 3),
          '| WGLC:', np.round((G[..., m].sum((1, 2)) / KM2[m].sum()) / (G[..., third == 0].sum((1, 2)) / KM2[third == 0].sum()), 3))
# Where does WGLC see Nepal better or worse? Its share of FLASHMAP in each cell, over seven years.
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
print('WGLC share by cell: percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[np_], [5, 25, 50, 75, 95]), 3))
for lab, ks in (('lowest', np.argsort(np.where(np_, sh, 9).ravel())[:5]), ('highest', np.argsort(np.where(np_, sh, -9).ravel())[::-1][:5])):
    print(f'cells where WGLC\'s share is {lab}:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(sh[i, j]), 3)) for i, j in [divmod(int(k), X.shape[1]) for k in ks]])
print('correlation of WGLC share with FLASHMAP density over the cells:', round(float(np.corrcoef(sh[np_], tot[np_])[0, 1]), 2),
      '| with latitude:', round(float(np.corrcoef(sh[np_], Y[np_])[0, 1]), 2), '| with longitude:', round(float(np.corrcoef(sh[np_], X[np_])[0, 1]), 2))
gt = G.sum(axis=(0, 1)) / 7 / KM2
for k in np.argsort(np.where(np_, gt, 1e9).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'quietest cells in WGLC: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, WGLC {gt[i, j]:.3f}, FLASHMAP {tot[i, j]:.2f} per km2 a year')
for k in np.argsort(np.where(np_, gt, -1).ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells in WGLC: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, WGLC {gt[i, j]:.3f}, FLASHMAP {tot[i, j]:.2f} per km2 a year')
