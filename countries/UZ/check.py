"""Uzbekistan: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, days with no stroke by calendar month, years, months, the busiest and darkest cells.
Part 2 puts WGLC on the same 0.25 degree cells (three by three WGLC cells make one) and compares 2019-2025 by year, by calendar
month and by region, and looks for a part of the country that one network sees less than the other: by band of longitude and
latitude, and band by band over the years (as countries/MN did for Mongolia and countries/KZ for Kazakhstan, where the two networks disagreed on
the east-west slope). Part 3 is the end of 2025, when the source looks short of strokes over Africa and Europe.
Areas: a 0.25 degree cell is 111.19 km x 0.25 north-south (about 28 km) and that times the cosine of its latitude east-west
(19 to 22 km over Uzbekistan)."""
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
uz = np.zeros(X.size, bool)
for r in BORDERS['UZ']['rings']:
    uz |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
uz = uz.reshape(X.shape)
area = KM2[uz].sum()
d = n[:, uz].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Uzbekistan:', int(uz.sum()), '| their area, km2:', round(area),
      '| east-west size of a cell, km, at the south and north edge of the country:', round(111.19 * .25 * np.cos(np.radians(37.2)), 1), round(111.19 * .25 * np.cos(np.radians(45.6)), 1))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
mo = np.array([x.month for x in days]); yr = np.array([x.year for x in days])
nil = d.sum(1) == 0
print('days with no stroke in the whole country:', int(nil.sum()), '| by calendar month:', [int((nil & (mo == m)).sum()) for m in range(1, 13)])
print('days with any stroke, by calendar month, out of all days of that month:', [f'{int((~nil & (mo == m)).sum())}/{int((mo == m).sum())}' for m in range(1, 13)])
print('days with no stroke, by year:', {int(y): int((nil & (yr == y)).sum()) for y in range(2019, 2026)})
print('fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 3))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 3) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
for k in np.argsort(np.where(uz, tot, -1).ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.2f} per km2 a year')
for k in np.argsort(np.where(uz, tot, 1e9).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'darkest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.3f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[uz], [5, 50, 95]), 3))
# A dry country: few strokes, carried by few storms. How lumpy is that?
dd = np.sort(d.sum(1))[::-1]
print('share of all strokes on the 10 busiest days:', round(float(dd[:10].sum() / dd.sum()), 3), '| on the busiest day:', round(float(dd[0] / dd.sum()), 3),
      '| the fewest days that hold half of all strokes:', int(np.searchsorted(np.cumsum(dd), dd.sum() / 2) + 1), 'of', len(days))
cd_ = (d > 0).sum(0)
print('days with any stroke in a cell, in seven years: percentiles 5, 50, 95:', np.percentile(cd_, [5, 50, 95]).astype(int).tolist(),
      '| strokes in a cell in one year: median', int(np.median(np.array([d[yr == y].sum(0) for y in range(2019, 2026)]))),
      '| cell-years with no stroke:', int((np.array([d[yr == y].sum(0) for y in range(2019, 2026)]) == 0).sum()), 'of', 7 * int(uz.sum()))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, uz]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
assert abs(lat[0] - S[0] - 1 / 24) < 1e-6 and abs(lon[0] - W[0] - 1 / 24) < 1e-6   # three by three WGLC cells make one cell here
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., uz], G[..., uz]
print('PART 2. 2019-2025 inside Uzbekistan: FLASHMAP', round(f.sum() / 7 / area, 3), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 4), '| share', round(g.sum() / f.sum(), 3))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 3), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 4))
print('correlation of the seven yearly totals, FLASHMAP against WGLC:', round(float(np.corrcoef(f.sum(axis=(1, 2)), g.sum(axis=(1, 2)))[0, 1]), 2))
print('per km2 by year over the whole box read (Uzbekistan and parts of its neighbours), FLASHMAP:', np.round(F.sum(axis=(1, 2, 3)) / KM2.sum(), 3), '| WGLC:', np.round(G.sum(axis=(1, 2, 3)) / KM2.sum(), 4))
for y in range(7):
    print(f'{2019 + y} per km2, April to September, FLASHMAP:', np.round(f[y, 3:9].sum(1) / area, 3), '| WGLC:', np.round(g[y, 3:9].sum(1) / area, 4))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 3))
