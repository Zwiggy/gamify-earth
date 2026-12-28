"""Kazakhstan: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, days with no stroke by calendar month, years, months, the busiest and darkest cells.
Part 2 puts WGLC on the same 0.25 degree cells (three by three WGLC cells make one) and compares 2019-2025 by year, by calendar
month and by region, and looks for a part of the country that one network sees less than the other: by band of longitude and
latitude, and band by band over the years (as countries/MN did for Mongolia, where the two networks disagreed on the
east-west slope). Part 3 is the end of 2025, when the source looks short of strokes over Africa and Europe.
Areas: a 0.25 degree cell is 111.19 km x 0.25 north-south (about 28 km) and that times the cosine of its latitude east-west
(16 to 21 km over Kazakhstan)."""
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
kz = np.zeros(X.size, bool)
for r in BORDERS['KZ']['rings']:
    kz |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
kz = kz.reshape(X.shape)
area = KM2[kz].sum()
d = n[:, kz].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Kazakhstan:', int(kz.sum()), '| their area, km2:', round(area),
      '| east-west size of a cell, km, at the south and north edge of the country:', round(111.19 * .25 * np.cos(np.radians(40.6)), 1), round(111.19 * .25 * np.cos(np.radians(55.4)), 1))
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
for k in np.argsort(np.where(kz, tot, -1).ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.2f} per km2 a year')
for k in np.argsort(np.where(kz, tot, 1e9).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'darkest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.3f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[kz], [5, 50, 95]), 3))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, kz]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
assert abs(lat[0] - S[0] - 1 / 24) < 1e-6 and abs(lon[0] - W[0] - 1 / 24) < 1e-6   # three by three WGLC cells make one cell here
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., kz], G[..., kz]
print('PART 2. 2019-2025 inside Kazakhstan: FLASHMAP', round(f.sum() / 7 / area, 3), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 4), '| share', round(g.sum() / f.sum(), 3))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 3), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 4))
print('correlation of the seven yearly totals, FLASHMAP against WGLC:', round(float(np.corrcoef(f.sum(axis=(1, 2)), g.sum(axis=(1, 2)))[0, 1]), 2))
print('per km2 by year over the whole box read (Kazakhstan, part of the Caspian and parts of its neighbours), FLASHMAP:', np.round(F.sum(axis=(1, 2, 3)) / KM2.sum(), 3), '| WGLC:', np.round(G.sum(axis=(1, 2, 3)) / KM2.sum(), 4))
for y in range(7):
    print(f'{2019 + y} per km2, April to September, FLASHMAP:', np.round(f[y, 3:9].sum(1) / area, 3), '| WGLC:', np.round(g[y, 3:9].sum(1) / area, 4))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 3))
fm = f.sum(axis=(0, 2))
print('the same by calendar month (- where FLASHMAP has none):', [f'{v:.3f}' if c else '-' for v, c in zip(g.sum(axis=(0, 2)) / np.where(fm, fm, 1), fm)])
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
# Regions by cell centre, in this order; a cell goes to the first that fits. They follow the land roughly, not the provinces.
REG = [('the west, Caspian lowland and Ural (west of 58 E)', X < 58),
       ('the north, steppe (58 E and east, 50 N and north)', Y >= 50),
       ('the south, deserts and the Syr Darya (58-75 E, south of 46 N)', (X < 75) & (Y < 46)),
       ('the centre, Kazakh uplands and Betpak-Dala (58-75 E, 46-50 N)', X < 75),
       ('the east and south-east, Balkhash, Zhetysu, Altai (75 E and east, south of 50 N)', np.ones(X.shape, bool))]
left = kz.copy()
for name, m in REG:
    m = m & left
    left &= ~m
    a = KM2[m].sum()
    fr, gr = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fr.sum() / 7 / a:.3f} per km2 a year, WGLC {gr.sum() / 7 / a:.4f}, share {gr.sum() / fr.sum():.3f}')
    print(f'   share by year {np.round(gr.sum(1) / fr.sum(1), 3)} | FLASHMAP per km2 by year {np.round(fr.sum(1) / a, 3)} | WGLC {np.round(gr.sum(1) / a, 4)}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fr.ravel(), gr.ravel())[0, 1]:.2f}')
print('cells left over:', int(left.sum()))
print('by band of longitude, 3 degrees wide (west edge: cells, FLASHMAP per km2 a year, WGLC, share):')
for x0 in range(46, 88, 3):
    m = kz & (X >= x0) & (X < x0 + 3)
    if m.any():
        print(f'   {x0} E: {int(m.sum())} {F[..., m].sum() / 7 / KM2[m].sum():.3f} {G[..., m].sum() / 7 / KM2[m].sum():.4f} {G[..., m].sum() / F[..., m].sum():.3f}')
