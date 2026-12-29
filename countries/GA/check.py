"""Gabon: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, years, months, the busiest cells. Part 2 puts WGLC on the same 0.25 degree cells
(three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by region. Then the end of 2025,
which looks short in the source over Africa, and where WGLC sees Gabon better or worse."""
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


ga = inside(BORDERS['GA']['rings'])
area = KM2[ga].sum()
d = n[:, ga].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Gabon:', int(ga.sum()), '| their area, km2:', round(area))
print('a cell is', round(111.19 * .25, 1), 'km north-south and', round(111.19 * .25 * np.cos(np.radians(abs(Y[ga]).max())), 1), 'to', round(111.19 * .25 * np.cos(np.radians(abs(Y[ga]).min())), 1), 'km east-west in Gabon')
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
tot_in = np.where(ga, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
print('darkest cells:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(tot[i, j]), 3)) for i, j in [divmod(int(k), X.shape[1]) for k in np.argsort(np.where(ga, tot, 1e9).ravel())[:5]]])
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[ga], [5, 50, 95]), 2))
print('cells under 1 stroke per km2 a year:', int((tot[ga] < 1).sum()), '| under 0.1:', int((tot[ga] < .1).sum()))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, ga]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., ga], G[..., ga]
print('PART 2. 2019-2025 inside Gabon: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 3))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 3))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 3))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))

# Regions by cell centre, in this order; a cell goes to the first that fits. "The sea" is a cell whose centre is inside no
# country's border; distance to the sea is from cell centre to the nearest sea cell centre.
NEAR = [r for b in BORDERS.values() for r in b['rings'] if (lambda a: a[:, 0].max() > BOX[0] and a[:, 0].min() < BOX[2]
        and a[:, 1].max() > BOX[1] and a[:, 1].min() < BOX[3])(np.array(r))]
sea = ~inside(NEAR)
sy, sx = Y[sea], X[sea]
KM = np.array([np.hypot((sy - y) * 111.19, (sx - x) * 111.19 * np.cos(np.radians(y))).min() for x, y in PTS]).reshape(X.shape)
REG = [('the north coast, within 100 km of the sea, north of 1 S (Estuaire, Libreville)', (KM <= 100) & (Y > -1)),
       ('the south coast, within 100 km of the sea, south of 1 S (Port-Gentil, the lagoons, Nyanga)', KM <= 100),
       ('the north inland, north of 0.5 N (Woleu-Ntem)', Y > .5),
       ('the south-east, south of 0.5 S and east of 12.5 E (Haut-Ogooue, Franceville)', (Y < -.5) & (X > 12.5)),
       ('the rest of the inland, the centre and the north-east', np.ones(X.shape, bool))]
left = ga.copy()
for name, m in REG:
    m = m & left
    left &= ~m
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / a:.2f} per km2 a year, WGLC {gm.sum() / 7 / a:.3f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fm.ravel(), gm.ravel())[0, 1]:.2f}'
          f' | November and December 2025 as a share of its seven years {fm[6, 10:].sum() / fm.sum():.3f}')
print('cells left over:', int(left.sum()))
for a, b in ((0, 50), (50, 100), (100, 200), (200, 300), (300, 2000)):
    m = ga & (KM > a) & (KM <= b)
    if m.any():
        print(f'band {a}-{b} km from the sea: {int(m.sum())} cells | FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.3f}, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.4f}, share {G[..., m].sum() / F[..., m].sum():.3f}')

# Late 2025: the source has far fewer strokes over Africa and Europe from about 21 October 2025 (found while doing Zambia).
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 2) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 2) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 3) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3))
print('October by year, this grid:', [round(float(x), 2) for x in f[:, 9].sum(1) / area], '| WGLC:', [round(float(x), 3) for x in g[:, 9].sum(1) / area])
dd = d.sum(1)
for y in range(2019, 2026):
    k1 = [k for k, x in enumerate(days) if D.date(y, 10, 1) <= x <= D.date(y, 10, 20)]
    k2 = [k for k, x in enumerate(days) if D.date(y, 10, 21) <= x <= D.date(y, 12, 31)]
    print(f'{y}: strokes per day in Gabon, 1-20 October {dd[k1].mean():.0f}, 21 October to 31 December {dd[k2].mean():.0f}')

# Where does WGLC see Gabon better or worse? Its share of FLASHMAP in each cell, over seven years (cells with at least
# one FLASHMAP stroke per km2 a year, so that no cell gives shares of nothing over nothing).
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
ok = ga & (tot >= 1)
print('WGLC share by cell (cells with 1 or more per km2 a year:', int(ok.sum()), '): percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[ok], [5, 25, 50, 75, 95]), 3))
print('correlation of WGLC share with FLASHMAP density over those cells:', round(float(np.corrcoef(sh[ok], tot[ok])[0, 1]), 2),
      '| with latitude:', round(float(np.corrcoef(sh[ok], Y[ok])[0, 1]), 2), '| with longitude:', round(float(np.corrcoef(sh[ok], X[ok])[0, 1]), 2),
      '| with distance from the sea:', round(float(np.corrcoef(sh[ok], KM[ok])[0, 1]), 2))

# What the short end of 2025 does to the figures: November and December in each year as a share of that year, and 2025 with its
# two last months replaced by the mean of the same months 2019-2024 (only to show the size; the map keeps 2025 as it is).
print('November and December as a share of each year, this grid:', np.round(f[:, 10:].sum((1, 2)) / f.sum((1, 2)), 3), '| WGLC:', np.round(g[:, 10:].sum((1, 2)) / g.sum((1, 2)), 3))
fill = f[:6, 10:].sum((1, 2)).mean()
print('2025 per km2 as it is:', round(float(f[6].sum() / area), 2), '| with November and December at the 2019-2024 mean:', round(float((f[6, :10].sum() + fill) / area), 2),
      '| seven-year mean per km2 a year as it is:', round(float(f.sum() / 7 / area), 2), '| with that change:', round(float((f.sum() - f[6, 10:].sum() + fill) / 7 / area), 2))