fm = f.sum(axis=(0, 2))
print('the same by calendar month (- where FLASHMAP has none):', [f'{v:.3f}' if c else '-' for v, c in zip(g.sum(axis=(0, 2)) / np.where(fm, fm, 1), fm)])
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
# Regions by cell centre, in this order; a cell goes to the first that fits. They follow the land roughly, not the provinces.
REG = [('the west, Ustyurt plateau and the dry Aral Sea floor (west of 60 E)', X < 60),
       ('the Kyzylkum and the lower Amu Darya (60-65 E)', X < 65),
       ('the middle, Bukhara, Navoi, Samarkand, Jizzakh (65-69 E, 39 N and north)', (X < 69) & (Y >= 39)),
       ('the south, Kashkadarya and Surkhandarya (65 E and east, south of 39 N)', Y < 39),
       ('the east, Tashkent, Fergana valley and the mountains (69 E and east, 39 N and north)', np.ones(X.shape, bool))]
left = uz.copy()
for name, m in REG:
    m = m & left
    left &= ~m
    a = KM2[m].sum()
    fr, gr = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fr.sum() / 7 / a:.3f} per km2 a year, WGLC {gr.sum() / 7 / a:.4f}, share {gr.sum() / fr.sum():.3f}')
    print(f'   share by year {np.round(gr.sum(1) / fr.sum(1), 3)} | FLASHMAP per km2 by year {np.round(fr.sum(1) / a, 3)} | WGLC {np.round(gr.sum(1) / a, 4)}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fr.ravel(), gr.ravel())[0, 1]:.2f}')
print('cells left over:', int(left.sum()))
print('by band of longitude, 2 degrees wide (west edge: cells, FLASHMAP per km2 a year, WGLC, share):')
for x0 in range(55, 74, 2):
    m = uz & (X >= x0) & (X < x0 + 2)
    if m.any():
        print(f'   {x0} E: {int(m.sum())} {F[..., m].sum() / 7 / KM2[m].sum():.3f} {G[..., m].sum() / 7 / KM2[m].sum():.4f} {G[..., m].sum() / F[..., m].sum():.3f}')
print('by band of latitude, 1 degree wide (south edge: cells, FLASHMAP, WGLC, share):')
for y0 in range(37, 46):
    m = uz & (Y >= y0) & (Y < y0 + 1)
    if m.any():
        print(f'   {y0} N: {int(m.sum())} {F[..., m].sum() / 7 / KM2[m].sum():.3f} {G[..., m].sum() / 7 / KM2[m].sum():.4f} {G[..., m].sum() / F[..., m].sum():.3f}')
# The same bands, year by year: does the share drift, and does it drift differently in different parts of the country?
BANDS = [('56-61 E', X < 61), ('61-66 E', (X >= 61) & (X < 66)), ('66-69 E', (X >= 66) & (X < 69)), ('69-74 E', X >= 69)]
LATS = [('37-40 N', Y < 40), ('40-42 N', (Y >= 40) & (Y < 42)), ('42-46 N', Y >= 42)]
for lab, bands in (('longitude', BANDS), ('latitude', LATS)):
    print(f'share by year, by band of {lab}:')
    for name, m in bands:
        m = m & uz
        print(f'   {name}: {int(m.sum())} cells, share {np.round(G[..., m].sum(axis=(1, 2)) / F[..., m].sum(axis=(1, 2)), 3)}'
              f' | FLASHMAP per km2 {np.round(F[..., m].sum(axis=(1, 2)) / KM2[m].sum(), 3)} | WGLC {np.round(G[..., m].sum(axis=(1, 2)) / KM2[m].sum(), 4)}')
e, w_ = uz & (X >= 69), uz & (X < 61)
print('east (69 E and east) over west (west of 61 E), strokes per km2, by year. FLASHMAP:',
      np.round((F[..., e].sum(axis=(1, 2)) / KM2[e].sum()) / (F[..., w_].sum(axis=(1, 2)) / KM2[w_].sum()), 2),
      '| WGLC:', np.round((G[..., e].sum(axis=(1, 2)) / KM2[e].sum()) / (G[..., w_].sum(axis=(1, 2)) / KM2[w_].sum()), 2),
      '| seven years: FLASHMAP', round(float((F[..., e].sum() / KM2[e].sum()) / (F[..., w_].sum() / KM2[w_].sum())), 2),
      'WGLC', round(float((G[..., e].sum() / KM2[e].sum()) / (G[..., w_].sum() / KM2[w_].sum())), 2))
