"""Cameroon: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, years, months, the busiest cells. Part 2 puts WGLC on the same 0.25 degree cells
(three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by region. Then the end of 2025,
which looks short in the source over Africa, and where WGLC sees Cameroon better or worse."""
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


cm = inside(BORDERS['CM']['rings'])
area = KM2[cm].sum()
d = n[:, cm].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Cameroon:', int(cm.sum()), '| their area, km2:', round(area))
print('a cell is', round(111.19 * .25, 1), 'km north-south and', round(111.19 * .25 * np.cos(np.radians(Y[cm].max())), 1), 'to', round(111.19 * .25 * np.cos(np.radians(Y[cm].min())), 1), 'km east-west in Cameroon')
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
tot_in = np.where(cm, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
print('darkest cells:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(tot[i, j]), 3)) for i, j in [divmod(int(k), X.shape[1]) for k in np.argsort(np.where(cm, tot, 1e9).ravel())[:5]]])
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[cm], [5, 50, 95]), 2))
print('cells under 1 stroke per km2 a year:', int((tot[cm] < 1).sum()), '| under 0.1:', int((tot[cm] < .1).sum()))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, cm]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., cm], G[..., cm]
print('PART 2. 2019-2025 inside Cameroon: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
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
REG = [('the coast, within 100 km of the sea', KM <= 100),
       ('the western highlands (west of 11.5 E, 5-7 N)', (X < 11.5) & (Y > 5) & (Y <= 7)),
       ('the southern forest (south of 4.5 N)', Y <= 4.5),
       ('the centre and east (4.5-6.5 N)', Y <= 6.5),
       ('the Adamawa plateau and around it (6.5-8.5 N)', Y <= 8.5),
       ('the north, the Benue valley (8.5-10.5 N)', Y <= 10.5),
       ('the far north, north of 10.5 N, with Lake Chad', np.ones(X.shape, bool))]
left = cm.copy()
for name, m in REG:
    m = m & left
    left &= ~m
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / a:.2f} per km2 a year, WGLC {gm.sum() / 7 / a:.3f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fm.ravel(), gm.ravel())[0, 1]:.2f}')
print('cells left over:', int(left.sum()))
for a in range(2, 13):
    m = cm & (Y > a) & (Y <= a + 1)
    if m.any():
        print(f'band {a}-{a + 1} N: {int(m.sum())} cells | FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f}, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.3f}, share {G[..., m].sum() / F[..., m].sum():.3f}'
              f' | share by year {np.round(G[..., m].sum(axis=(1, 2)) / F[..., m].sum(axis=(1, 2)), 3)}')
for a, b in ((0, 50), (50, 100), (100, 200), (200, 2000)):
    m = cm & (KM > a) & (KM <= b) & (Y <= 7)
    print(f'south of 7 N, band {a}-{b} km from the sea: {int(m.sum())} cells | FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f}, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.3f}, share {G[..., m].sum() / F[..., m].sum():.3f}')

# Late 2025: the source has far fewer strokes over Africa and Europe from about 21 October 2025 (found while doing Zambia).
# Cameroon lies north of the equator, so November and December are its dry season in most of the country.
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 2) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 2) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 3) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3))
print('October by year, this grid:', [round(float(x), 2) for x in f[:, 9].sum(1) / area], '| WGLC:', [round(float(x), 3) for x in g[:, 9].sum(1) / area])
dd = d.sum(1)
for y in range(2019, 2026):
    k1 = [k for k, x in enumerate(days) if D.date(y, 10, 1) <= x <= D.date(y, 10, 20)]
    k2 = [k for k, x in enumerate(days) if D.date(y, 10, 21) <= x <= D.date(y, 12, 31)]
    print(f'{y}: strokes per day in Cameroon, 1-20 October {dd[k1].mean():.0f}, 21 October to 31 December {dd[k2].mean():.0f}')

# Where does WGLC see Cameroon better or worse? Its share of FLASHMAP in each cell, over seven years (cells with at least
# one FLASHMAP stroke per km2 a year, so the desert does not give shares of nothing over nothing).
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
ok = cm & (tot >= 1)
print('WGLC share by cell (cells with 1 or more per km2 a year:', int(ok.sum()), '): percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[ok], [5, 25, 50, 75, 95]), 3))
print('correlation of WGLC share with FLASHMAP density over those cells:', round(float(np.corrcoef(sh[ok], tot[ok])[0, 1]), 2),
      '| with latitude:', round(float(np.corrcoef(sh[ok], Y[ok])[0, 1]), 2), '| with longitude:', round(float(np.corrcoef(sh[ok], X[ok])[0, 1]), 2),
      '| with distance from the sea:', round(float(np.corrcoef(sh[ok], KM[ok])[0, 1]), 2))
for lab, ks in (('lowest', np.argsort(np.where(cm, sh, 9).ravel())[:5]), ('highest', np.argsort(np.where(cm, sh, -9).ravel())[::-1][:5])):
    print(f'cells where WGLC\'s share is {lab}:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(sh[i, j]), 3)) for i, j in [divmod(int(k), X.shape[1]) for k in ks]])
print('correlation of the seven yearly totals, FLASHMAP against WGLC:', round(float(np.corrcoef(f.sum(axis=(1, 2)), g.sum(axis=(1, 2)))[0, 1]), 2))
# The darkest cells of this grid, and the quietest of WGLC, side by side; and how each network ranks the dark western highlands.
gt = G.sum(axis=(0, 1)) / 7 / KM2
rank = lambda v: (v[cm][None, :] < v[cm][:, None]).sum(1)
rf, rg = np.zeros(X.shape, int), np.zeros(X.shape, int)
rf[cm], rg[cm] = rank(tot), rank(gt)
for lab, v in (('darkest cells here', tot), ('quietest cells in WGLC', gt)):
    for k in np.argsort(np.where(cm, v, 1e9).ravel())[:6]:
        i, j = divmod(int(k), X.shape[1])
        print(f'{lab}: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, FLASHMAP {tot[i, j]:.2f} (rank {rf[i, j] + 1} of {int(cm.sum())} from the darkest), WGLC {gt[i, j]:.3f} (rank {rg[i, j] + 1})')
hi = cm & (Y > 5) & (Y < 6) & (X > 10) & (X < 11)
print('the', int(hi.sum()), 'cells of 5-6 N, 10-11 E (the Bamboutos mountains, Bafoussam, Dschang): FLASHMAP', round(float(F[..., hi].sum() / 7 / KM2[hi].sum()), 2),
      'WGLC', round(float(G[..., hi].sum() / 7 / KM2[hi].sum()), 3), '| as a share of all Cameroon: FLASHMAP', round(float(F[..., hi].sum() / KM2[hi].sum() / (f.sum() / area)), 2),
      'WGLC', round(float(G[..., hi].sum() / KM2[hi].sum() / (g.sum() / area)), 2), '| by year, FLASHMAP', np.round(F[..., hi].sum(axis=(1, 2)) / KM2[hi].sum() / (f.sum(axis=(1, 2)) / area), 2),
      'WGLC', np.round(G[..., hi].sum(axis=(1, 2)) / KM2[hi].sum() / (g.sum(axis=(1, 2)) / area), 2))
