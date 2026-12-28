"""Cuba: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once (wglc.py has the address).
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
mg = np.zeros(X.size, bool)
for r in BORDERS['CU']['rings']:
    mg |= Path(r).contains_points(PTS)
mg = mg.reshape(X.shape)
area = KM2[mg].sum()
d = n[:, mg].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Cuba:', int(mg.sum()), '| their area, km2:', round(area))
print('rings of the border:', len(BORDERS['CU']['rings']), '| rings with no cell centre inside (small islands, left out of the figures below):',
      sum(1 for r in BORDERS['CU']['rings'] if not Path(r).contains_points(PTS).any()))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
z = d.sum(1) == 0
print('days with no stroke in the whole country, by calendar month:', [int((z & (mo == m)).sum()) for m in range(1, 13)])
run = best = 0
for k in range(len(days)):
    run = run + 1 if z[k] else 0
    best = max(best, run)
print('longest run of days with no stroke in the whole country:', best)
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
print('strokes per km2 in each calendar month, the average over seven years:', np.round([d[mo == m].sum() / 7 / area for m in range(1, 13)], 2))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(mg, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {-X[i, j]:.3f} W, {tot[i, j]:.1f} per km2 a year')
dark = np.argsort(np.where(mg, tot, np.inf).ravel())[:5]
for k in dark:
    i, j = divmod(int(k), X.shape[1])
    print(f'darkest cells: centre {Y[i, j]:.3f} N {-X[i, j]:.3f} W, {tot[i, j]:.2f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[mg], [5, 50, 95]), 2))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, mg]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., mg], G[..., mg]
print('PART 2. 2019-2025 inside Cuba: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 2))
print('the same over the whole box read (Cuba, the sea around it and the south tip of Florida and the Bahamas), FLASHMAP:', np.round(F.sum(axis=(1, 2, 3)) / KM2.sum(), 2), '| WGLC:', np.round(G.sum(axis=(1, 2, 3)) / KM2.sum(), 2))
sea_box = ~mg
print('the same over the cells of the box outside Cuba, FLASHMAP:', np.round(F[..., sea_box].sum(axis=(1, 2)) / KM2[sea_box].sum(), 2), '| WGLC:', np.round(G[..., sea_box].sum(axis=(1, 2)) / KM2[sea_box].sum(), 2))
for y in range(7):
    print(f'{2019 + y} per km2 by month, FLASHMAP:', np.round(f[y].sum(1) / area, 2), '| WGLC:', np.round(g[y].sum(1) / area, 3))
print('WGLC share in the wet season, May to October, by year:', np.round(g[:, 4:10].sum((1, 2)) / f[:, 4:10].sum((1, 2)), 3), '| in the dry season, November to April, same calendar year:', np.round(g[:, [0, 1, 2, 3, 10, 11]].sum((1, 2)) / f[:, [0, 1, 2, 3, 10, 11]].sum((1, 2)), 3))
print('WGLC per km2 a year in the five darkest cells above:', np.round(G.sum(axis=(0, 1)).ravel()[dark] / 7 / KM2.ravel()[dark], 2))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 2))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 2))
print('share of the year in each month, FLASHMAP:', np.round(f.sum(axis=(0, 2)) / f.sum(), 3))
print('share of the year in each month, WGLC:    ', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('strokes per km2 in each calendar month, average, FLASHMAP:', np.round(f.sum(axis=(0, 2)) / 7 / area, 2))
print('strokes per km2 in each calendar month, average, WGLC:    ', np.round(g.sum(axis=(0, 2)) / 7 / area, 3))
for y in range(7):
    print(f'{2019 + y}, biggest month: FLASHMAP {int(f[y].sum(1).argmax()) + 1}, WGLC {int(g[y].sum(1).argmax()) + 1}'
          f' | share of the year in May to October (the wet season): FLASHMAP {f[y, 4:10].sum() / f[y].sum():.2f}, WGLC {g[y, 4:10].sum() / g[y].sum():.2f}')
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
bd = days[int(d.sum(1).argmax())]
print(f'the busiest day, {bd}, and the days around it:', [int(d[k].sum()) for k in range(int(d.sum(1).argmax()) - 3, int(d.sum(1).argmax()) + 4)])
print(f'its month ({bd.month}) in each year, per km2: FLASHMAP', np.round(f[:, bd.month - 1].sum(1) / area, 2), '| WGLC', np.round(g[:, bd.month - 1].sum(1) / area, 3))
# Regions by cell centre, in bands of longitude, chosen before looking at the result. Isla de la Juventud is the ring whose
# middle is near 82.9 W 21.7 N.
juv = Path(min(BORDERS['CU']['rings'], key=lambda r: abs(sum(p[0] for p in r) / len(r) + 82.9))).contains_points(PTS).reshape(X.shape)
for name, m in (('the west, west of 81.5 W (Pinar del Rio, Artemisa, Havana, Mayabeque; Isla de la Juventud left out)', (X < -81.5) & ~juv),
                ('Isla de la Juventud', juv),
                ('the centre-west, 81.5 to 79 W (Matanzas, Cienfuegos, Villa Clara, Sancti Spiritus)', (X >= -81.5) & (X < -79)),
                ('the centre-east, 79 to 77 W (Ciego de Avila, Camaguey)', (X >= -79) & (X < -77)),
                ('the east, east of 77 W (Las Tunas, Holguin, Granma, Santiago, Guantanamo)', X >= -77),
                ('the coast: cells within 30 km of a cell centre outside the border', None),
                ('the rest, further inland', False)):
    if m is None or m is False:
        out = ~mg
        nearsea = np.zeros(X.shape, bool)
        for y, x in zip(Y[out], X[out]):
            nearsea |= np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))) <= 30
        m = nearsea if m is None else ~nearsea
    m = m & mg
    by_year = G[..., m].sum(axis=(1, 2)) / F[..., m].sum(axis=(1, 2))
    print(f'{name}: {int(m.sum())} cells, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f} per km2 a year, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.2f}, share {G[..., m].sum() / F[..., m].sum():.3f}, share by year {np.round(by_year, 3)}')

sh = G.sum(axis=(0, 1))[mg] / F.sum(axis=(0, 1))[mg]
print('WGLC share by cell: percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh, [5, 25, 50, 75, 95]), 3), '| correlation of the share with longitude:', round(float(np.corrcoef(sh, X[mg])[0, 1]), 2),
      '| with latitude:', round(float(np.corrcoef(sh, Y[mg])[0, 1]), 2), '| with this grid\'s density:', round(float(np.corrcoef(sh, tot[mg])[0, 1]), 2))
# Follow-up, added after looking at a picture of the two maps side by side (not a split chosen beforehand): WGLC's share
# outside Cuba, in three parts of the box. The picture showed WGLC's share much higher north-east of Cuba than south of it.
for name, m in (('outside Cuba, north of 22 N and east of 79 W (towards the Bahamas)', ~mg & (Y > 22) & (X > -79)),
                ('outside Cuba, north of 22.5 N and west of 79 W (the Florida Straits)', ~mg & (Y > 22.5) & (X <= -79)),
                ('outside Cuba, south of 21 N (the Caribbean)', ~mg & (Y < 21))):
    print(f'FOLLOW-UP. {name}: {int(m.sum())} cells, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f} per km2 a year, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.2f}, share {G[..., m].sum() / F[..., m].sum():.3f}, share by year {np.round(G[..., m].sum(axis=(1, 2)) / F[..., m].sum(axis=(1, 2)), 3)}')
# Late 2025: the source has far fewer strokes over Africa and Europe from about 21 October 2025 than in any other year (found while doing Zambia).
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 2) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 2) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 3) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3))
for y in range(2019, 2026):
    a = [k for k, x in enumerate(days) if x.year == y and ((x.month == 10 and x.day >= 21) or (x.month == 11 and x.day <= 10))]
    b = [k for k, x in enumerate(days) if x.year == y and x.month == 10 and x.day <= 20]
    print(f'{y}: strokes a day in Cuba, 1 to 20 October {d[b].sum() / len(b):.0f}, 21 October to 10 November {d[a].sum() / len(a):.0f}')
