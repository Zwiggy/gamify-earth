"""Somalia: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Somalia's border in this project leaves out Somaliland in the north-west, so everything here is Somalia without Somaliland.
Somaliland's cells are in no country's border; somaliland.py gives a rough outline so they are not taken for sea.
Part 1 looks at the grid alone: days, years, months, the busiest cells. Part 2 puts WGLC on the same 0.25 degree cells
(three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by region. Part 3 looks at the
end of 2025, when the source seems short of strokes over Africa."""
import os, sys
import numpy as np
np.seterr(invalid='ignore', divide='ignore')
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import BOX, read
import somaliland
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


so = inside(BORDERS['SO']['rings'])
anyc = np.any([inside(b['rings']) for c, b in BORDERS.items() if c != 'XS'], axis=0)
sl = inside([somaliland.ring()]) & ~anyc
sea = ~anyc & ~sl                                            # cells whose centre is in no country and not in Somaliland
area = KM2[so].sum()
d = n[:, so].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Somalia\'s border:', int(so.sum()), '| their area, km2:', round(area), '| cells in the box read inside Somaliland\'s rough outline:', int(sl.sum()), round(KM2[sl].sum()), 'km2')
over = so & np.any([inside(b['rings']) for c, b in BORDERS.items() if c not in ('SO', 'XS')], axis=0)
print('cells inside Somalia\'s border that are also inside another country\'s border:', int(over.sum()))
cs = so.sum(1)
print('cells per row of quarter degrees, from south to north:', [int(x) for x in cs[cs > 0]])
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
tot = n.sum(0) / 7 / KM2
for k in np.argsort(np.where(so, tot, 0).ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.2f} per km2 a year')
for k in np.argsort(np.where(so, tot, 1e9).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'darkest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.3f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[so], [5, 50, 95]), 2))
# Dry country, small counts: how many strokes does a cell get?
cell7 = n.sum(0)[so]
print('strokes per cell in seven years: percentiles 5, 50, 95:', np.round(np.percentile(cell7, [5, 50, 95])), '| fewest:', int(cell7.min()))
cy = np.array([n[yr == y].sum(0)[so] for y in range(2019, 2026)])
print('strokes per cell in one year: median', float(np.median(cy)), '| share of cell-years with fewer than 10 strokes:', round(float((cy < 10).mean()), 3), '| with none:', round(float((cy == 0).mean()), 3))
cd = (d > 0).sum(0)
print('days with a stroke per cell in seven years: percentiles 5, 50, 95:', np.round(np.percentile(cd, [5, 50, 95])))
top = np.sort(d.sum(1))[::-1]
print('share of the seven years\' strokes on the busiest 1 % of days (26):', round(float(top[:26].sum() / d.sum()), 3), '| on the busiest 10 %:', round(float(top[:256].sum() / d.sum()), 3))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, so]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))
# Year against the other six together, so that a year is not compared partly with itself.
print('correlation of each year\'s map with the other six years:', np.round([np.corrcoef(by[k], by.sum(0) - by[k])[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
assert abs(lat[0] - S[0] - 1 / 24) < 1e-6 and abs(lon[0] - W[0] - 1 / 24) < 1e-6   # three by three WGLC cells make one cell here
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., so], G[..., so]
print('PART 2. 2019-2025 inside Somalia\'s border: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 3), '| share', round(float(g.sum() / f.sum()), 3))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 3))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 3))
print('January to October only, per km2 by year, FLASHMAP:', np.round(f[:, :10].sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g[:, :10].sum(axis=(1, 2)) / area, 3),
      '| share:', np.round(g[:, :10].sum(axis=(1, 2)) / f[:, :10].sum(axis=(1, 2)), 3))
print('the whole box read (Somalia, Somaliland, parts of Ethiopia and Kenya, and the sea), per km2 by year, FLASHMAP:', np.round(F.sum(axis=(1, 2, 3)) / KM2.sum(), 2),
      '| WGLC:', np.round(G.sum(axis=(1, 2, 3)) / KM2.sum(), 3))
print('the sea in the box, per km2 by year, FLASHMAP:', np.round(F[..., sea].sum(axis=(1, 2)) / KM2[sea].sum(), 3), '| WGLC:', np.round(G[..., sea].sum(axis=(1, 2)) / KM2[sea].sum(), 4),
      '| share:', np.round(G[..., sea].sum(axis=(1, 2)) / F[..., sea].sum(axis=(1, 2)), 3))
print('the share by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 3))
print('share of the year in each month, FLASHMAP:', np.round(f.sum(axis=(0, 2)) / f.sum(), 3))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
gt = G.sum(axis=(0, 1)) / 7 / KM2
for k in np.argsort(np.where(so, gt, 1e9).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'quietest cells in WGLC: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, WGLC {gt[i, j]:.4f}, FLASHMAP {tot[i, j]:.3f} per km2 a year')
for k in np.argsort(np.where(so, gt, 0).ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells in WGLC: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, WGLC {gt[i, j]:.3f}, FLASHMAP {tot[i, j]:.2f} per km2 a year')

# Regions by cell centre, in this order; a cell goes to the first that fits. Chosen after the map was looked at, before any
# figure below was seen. The coast is the land within 100 km of a sea cell's centre. The rest is split by hand with straight
# lines of latitude into rough areas, not regions of the government: the south (the Juba and Shabelle valleys and the land
# between them), the centre, and the north-east (Puntland's part of the map).
dist = np.full(X.shape, 1e9)                                   # km from each cell centre to the nearest sea cell centre
for y, x in zip(Y[sea], X[sea]):
    dist = np.minimum(dist, np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))))
REG = [('the coast, land within 100 km of the sea', dist <= 100),
       ('the south, south of 4.5 N (the Juba and Shabelle valleys)', Y < 4.5),
       ('the centre, 4.5 N to 8 N', Y < 8),
       ('the north-east, north of 8 N', np.ones(X.shape, bool))]
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
left = so.copy()
RM = {}
for name, r in REG:
    m = r & left
    left &= ~m
    RM[name] = m
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / a:.2f} per km2 a year, WGLC {gm.sum() / 7 / a:.3f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fm.ravel(), gm.ravel())[0, 1]:.2f}')
    print(f'   share of the year in each month, FLASHMAP {np.round(fm.sum(0) / fm.sum(), 3)} | WGLC {np.round(gm.sum(0) / gm.sum(), 3)}')
print('cells left over:', int(left.sum()))
print('WGLC share by cell: percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[so], [5, 25, 50, 75, 95]), 3))
for lab, ks in (('lowest', np.argsort(np.where(so, sh, 9).ravel())[:5]), ('highest', np.argsort(np.where(so, sh, -9).ravel())[::-1][:5])):
    print(f'cells where WGLC\'s share is {lab}:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(sh[i, j]), 3), int(F.sum(axis=(0, 1))[i, j])) for i, j in [divmod(int(k), X.shape[1]) for k in ks]], '(last number: FLASHMAP strokes in seven years)')
print('correlation of WGLC share with FLASHMAP density over the cells:', round(float(np.corrcoef(sh[so], tot[so])[0, 1]), 2),
      '| with latitude:', round(float(np.corrcoef(sh[so], Y[so])[0, 1]), 2), '| with longitude:', round(float(np.corrcoef(sh[so], X[so])[0, 1]), 2),
      '| with distance from the sea:', round(float(np.corrcoef(sh[so], dist[so])[0, 1]), 2))
# Across the country, band by band of latitude and by distance from the sea: does the share drift?
for y0 in range(-2, 12):
    m = so & (Y > y0) & (Y < y0 + 1)
    if m.any():
        print(f'{y0} to {y0 + 1} N: {int(m.sum())} cells | FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f}, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.3f}, share {G[..., m].sum() / F[..., m].sum():.3f}')
for lo, hi in ((0, 50), (50, 100), (100, 200), (200, 300), (300, 500)):
    m = so & (dist > lo) & (dist <= hi)
    if m.any():
        fm, gm = F[..., m].sum(2), G[..., m].sum(2)
        print(f'{lo}-{hi} km from the sea: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / KM2[m].sum():.2f}, WGLC {gm.sum() / 7 / KM2[m].sum():.3f}, share {gm.sum() / fm.sum():.3f} | share by year {np.round(gm.sum(1) / fm.sum(1), 3)}')
# The western edge of the north-east is the straight line at 48.94 E. The 0.25 degree cells just west of it (centre 48.875 E)
# have their centre in Somaliland, so they are not counted above, but grid.py shares a tenth of each into the 0.1 degree
# cells from 48.9 to 49.0 E, which are inside the border. Those source cells against Somalia's cells just east of the line.
for x in (48.875, 49.125):
    m = (abs(X - x) < .01) & (Y > 9.5) & (Y < 11.3)
    print(f'quarter-degree cells with centre {x} E, 9.5 to 11.3 N: {int(m.sum())}, inside Somalia\'s border {int((m & so).sum())}, in Somaliland\'s outline {int((m & sl).sum())} | FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f} per km2 a year, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.3f}')
# The bright cells of the far north-east: what does WGLC see there?
ne = so & (Y > 10.5) & (X > 49.5)
print(f'the far north-east, north of 10.5 N and east of 49.5 E: {int(ne.sum())} cells | FLASHMAP {F[..., ne].sum() / 7 / KM2[ne].sum():.2f}, WGLC {G[..., ne].sum() / 7 / KM2[ne].sum():.3f}, share {G[..., ne].sum() / F[..., ne].sum():.3f}')
for k in np.argsort(np.where(so, tot, 0).ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells here, in WGLC: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, FLASHMAP {tot[i, j]:.2f}, WGLC {gt[i, j]:.3f} per km2 a year | WGLC\'s rank among the country\'s {int(so.sum())} cells: {int((gt[so] > gt[i, j]).sum()) + 1}')
gy = np.array([G[y].sum(0)[so] for y in range(7)])
print('WGLC strokes per cell in one year: median', float(np.median(gy)), '| share of cell-years with fewer than 10:', round(float((gy < 10).mean()), 3), '| with none:', round(float((gy == 0).mean()), 3))
print('correlation of each year\'s WGLC map with WGLC\'s other six years:', np.round([np.corrcoef(gy[k], gy.sum(0) - gy[k])[0, 1] for k in range(7)], 2))

# Late 2025: the source has far fewer strokes over Africa and Europe from about 21 October 2025 than in any other year.
print('PART 3. LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 3) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 4) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 4) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('that share divided by WGLC\'s share of this grid over the whole of the same year (above 1: WGLC relatively higher in the two months):',
      [round(float(x), 2) for x in (g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))) / (g.sum((1, 2)) / f.sum((1, 2)))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3),
      '| the same for WGLC:', round(float(g[6, 10:].sum() / g.sum()), 3))
print('November and December of each year as a share of all seven years, this grid:', [round(float(x), 3) for x in f[:, 10:].sum((1, 2)) / f.sum()],
      '| WGLC:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / g.sum()])
print('October by year, this grid:', [round(float(x), 3) for x in f[:, 9].sum(1) / area], '| WGLC:', [round(float(x), 4) for x in g[:, 9].sum(1) / area])
oct25 = [k for k, x in enumerate(days) if x.year == 2025 and x.month == 10]
print('October 2025 inside Somalia, days 1-20 and 21-31, strokes per day:', round(float(d[oct25[:20]].sum() / 20)), round(float(d[oct25[20:]].sum() / 11)))
for y in range(2019, 2025):
    o = [k for k, x in enumerate(days) if x.year == y and x.month == 10]
    print(f'October {y}, the same:', round(float(d[o[:20]].sum() / 20)), round(float(d[o[20:]].sum() / 11)))
# Somalia has two rainy seasons, the Gu (April to June) and the Deyr (October to December), so November is in a main season.
for name, m in RM.items():
    a = KM2[m].sum()
    print(f'{name}: November and December per km2 by year, FLASHMAP {[round(float(x), 3) for x in F[:, 10:][..., m].sum((1, 2)) / a]}'
          f' | WGLC {[round(float(x), 4) for x in G[:, 10:][..., m].sum((1, 2)) / a]} | share {[round(float(x), 3) for x in G[:, 10:][..., m].sum((1, 2)) / F[:, 10:][..., m].sum((1, 2))]}')
