"""Zimbabwe: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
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
zw = np.zeros(X.size, bool)
for r in BORDERS['ZW']['rings']:
    zw |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
zw = zw.reshape(X.shape)
area = KM2[zw].sum()
d = n[:, zw].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Zimbabwe:', int(zw.sum()), '| their area, km2:', round(area))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(zw, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {-Y[i, j]:.3f} S {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
for k in np.argsort(np.where(zw & (X > 29), tot, 0).ravel())[::-1][:3]:   # the busiest cells outside the north-west
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells east of 29 E: centre {-Y[i, j]:.3f} S {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[zw], [5, 50, 95]), 2))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, zw]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
assert abs(lat[0] - S[0] - 1 / 24) < 1e-6 and abs(lon[0] - W[0] - 1 / 24) < 1e-6   # three by three WGLC cells make one cell here
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., zw], G[..., zw]
print('PART 2. 2019-2025 inside Zimbabwe: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 2))
print('the same over the whole box read (Zimbabwe and parts of its neighbours), FLASHMAP:', np.round(F.sum(axis=(1, 2, 3)) / KM2.sum(), 2), '| WGLC:', np.round(G.sum(axis=(1, 2, 3)) / KM2.sum(), 2))
for y in range(7):
    print(f'{2019 + y} per km2 by month, FLASHMAP:', np.round(f[y].sum(1) / area, 2), '| WGLC:', np.round(g[y].sum(1) / area, 3))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 2))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 2))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
print('lowest cells:', [(f'{-Y[i, j]:.3f} S {X[i, j]:.3f} E', round(float(tot[i, j]), 2)) for i, j in [divmod(int(k), X.shape[1]) for k in np.argsort(np.where(zw, tot, 1e9).ravel())[:5]]])
# Regions by cell centre, in this order; a cell goes to the first that fits. They follow the provinces roughly, not exactly.
REG = [('the north-west, Hwange and Lake Kariba (west of 29.5 E, north of 19 S)', (X < 29.5) & (Y > -19)),
       ('the eastern highlands, along the Mozambique border (east of 32.25 E, north of 21 S)', (X >= 32.25) & (Y > -21)),
       ('the north, Mashonaland and Harare (north of 18.5 S)', Y > -18.5),
       ('the south-west, Matabeleland and Bulawayo (west of 29.5 E)', X < 29.5),
       ('the centre, the Midlands and Masvingo (north of 20.5 S)', Y > -20.5),
       ('the south-east lowveld (the rest)', np.ones(X.shape, bool))]
left = zw.copy()
for name, m in REG:
    m = m & left
    left &= ~m
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / a:.2f} per km2 a year, WGLC {gm.sum() / 7 / a:.2f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}'
          f' | Dec-Feb share of year FLASHMAP {fm.sum(0)[[11, 0, 1]].sum() / fm.sum():.2f}, WGLC {gm.sum(0)[[11, 0, 1]].sum() / gm.sum():.2f}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fm.ravel(), gm.ravel())[0, 1]:.2f}')
print('cells left over:', int(left.sum()))
# Botswana's check found WGLC's share falling from north to south. Does it here? Share by band of latitude and of longitude.
band = lambda m: f'{int(m.sum())} cells, {G[..., m].sum() / F[..., m].sum():.3f}'
print('share by latitude band:', '; '.join(f'{-b:.0f}-{-b + 1:.0f} S: ' + band(zw & (Y <= b) & (Y > b - 1)) for b in range(-15, -23, -1) if (zw & (Y <= b) & (Y > b - 1)).any()))
print('share by longitude band:', '; '.join(f'{b}-{b + 1} E: ' + band(zw & (X >= b) & (X < b + 1)) for b in range(25, 34) if (zw & (X >= b) & (X < b + 1)).any()))
print('the same over the whole box read, by latitude band:', '; '.join(f'{-b:.0f}-{-b + 1:.0f} S: ' + band((Y <= b) & (Y > b - 1)) for b in range(-15, -23, -1) if ((Y <= b) & (Y > b - 1)).any()))
for name, m in (('north of 19 S', zw & (Y > -19)), ('south of 19 S', zw & (Y <= -19))):
    print(f'share {name} by year:', np.round(G[..., m].sum((1, 2)) / F[..., m].sum((1, 2)), 3))
# Where does WGLC see Zimbabwe better or worse? Its share of FLASHMAP in each cell, over seven years.
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
print('WGLC share by cell: percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[zw], [5, 25, 50, 75, 95]), 3))
for lab, ks in (('lowest', np.argsort(np.where(zw, sh, 9).ravel())[:5]), ('highest', np.argsort(np.where(zw, sh, -9).ravel())[::-1][:5])):
    print(f'cells where WGLC\'s share is {lab}:', [(f'{-Y[i, j]:.3f} S {X[i, j]:.3f} E', round(float(sh[i, j]), 3)) for i, j in [divmod(int(k), X.shape[1]) for k in ks]])
print('correlation of WGLC share with FLASHMAP density over the cells:', round(float(np.corrcoef(sh[zw], tot[zw])[0, 1]), 2),
      '| with latitude:', round(float(np.corrcoef(sh[zw], Y[zw])[0, 1]), 2), '| with longitude:', round(float(np.corrcoef(sh[zw], X[zw])[0, 1]), 2))
gt = G.sum(axis=(0, 1)) / 7 / KM2
for k in np.argsort(np.where(zw, gt, 1e9).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'quietest cells in WGLC: centre {-Y[i, j]:.3f} S {X[i, j]:.3f} E, WGLC {gt[i, j]:.2f}, FLASHMAP {tot[i, j]:.2f} per km2 a year')
# Late 2025: the source has far fewer strokes over Africa and Europe from about 21 October 2025 than in any other year (found while doing Zambia).
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 2) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 2) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 3) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3))
print('this grid, strokes per km2 in 1-20 October and 21-31 October by year:', [(int(y), round(float(d[(yr == y) & (mo == 10) & (np.array([x.day for x in days]) <= 20)].sum() / area), 2), round(float(d[(yr == y) & (mo == 10) & (np.array([x.day for x in days]) > 20)].sum() / area), 2)) for y in range(2019, 2026)])
