"""Bolivia: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.bo FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.bo keeps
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
bo = np.zeros(X.size, bool)
for r in BORDERS['BO']['rings']:
    bo |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
bo = bo.reshape(X.shape)
area = KM2[bo].sum()
d = n[:, bo].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Bolivia:', int(bo.sum()), '| their area, km2:', round(area))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(bo, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[bo], [5, 50, 95]), 2))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, bo]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., bo], G[..., bo]
print('PART 2. 2019-2025 inside Bolivia: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 2))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 2))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
# Regions by cell centre. No height data is used: the regions are cut by two lines typed in by hand, so they are rough.
# ANDES_FRONT runs along the foot of the Andes, where the mountains meet the lowlands (east of it: lowlands).
# ALTIPLANO_EDGE runs along the eastern edge of the high plain, at the foot of the Cordillera Real and the eastern ranges.
ANDES_FRONT = [(-69.0, -13.5), (-68.8, -14.3), (-67.0, -15.5), (-65.5, -16.6), (-64.0, -17.3), (-63.3, -18.0), (-63.4, -19.5), (-63.6, -23.5)]
ALTIPLANO_EDGE = [(-69.0, -14.5), (-68.6, -15.2), (-68.0, -16.6), (-66.9, -17.9), (-66.4, -19.0), (-66.3, -20.5), (-66.0, -23.5)]


def west_of(line):
    """True for cells whose centre is west of the line (the line's lon at the cell's lat, interpolated)."""
    ly, lx = [p[1] for p in line][::-1], [p[0] for p in line][::-1]
    return X < np.interp(Y, ly, lx)


alti, andes = west_of(ALTIPLANO_EDGE), west_of(ANDES_FRONT)
REG = (('the Altiplano (high plain, west of the edge line)', alti), ('the eastern Andes (between the two lines)', andes & ~alti),
       ('the Amazon lowlands (east of the front, north of 16.5 S)', ~andes & (Y > -16.5)),
       ('the middle lowlands (east of the front, 16.5 S to 19 S)', ~andes & (Y <= -16.5) & (Y > -19)),
       ('the Chaco (east of the front, south of 19 S)', ~andes & (Y <= -19)))
for name, m in REG:
    m = m & bo
    print(f'{name}: {int(m.sum())} cells, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f} per km2 a year, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.2f}, share {G[..., m].sum() / F[..., m].sum():.2f}')
    print('   share by year:', np.round(G[..., m].sum(axis=(1, 2)) / F[..., m].sum(axis=(1, 2)), 2), '| correlation of the two maps in it:', round(float(np.corrcoef(F[..., m].sum(axis=(0, 1)), G[..., m].sum(axis=(0, 1)))[0, 1]), 2))
    print('   share by calendar month:', np.round(G[..., m].sum(axis=(0, 2)) / F[..., m].sum(axis=(0, 2)), 2))
# WGLC's share falls in September and October. Is that every year, or one odd season?
for y in range(7):
    print(f'{2019 + y}: WGLC share in September-October {G[y, 8:10][:, bo].sum() / F[y, 8:10][:, bo].sum():.2f}, in December-February of the same calendar year {G[y, [0, 1, 11]][:, bo].sum() / F[y, [0, 1, 11]][:, bo].sum():.2f}')
# The busiest days, and where in the country their strokes fell.
for k in np.argsort(d.sum(1))[::-1][:5]:
    print(f'busy day {days[k]}: {int(d[k].sum())} strokes; by region:', [int(n[k][m & bo].sum()) for _, m in REG])
# Does the dark and the bright on the map show in WGLC too? Rank every cell inside the country in each grid (0 darkest, 1 brightest).
fm, gm = F.sum(axis=(0, 1)) / 7 / KM2, G.sum(axis=(0, 1)) / 7 / KM2
rf = np.argsort(np.argsort(fm[bo])) / (bo.sum() - 1)
rg = np.argsort(np.argsort(gm[bo])) / (bo.sum() - 1)
print('rank correlation of the two maps:', round(float(np.corrcoef(rf, rg)[0, 1]), 2))
yy, xx = Y[bo], X[bo]
for label, order in (('darkest', np.argsort(fm[bo])[:8]), ('brightest', np.argsort(fm[bo])[::-1][:5])):
    for k in order:
        print(f'{label} FLASHMAP cells: centre {yy[k]:.3f} N {xx[k]:.3f} E, FLASHMAP {fm[bo][k]:.2f} (rank {rf[k]:.2f}), WGLC {gm[bo][k]:.2f} (rank {rg[k]:.2f})')
# Cells where the two networks disagree most on how bright a cell is, against the rest of the country.
lr = np.log((gm[bo] + .01) / (fm[bo] + .01))
lr -= np.median(lr)
for k in np.argsort(lr)[:5]:
    print(f'WGLC much lower than FLASHMAP, for this country: centre {yy[k]:.3f} N {xx[k]:.3f} E, FLASHMAP {fm[bo][k]:.2f}, WGLC {gm[bo][k]:.2f}, share {gm[bo][k] / fm[bo][k]:.2f}')
for k in np.argsort(lr)[::-1][:5]:
    print(f'WGLC much higher than FLASHMAP, for this country: centre {yy[k]:.3f} N {xx[k]:.3f} E, FLASHMAP {fm[bo][k]:.2f}, WGLC {gm[bo][k]:.2f}, share {gm[bo][k] / fm[bo][k]:.2f}')
