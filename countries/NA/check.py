"""Namibia: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, years, months, the busiest cells. Part 2 puts WGLC on the same 0.25 degree cells
(three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month, by region and by distance from the sea.
Sea: a cell whose centre is inside no country's border."""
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


def inside(rings):
    m = np.zeros(len(PTS), bool)
    for r in rings:
        m |= Path(r).contains_points(PTS)
    return m.reshape(X.shape)


na = inside(BORDERS['NA']['rings'])
land = np.zeros(X.shape, bool)
for c, b in BORDERS.items():
    a = np.vstack(b['rings'])
    if a[:, 0].max() > BOX[0] and a[:, 0].min() < BOX[2] and a[:, 1].max() > BOX[1] and a[:, 1].min() < BOX[3]:
        land |= inside(b['rings'])
sea = ~land
sy, sx = Y[sea], X[sea]
KM = np.array([np.hypot((sy - y) * 111.19, (sx - x) * 111.19 * np.cos(np.radians(y))).min() for y, x in PTS[:, ::-1]]).reshape(X.shape)
area = KM2[na].sum()
d = n[:, na].astype(float)                                   # day x cell, inside the country
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
print('PART 1. cells with their centre inside Namibia:', int(na.sum()), '| their area, km2:', round(area))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('days with no stroke, by calendar month (of 7 years of that month):', {m: int(((d.sum(1) == 0) & (mo == m)).sum()) for m in range(1, 13)})
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(na, tot, -1)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {-Y[i, j]:.3f} S {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
tot_in = np.where(na, tot, 1e9)
for k in np.argsort(tot_in.ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'darkest cells: centre {-Y[i, j]:.3f} S {X[i, j]:.3f} E, {tot[i, j]:.3f} per km2 a year, {int(n[:, i, j].sum())} strokes in seven years')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[na], [5, 50, 95]), 2))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, na]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))
print('the same on the logarithm of 1 + strokes (the country spans a hundredfold, so plain correlation is ruled by the bright north-east):', np.round([np.corrcoef(np.log1p(by[k]), np.log1p(by.sum(0)))[0, 1] for k in range(7)], 2))
print('land cells in the box outside Namibia:', int((~na & land).sum()), '| sea cells in the box:', int(sea.sum()))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., na], G[..., na]
print('PART 2. 2019-2025 inside Namibia: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 2))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 2))
print('share of the year in each month, FLASHMAP:', np.round(f.sum(axis=(0, 2)) / f.sum(), 3))
print('share of the year in each month, WGLC:    ', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('the same on the logarithm of 1 + strokes:', round(float(np.corrcoef(np.log1p(f.sum(axis=(0, 1))), np.log1p(g.sum(axis=(0, 1))))[0, 1]), 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
gc = g.sum(axis=(0, 1))
print('cells with fewer than 10 WGLC strokes in seven years:', int((gc < 10).sum()), '| fewer than 50:', int((gc < 50).sum()), '| of', int(na.sum()))
# Regions by cell centre. The coast strip is the land within 100 km of the sea (the Namib); the rest is cut by latitude.
# 19.5 S is roughly the south edge of the Owambo and Kavango regions; 24.5 S runs south of Rehoboth and Gobabis.
inl = KM > 100
REG = (('the coast strip, land within 100 km of the sea', ~inl),
       ('the north-west, north of 19.5 S and west of 18 E (Kunene, Owambo)', inl & (Y > -19.5) & (X < 18)),
       ('the north-east, north of 19.5 S and east of 18 E (Kavango, Zambezi)', inl & (Y > -19.5) & (X >= 18)),
       ('the centre, 19.5 S to 24.5 S (highlands, and the Kalahari to the east)', inl & (Y <= -19.5) & (Y > -24.5)),
       ('the south, south of 24.5 S', inl & (Y <= -24.5)))
for name, m in REG:
    m = m & na
    print(f'{name}: {int(m.sum())} cells, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f} per km2 a year, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.3f}, share {G[..., m].sum() / F[..., m].sum():.3f}')
    print('    share by year:', np.round(G[..., m].sum(axis=(1, 2)) / F[..., m].sum(axis=(1, 2)), 3))
print('share of WGLC against FLASHMAP by distance from the sea, inside Namibia:')
for a, b in ((0, 50), (50, 100), (100, 200), (200, 300), (300, 450), (450, 2000)):
    m = na & (KM > a) & (KM <= b) if a else na & (KM <= b)
    print(f'    {a}-{b} km: {int(m.sum())} cells, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.3f}, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.4f} per km2 a year, share {G[..., m].sum() / F[..., m].sum():.3f}, WGLC strokes in seven years {int(G[..., m].sum())}')
print('share by longitude band, inland cells only (more than 100 km from the sea):')
for a in range(12, 26, 2):
    m = na & inl & (X >= a) & (X < a + 2)
    if m.any():
        print(f'    {a}-{a + 2} E: {int(m.sum())} cells, share {G[..., m].sum() / F[..., m].sum():.3f}')
# The Zambezi strip is narrow. For each 0.25 degree column east of 21 E: cells with their centre in Namibia, and the strip's width
# north to south through the column's centre, from the border.
rings = [Path(r) for r in BORDERS['NA']['rings']]
fy = np.arange(-19, -17, .005)
out = []
for j in np.where((W >= 21) & (W < BOX[2]))[0]:
    wide = sum(any(p.contains_point((W[j] + .125, y)) for p in rings) for y in fy) * .005 * 111.19
    out.append(f'{W[j] + .125:.3f} E: {int(na[:, j].sum())} cells, {wide:.0f} km')
print('the Zambezi strip, by 0.25 degree column east of 21 E (centre: cells inside, width in km):', '; '.join(out))

# Late 2025: the source has far fewer strokes over Africa from late October 2025 than in any other year (found while doing Zambia).
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 2) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 2) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 3) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3))
