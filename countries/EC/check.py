"""Ecuador: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, years, months, the busiest and the darkest cells. Part 2 puts WGLC on the same 0.25 degree
cells (three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by region. Part 3 is the end of
2025, when the source looks short of strokes over Africa and Europe."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import BOX, read
import wglc
np.set_printoptions(suppress=True)

S, W, days, n = read(sys.argv[1])
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(cc):
    m = np.zeros(len(PTS), bool)
    for r in BORDERS[cc]['rings']:
        m |= Path(r).contains_points(PTS)
    return m.reshape(X.shape)


ec = inside('EC')
area = KM2[ec].sum()
d = n[:, ec].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Ecuador:', int(ec.sum()), '| their area, km2:', round(area))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day inside Ecuador:', int(d.max()))
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
z = d.sum(1) == 0
print('days with no stroke in the whole country, by calendar month:', [int((z & (mo == m)).sum()) for m in range(1, 13)])
out = n.sum((1, 2)) - d.sum(1)                              # the rest of the box: neighbours and sea
print('days with no stroke in Ecuador outside June to August, with the strokes that day in the rest of the box read and in Ecuador the day before and after:',
      [(str(days[k]), int(out[k]), int(d[k - 1].sum()), int(d[k + 1].sum()) if k + 1 < len(days) else None) for k in np.nonzero(z & ((mo < 6) | (mo > 8)))[0]])
print('fewest strokes on a day, by calendar month:', [int(d[mo == m].sum(1).min()) for m in range(1, 13)])
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
for k in np.argsort(np.where(ec, tot, 0).ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| with fewer than 0.01 per km2 a year:', int((tot[ec] < .01).sum()),
      '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[ec], [5, 50, 95]), 2))
e = ec & (n.sum(0) == 0)
if e.any():
    print('the cells with no stroke: latitudes', round(float(Y[e].min()), 3), 'to', round(float(Y[e].max()), 3), '| longitudes', round(float(X[e].min()), 3), 'to', round(float(X[e].max()), 3))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, ec]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))
print('the same on the logarithm of strokes per km2 + 0.01 (so the dark Galapagos and coast count as much as the bright east):',
      np.round([np.corrcoef(np.log(by[k] / KM2[ec] + .01), np.log(by.sum(0) / 7 / KM2[ec] + .01))[0, 1] for k in range(7)], 2))

# Regions by cell centre, in this order; a cell goes to the first that fits.
# The Galapagos: cells whose centre is on one of the islands (all rings of the border west of 85 W).
# The mainland is split into the coast (Costa), the Andes (Sierra) and the Amazon lowlands (Oriente) by two rough straight lines
# along the foot of the two slopes. West foot: 79.2 W north of 2 S, then to 79.7 W at 3.5 S and on south. East foot: 77.6 W north
# of 0.5 N, then to 78.9 W at 4.5 S. They are not exact: they are to see whether either network sees one of the regions worse,
# not to draw the regions. The coast is also split at 2 S, because Peru's coast next door was found almost empty.
gal = np.zeros(X.shape, bool)
for r in BORDERS['EC']['rings']:
    if np.mean(np.array(r)[:, 0]) < -85:
        gal |= Path(r).contains_points(PTS).reshape(X.shape)
west = np.where(Y > -2, -79.2, -79.2 - .5 * np.clip((-2 - Y) / 1.5, 0, 1))
east = np.where(Y > .5, -77.6, -77.6 - 1.3 * (.5 - Y) / 5)
REG = [('the Galapagos', gal),
       ('the coast (Costa) north of 2 S', (X < west) & (Y > -2)),
       ('the coast (Costa) south of 2 S', (X < west) & (Y <= -2)),
       ('the Andes (Sierra)', (X >= west) & (X <= east)),
       ('the Amazon lowlands (Oriente)', X > east)]
lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., ec], G[..., ec]
print('PART 2. 2019-2025 inside Ecuador: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 2))
print('the same over the whole box read (Ecuador and parts of its neighbours and the sea), FLASHMAP:', np.round(F.sum(axis=(1, 2, 3)) / KM2.sum(), 2), '| WGLC:', np.round(G.sum(axis=(1, 2, 3)) / KM2.sum(), 2))
for y in range(7):
    print(f'{2019 + y} per km2 by month, FLASHMAP:', np.round(f[y].sum(1) / area, 2), '| WGLC:', np.round(g[y].sum(1) / area, 2))
print('2025 as a share of the mean of 2019-2024, whole year, FLASHMAP:', round(float(f[6].sum() / f[:6].sum() * 6), 2), '| WGLC:', round(float(g[6].sum() / g[:6].sum() * 6), 2))
print('2025 as a share of the mean of 2019-2024, by calendar month, FLASHMAP:', np.round(f[6].sum(1) / f[:6].sum(2).mean(0), 2), '| WGLC:', np.round(g[6].sum(1) / g[:6].sum(2).mean(0), 2))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 3))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 3))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
gt = G.sum(axis=(0, 1)) / 7 / KM2
print('cells inside Ecuador with no WGLC stroke in seven years:', int((G.sum(axis=(0, 1))[ec] == 0).sum()))
for lab, t in (('FLASHMAP', tot), ('WGLC', gt)):
    print(f'darkest cells in {lab}:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(tot[i, j]), 3), round(float(gt[i, j]), 3))
                                       for i, j in [divmod(int(k), X.shape[1]) for k in np.argsort(np.where(ec, t, 1e9).ravel())[:5]]], '(FLASHMAP, WGLC per km2 a year)')
for lab, t in (('FLASHMAP', tot), ('WGLC', gt)):
    print(f'busiest cells in {lab}:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(tot[i, j]), 2), round(float(gt[i, j]), 2))
                                       for i, j in [divmod(int(k), X.shape[1]) for k in np.argsort(np.where(ec, t, -1).ravel())[::-1][:5]]], '(FLASHMAP, WGLC per km2 a year)')
left = ec.copy()
for name, m in REG:
    m = m & left
    left &= ~m
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / a:.2f} per km2 a year, WGLC {gm.sum() / 7 / a:.3f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fm.ravel(), gm.ravel())[0, 1]:.2f}')
print('cells left over:', int(left.sum()))
# Where does WGLC see Ecuador better or worse? Its share of FLASHMAP in each cell, over seven years, in cells with at least 1 stroke
# per km2 a year in FLASHMAP (below that the share is mostly noise).
ok = ec & (tot >= 1)
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
print('cells with at least 1 per km2 a year:', int(ok.sum()), '| WGLC share by cell: percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[ok], [5, 25, 50, 75, 95]), 3))
print('correlation of WGLC share with FLASHMAP density over those cells:', round(float(np.corrcoef(sh[ok], tot[ok])[0, 1]), 2),
      '| with latitude:', round(float(np.corrcoef(sh[ok], Y[ok])[0, 1]), 2), '| with longitude:', round(float(np.corrcoef(sh[ok], X[ok])[0, 1]), 2))

# Late 2025: the source has far fewer strokes over Africa and Europe from about 21 October 2025 than in any other year (found while doing Zambia).
print('PART 3. LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 2) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 2) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 3) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3))
print('October by year, this grid:', [round(float(x), 2) for x in f[:, 9].sum(1) / area], '| WGLC:', [round(float(x), 3) for x in g[:, 9].sum(1) / area])
for y in (2024, 2025):
    k = (yr == y) & (((mo == 10) & (np.array([x.day for x in days]) >= 1)) | (mo > 10))
    dd = d[k].sum(1)
    print(f'{y}, strokes per day in Ecuador, 1-20 October: {dd[:20].mean():.0f}, 21-31 October: {dd[20:31].mean():.0f}, November: {dd[31:61].mean():.0f}, December: {dd[61:].mean():.0f}')
