"""Laos: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, years, months, the busiest cells. Part 2 puts WGLC on the same 0.25 degree cells
(three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by region, and looks for a share of
WGLC that changes across the country or over the years: a sign that one network sees a region worse."""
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
la = np.zeros(X.size, bool)
for r in BORDERS['LA']['rings']:
    la |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
la = la.reshape(X.shape)
area = KM2[la].sum()
d = n[:, la].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Laos:', int(la.sum()), '| their area, km2:', round(area))
# Laos is long and thin. Is any part of it left without a cell? Points every 0.01 degree inside the border: in how many does the
# cell around the point have its centre outside the country (so the point is not counted), and how far is the worst such
# point from the centre of a counted cell? Done for these 0.25 degree cells and for the project's 0.1 degree grid.
rings = [Path(r) for r in BORDERS['LA']['rings']]
def inl(p):
    return np.any([r.contains_points(p) for r in rings], axis=0)
px, py_ = np.meshgrid(np.arange(BOX[0], BOX[2], .01) + .005, np.arange(BOX[1], BOX[3], .01) + .005)
P = np.c_[px.ravel(), py_.ravel()]
P = P[inl(P)]
for c in (.25, .1):
    C = np.floor(P / c + 1e-9) * c + c / 2
    ok = inl(C)
    kept = np.unique(np.round(C[ok], 4), axis=0)
    far = max(np.abs(b[:, None, :] - kept[None]).max(2).min(1).max() for b in np.array_split(P[~ok], max(1, (~ok).sum() // 4000)))
    print(f'{c} degree cells: share of the country outside every counted cell {1 - ok.mean():.3f} | farthest such point from a counted cell centre: {far / c:.2f} cells')
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(la, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[la], [5, 50, 95]), 2))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, la]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., la], G[..., la]
print('PART 2. 2019-2025 inside Laos: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 2))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 2))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
# Regions by cell centre, drawn simply with lines of latitude and longitude:
#   the north: north of 19 N (the mountains, Luang Prabang, Phongsaly to Xiengkhouang and Houaphanh)
#   the centre: 17.5 to 19 N, west of 104 E (the Vientiane plain and southern Xayaboury)
#   the panhandle: 15.5 to 19 N and not in the centre (Bolikhamxay, Khammouane, Savannakhet, along the Annamite range)
#   the south: south of 15.5 N (Champasak, the Bolaven plateau, Sekong, Attapeu)
REG = (('the north, north of 19 N', Y > 19), ('the centre, 17.5-19 N, west of 104 E', (Y > 17.5) & (Y <= 19) & (X < 104)),
       ('the panhandle, 15.5-19 N, the rest', (Y > 15.5) & (Y <= 19) & ~((Y > 17.5) & (X < 104))), ('the south, south of 15.5 N', Y <= 15.5))
for name, m in REG:
    m = m & la
    print(f'{name}: {int(m.sum())} cells, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f} per km2 a year, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.2f}, share {G[..., m].sum() / F[..., m].sum():.3f}')
print('WGLC share by year (2019-2025), per region:')
for name, m in REG:
    m = m & la
    print(f'  {name}:', np.round(G[..., m].sum(axis=(1, 2)) / F[..., m].sum(axis=(1, 2)), 3))
print('FLASHMAP per km2 by year, per region:')
for name, m in REG:
    m = m & la
    print(f'  {name}:', np.round(F[..., m].sum(axis=(1, 2)) / KM2[m].sum(), 2), '| WGLC:', np.round(G[..., m].sum(axis=(1, 2)) / KM2[m].sum(), 2))
print('WGLC share by band of one degree of latitude (cells inside Laos):')
for y0 in range(13, 23):
    m = la & (Y > y0) & (Y < y0 + 1)
    if m.any():
        print(f'  {y0}-{y0 + 1} N: {int(m.sum())} cells, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f}, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.2f}, share {G[..., m].sum() / F[..., m].sum():.3f}')
print('WGLC share by band of one degree of longitude (cells inside Laos):')
for x0 in range(100, 108):
    m = la & (X > x0) & (X < x0 + 1)
    if m.any():
        print(f'  {x0}-{x0 + 1} E: {int(m.sum())} cells, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f}, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.2f}, share {G[..., m].sum() / F[..., m].sum():.3f}')
# The south against the north, year by year, in each network: if one network's ratio drifts and the other's does not, that
# network has changed how well it sees one of the two.
nm, sm = (Y > 19) & la, (Y <= 15.5) & la
print('the south over the north, strokes per km2, by year: FLASHMAP', np.round((F[..., sm].sum(axis=(1, 2)) / KM2[sm].sum()) / (F[..., nm].sum(axis=(1, 2)) / KM2[nm].sum()), 2),
      '| WGLC', np.round((G[..., sm].sum(axis=(1, 2)) / KM2[sm].sum()) / (G[..., nm].sum(axis=(1, 2)) / KM2[nm].sum()), 2))
