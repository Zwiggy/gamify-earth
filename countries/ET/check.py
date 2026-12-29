"""Ethiopia: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, years, months, the busiest cells. Part 2 puts WGLC on the same 0.25 degree cells
(three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by region. Then the end of 2025,
which looks short in the source over Africa, and where WGLC sees Ethiopia better or worse."""
import datetime as D, os, sys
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


et = inside(BORDERS['ET']['rings'])
area = KM2[et].sum()
d = n[:, et].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Ethiopia:', int(et.sum()), '| their area, km2:', round(area))
print('a cell is', round(111.19 * .25, 1), 'km north-south and', round(111.19 * .25 * np.cos(np.radians(Y[et].max())), 1), 'to', round(111.19 * .25 * np.cos(np.radians(Y[et].min())), 1), 'km east-west in Ethiopia')
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
z = d.sum(1) == 0
print('days with no stroke in the whole country, by calendar month:', [int((z & (mo == m)).sum()) for m in range(1, 13)])
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(et, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
print('darkest cells:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(tot[i, j]), 3)) for i, j in [divmod(int(k), X.shape[1]) for k in np.argsort(np.where(et, tot, 1e9).ravel())[:5]]])
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[et], [5, 50, 95]), 2))
print('cells under 1 stroke per km2 a year:', int((tot[et] < 1).sum()), '| under 0.1:', int((tot[et] < .1).sum()))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, et]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., et], G[..., et]
print('PART 2. 2019-2025 inside Ethiopia: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 3))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 3))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 3))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
print('the whole box read (Ethiopia and parts of its neighbours), per km2 by year, FLASHMAP:', np.round(F.sum(axis=(1, 2, 3)) / KM2.sum(), 2), '| WGLC:', np.round(G.sum(axis=(1, 2, 3)) / KM2.sum(), 3))
print('June to September per km2 by year, inside Ethiopia, FLASHMAP:', np.round(f[:, 5:9].sum((1, 2)) / area, 2), '| WGLC:', np.round(g[:, 5:9].sum((1, 2)) / area, 3),
      '| whole box, FLASHMAP:', np.round(F[:, 5:9].sum((1, 2, 3)) / KM2.sum(), 2), '| WGLC:', np.round(G[:, 5:9].sum((1, 2, 3)) / KM2.sum(), 3))
dd = d.sum(1)
print('days from June to September with under 1,000 strokes in Ethiopia, by year:', [int(((yr == y) & (mo >= 6) & (mo <= 9) & (dd < 1000)).sum()) for y in range(2019, 2026)])

# Regions by cell centre, in this order; a cell goes to the first that fits. They are drawn by hand with straight lines of
# latitude and longitude, to follow roughly the wet west, the dry Afar and Ogaden and the dry south; they do not follow any border.
REG = [('the north-east, east of 39.5 E and north of 10 N (mostly Afar)', (X >= 39.5) & (Y >= 10)),
       ('the south-east, east of 42 E and south of 9 N (mostly the Ogaden)', (X >= 42) & (Y < 9)),
       ('the north-west, west of 38 E and north of 9 N', (X < 38) & (Y >= 9)),
       ('the south-west, west of 38 E and south of 9 N', X < 38),
       ('the south, 38-42 E and south of 6 N (Borena)', Y < 6),
       ('the centre and east, the rest (Addis Ababa, the Rift, Harar)', np.ones(X.shape, bool))]
left = et.copy()
RM = []
for name, m in REG:
    m = m & left
    left &= ~m
    RM.append((name, m))
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / a:.2f} per km2 a year, WGLC {gm.sum() / 7 / a:.3f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fm.ravel(), gm.ravel())[0, 1]:.2f}')
print('cells left over:', int(left.sum()))
for y in range(7):
    print(f'{2019 + y} per km2 by month, FLASHMAP:', np.round(f[y].sum(1) / area, 2), '| WGLC:', np.round(g[y].sum(1) / area, 3))

# Late 2025: the source has far fewer strokes over Africa and Europe from about 21 October 2025 (found while doing Zambia).
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 2) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 2) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 3) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3), '| November and December of all seven years:', round(float(f[:, 10:].sum() / f.sum()), 3))
print('November and December by year as a share of that year, this grid:', [round(float(x), 3) for x in f[:, 10:].sum((1, 2)) / f.sum((1, 2))], '| WGLC:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / g.sum((1, 2))])
print('the whole box read (Ethiopia and parts of its neighbours), November and December per km2 by year, this grid:', [round(float(x), 3) for x in F[:, 10:].sum((1, 2, 3)) / KM2.sum()], '| WGLC:', [round(float(x), 4) for x in G[:, 10:].sum((1, 2, 3)) / KM2.sum()])
for name, m in RM:
    print(f'{name}: November and December per km2 by year, this grid', [round(float(x), 3) for x in F[:, 10:][..., m].sum((1, 2)) / KM2[m].sum()],
          '| WGLC', [round(float(x), 4) for x in G[:, 10:][..., m].sum((1, 2)) / KM2[m].sum()])
print('October by year, this grid:', [round(float(x), 2) for x in f[:, 9].sum(1) / area], '| WGLC:', [round(float(x), 3) for x in g[:, 9].sum(1) / area])
dd = d.sum(1)
for y in range(2019, 2026):
    k1 = [k for k, x in enumerate(days) if D.date(y, 10, 1) <= x <= D.date(y, 10, 20)]
    k2 = [k for k, x in enumerate(days) if D.date(y, 10, 21) <= x <= D.date(y, 12, 31)]
    print(f'{y}: strokes per day in Ethiopia, 1-20 October {dd[k1].mean():.0f}, 21 October to 31 December {dd[k2].mean():.0f}')

# Where does WGLC see Ethiopia better or worse? Its share of FLASHMAP in each cell, over seven years (cells with at least
# one FLASHMAP stroke per km2 a year, so the darkest desert cells do not give shares of nothing over nothing).
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
ok = et & (tot >= 1)
print('WGLC share by cell (cells with 1 or more per km2 a year:', int(ok.sum()), '): percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[ok], [5, 25, 50, 75, 95]), 3))
print('correlation of WGLC share with FLASHMAP density over those cells:', round(float(np.corrcoef(sh[ok], tot[ok])[0, 1]), 2),
      '| with latitude:', round(float(np.corrcoef(sh[ok], Y[ok])[0, 1]), 2), '| with longitude:', round(float(np.corrcoef(sh[ok], X[ok])[0, 1]), 2),
      )
for lab, ks in (('lowest', np.argsort(np.where(ok, sh, 9).ravel())[:5]), ('highest', np.argsort(np.where(ok, sh, -9).ravel())[::-1][:5])):
    print(f'cells where WGLC\'s share is {lab}:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(sh[i, j]), 3)) for i, j in [divmod(int(k), X.shape[1]) for k in ks]])
for x0 in range(33, 48):
    m = et & (X >= x0) & (X < x0 + 1)
    if m.any():
        print(f'cells {x0}-{x0 + 1} E: {int(m.sum())} cells | FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f} per km2 a year | WGLC share {G[..., m].sum() / F[..., m].sum():.3f}')
gt = G.sum(axis=(0, 1)) / 7 / KM2
for k in np.argsort(np.where(et, gt, 1e9).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'quietest cells in WGLC: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, WGLC {gt[i, j]:.3f}, FLASHMAP {tot[i, j]:.2f} per km2 a year')