print('by band of latitude, 1 degree wide (south edge: cells, FLASHMAP, WGLC, share):')
for y0 in range(40, 56):
    m = kz & (Y >= y0) & (Y < y0 + 1)
    if m.any():
        print(f'   {y0} N: {int(m.sum())} {F[..., m].sum() / 7 / KM2[m].sum():.3f} {G[..., m].sum() / 7 / KM2[m].sum():.4f} {G[..., m].sum() / F[..., m].sum():.3f}')
# The same bands, year by year: does the share drift, and does it drift differently in different parts of the country?
BANDS = [('46-56 E', (X >= 46) & (X < 56)), ('56-66 E', (X >= 56) & (X < 66)), ('66-76 E', (X >= 66) & (X < 76)), ('76-88 E', X >= 76)]
LATS = [('40-46 N', Y < 46), ('46-50 N', (Y >= 46) & (Y < 50)), ('50-56 N', Y >= 50)]
for lab, bands in (('longitude', BANDS), ('latitude', LATS)):
    print(f'share by year, by band of {lab}:')
    for name, m in bands:
        m = m & kz
        print(f'   {name}: {int(m.sum())} cells, share {np.round(G[..., m].sum(axis=(1, 2)) / F[..., m].sum(axis=(1, 2)), 3)}'
              f' | FLASHMAP per km2 {np.round(F[..., m].sum(axis=(1, 2)) / KM2[m].sum(), 3)} | WGLC {np.round(G[..., m].sum(axis=(1, 2)) / KM2[m].sum(), 4)}')
e, w_ = kz & (X >= 76), kz & (X < 56)
print('east (76 E and east) over west (west of 56 E), strokes per km2, by year. FLASHMAP:',
      np.round((F[..., e].sum(axis=(1, 2)) / KM2[e].sum()) / (F[..., w_].sum(axis=(1, 2)) / KM2[w_].sum()), 2),
      '| WGLC:', np.round((G[..., e].sum(axis=(1, 2)) / KM2[e].sum()) / (G[..., w_].sum(axis=(1, 2)) / KM2[w_].sum()), 2),
      '| seven years: FLASHMAP', round(float((F[..., e].sum() / KM2[e].sum()) / (F[..., w_].sum() / KM2[w_].sum())), 2),
      'WGLC', round(float((G[..., e].sum() / KM2[e].sum()) / (G[..., w_].sum() / KM2[w_].sum())), 2))
nn, ss = kz & (Y >= 50), kz & (Y < 46)
print('north (50 N and north) over south (south of 46 N), strokes per km2, by year. FLASHMAP:',
      np.round((F[..., nn].sum(axis=(1, 2)) / KM2[nn].sum()) / (F[..., ss].sum(axis=(1, 2)) / KM2[ss].sum()), 2),
      '| WGLC:', np.round((G[..., nn].sum(axis=(1, 2)) / KM2[nn].sum()) / (G[..., ss].sum(axis=(1, 2)) / KM2[ss].sum()), 2))
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
big = kz & (F.sum(axis=(0, 1)) >= 100)
print('WGLC share by cell (cells with 100 strokes or more in FLASHMAP): percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[big], [5, 25, 50, 75, 95]), 3),
      '| correlation with longitude:', round(float(np.corrcoef(sh[big], X[big])[0, 1]), 2), '| with latitude:', round(float(np.corrcoef(sh[big], Y[big])[0, 1]), 2),
      '| with FLASHMAP density:', round(float(np.corrcoef(sh[big], tot[big])[0, 1]), 2))
# A dark block with straight edges shows on the map in the south-east, in the Ili valley east of the Kapchagay reservoir. Is it in both networks?
blk = kz & (X >= 78) & (X < 80.75) & (Y >= 43.5) & (Y < 44.25)
ring = kz & (X >= 77) & (X < 81.75) & (Y >= 43) & (Y < 45.25) & ~blk
for name, m in (('dark block, 78-80.75 E, 43.5-44.25 N', blk), ('the cells around it in Kazakhstan, 77-81.75 E, 43-45.25 N', ring)):
    print(f'{name}: {int(m.sum())} cells, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.3f} per km2 a year, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.4f}'
          f' | FLASHMAP by year {np.round(F[..., m].sum(axis=(1, 2)) / KM2[m].sum(), 3)} | WGLC by year {np.round(G[..., m].sum(axis=(1, 2)) / KM2[m].sum(), 4)}')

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