nn, ss = uz & (Y >= 42), uz & (Y < 40)
print('north (42 N and north) over south (south of 40 N), strokes per km2, by year. FLASHMAP:',
      np.round((F[..., nn].sum(axis=(1, 2)) / KM2[nn].sum()) / (F[..., ss].sum(axis=(1, 2)) / KM2[ss].sum()), 2),
      '| WGLC:', np.round((G[..., nn].sum(axis=(1, 2)) / KM2[nn].sum()) / (G[..., ss].sum(axis=(1, 2)) / KM2[ss].sum()), 2))
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
big = uz & (F.sum(axis=(0, 1)) >= 100)
print('WGLC share by cell (cells with 100 strokes or more in FLASHMAP): percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[big], [5, 25, 50, 75, 95]), 3),
      '| correlation with longitude:', round(float(np.corrcoef(sh[big], X[big])[0, 1]), 2), '| with latitude:', round(float(np.corrcoef(sh[big], Y[big])[0, 1]), 2),
      '| with FLASHMAP density:', round(float(np.corrcoef(sh[big], tot[big])[0, 1]), 2))
print('the busiest day, 27 March 2024, in its month: FLASHMAP March 2024', round(float(f[5, 2].sum() / area), 4), 'per km2, Marches of other years',
      np.round(f[:, 2].sum(1) / area, 4), '| WGLC March 2024', round(float(g[5, 2].sum() / area), 5), ', all Marches', np.round(g[:, 2].sum(1) / area, 5))
# Two dark patches on the map: are they in both networks? (test.py looks at the Aral Sea itself.)
for name, m, r in (('far south, Amu Darya valley by Termez (south of 37.75 N)', uz & (Y < 37.75), uz & (Y >= 37.75) & (Y < 38.75) & (X >= 66) & (X < 68.5)),
                   ('north-west, the western basin of the South Aral Sea and its shores (44-45 N, 58.5-60 E)', uz & (Y >= 44) & (Y < 45) & (X >= 58.5) & (X < 60),
                    uz & (Y >= 43) & (Y < 46) & (X < 61) & ~((Y >= 44) & (Y < 45) & (X >= 58.5) & (X < 60)))):
    print(f'dark patch, {name}: {int(m.sum())} cells, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.3f}, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.4f} per km2 a year'
          f' | the {int(r.sum())} cells around it in Uzbekistan: FLASHMAP {F[..., r].sum() / 7 / KM2[r].sum():.3f}, WGLC {G[..., r].sum() / 7 / KM2[r].sum():.4f}')
print('PART 3. The end of 2025.')
for y in range(7):
    print(f'{2019 + y}: per km2 in November, December, FLASHMAP {f[y, 10].sum() / area:.4f} {f[y, 11].sum() / area:.4f}'
          f' | WGLC {g[y, 10].sum() / area:.5f} {g[y, 11].sum() / area:.5f}'
          f' | WGLC share of FLASHMAP in the two months {g[y, 10:].sum() / max(f[y, 10:].sum(), 1):.3f} | September, October FLASHMAP {f[y, 8].sum() / area:.4f} {f[y, 9].sum() / area:.4f}')
print('share of the seven-year total in November and December 2025:', round(float(f[6, 10:].sum() / f.sum()), 5), '| in all fourteen Novembers and Decembers:', round(float(f[:, 10:].sum() / f.sum()), 5))
oct_days = [k for k, x in enumerate(days) if x.month == 10]
for y in range(2019, 2026):
    a = sum(d[k].sum() for k in oct_days if days[k].year == y and days[k].day <= 20)
    b = sum(d[k].sum() for k in oct_days if days[k].year == y and days[k].day > 20)
    print(f'{y} October, strokes on days 1-20 and 21-31:', int(a), int(b))
