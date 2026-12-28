"""Mali: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, years, months, the busiest cells. Part 2 puts WGLC on the same 0.25 degree cells
(three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by region. Then the end of 2025,
which looks short in the source over Africa, and where WGLC sees Mali better or worse."""
import datetime as D, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import BOX, read
import wglc
np.set_printoptions(linewidth=250)

S, W, days, n = read(sys.argv[1])
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
PTS = np.c_[X.ravel(), Y.ravel()]


def inside(rings):
    m = np.zeros(len(PTS), bool)
    for r in rings:
        m |= Path(r).contains_points(PTS)
    return m.reshape(X.shape)


ml = inside(BORDERS['ML']['rings'])
area = KM2[ml].sum()
d = n[:, ml].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Mali:', int(ml.sum()), '| their area, km2:', round(area))
print('a cell is', round(111.19 * .25, 1), 'km north-south and', round(111.19 * .25 * np.cos(np.radians(Y[ml].max())), 1), 'to', round(111.19 * .25 * np.cos(np.radians(Y[ml].min())), 1), 'km east-west in Mali')
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day:', int(n.max()))
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
z = d.sum(1) == 0
print('days with no stroke in the whole country, by calendar month:', [int((z & (mo == m)).sum()) for m in range(1, 13)])
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
print('share in June to September:', round(float(d[(mo >= 6) & (mo <= 9)].sum() / d.sum()), 3), '| in November and December:', round(float(d[mo >= 11].sum() / d.sum()), 3))
tot = n.sum(0) / 7 / KM2
tot_in = np.where(ml, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
print('darkest cells:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(tot[i, j]), 3)) for i, j in [divmod(int(k), X.shape[1]) for k in np.argsort(np.where(ml, tot, 1e9).ravel())[:5]]])
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[ml], [5, 50, 95]), 2))
print('cells under 1 stroke per km2 a year:', int((tot[ml] < 1).sum()), '| under 0.1:', int((tot[ml] < .1).sum()))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, ml]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))
# The desert: counts there are small, so a single stormy day can make a cell's total. How much of each cell's seven years falls
# on its busiest day, by band of latitude; and the busiest cell north of 20 N and its busiest days.
dmax = n.max(0) / np.maximum(n.sum(0), 1)
for a, b in ((10, 13), (13, 15), (15, 17), (17, 20), (20, 26)):
    m = ml & (Y >= a) & (Y < b)
    print(f'cells {a}-{b} N: {int(m.sum())} | strokes per cell in seven years, percentiles 5, 50, 95: {np.round(np.percentile(n.sum(0)[m], [5, 50, 95])).astype(int)}'
          f' | share of a cell\'s seven years on its busiest day, median {np.median(dmax[m]):.2f}, 95th percentile {np.percentile(dmax[m], 95):.2f}')
north = ml & (Y >= 20)
i, j = divmod(int(np.argmax(np.where(north, tot, 0))), X.shape[1])
top = np.argsort(n[:, i, j])[::-1][:3]
print(f'busiest cell north of 20 N: {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.2f} per km2 a year, {int(n[:, i, j].sum())} strokes; its busiest days:', [(str(days[k]), int(n[k, i, j])) for k in top])
k = int(np.argmax(n[:, north].sum(1)))
print('busiest day north of 20 N:', days[k], int(n[k, north].sum()), 'strokes, share of all seven years north of 20 N:', round(float(n[k, north].sum() / n[:, north].sum()), 3))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, north]
print('north of 20 N: per km2 by year:', np.round(by.sum(1) / KM2[north].sum(), 3), '| correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., ml], G[..., ml]
print('PART 2. 2019-2025 inside Mali: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 3))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 3))
print('the same over the whole box read (Mali and parts of its neighbours), FLASHMAP:', np.round(F.sum(axis=(1, 2, 3)) / KM2.sum(), 2), '| WGLC:', np.round(G.sum(axis=(1, 2, 3)) / KM2.sum(), 3))
for y in range(7):
    print(f'{2019 + y} per km2 by month, FLASHMAP:', np.round(f[y].sum(1) / area, 3), '| WGLC:', np.round(g[y].sum(1) / area, 4))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 3))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 3))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
lf, lg = np.log10(f.sum(axis=(0, 1)) / 7 / KM2[ml] + .001), np.log10(g.sum(axis=(0, 1)) / 7 / KM2[ml] + .001)
print('the same on the logarithm of strokes per km2 a year (so the desert counts as much as the south):', round(float(np.corrcoef(lf, lg)[0, 1]), 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))

# Regions: bands of latitude by cell centre, from the Sahara in the north to the wet south. The Inner Niger Delta is not a region
# here; test.py looks at it.
REG = [('the Sahara, north of 20 N (Tanezrouft, Adrar des Ifoghas)', Y >= 20),
       ('17-20 N (Timbuktu, Gao and Kidal regions, desert edge)', (Y >= 17) & (Y < 20)),
       ('15-17 N (the Sahel: the Delta\'s north, the Niger bend, Menaka)', (Y >= 15) & (Y < 17)),
       ('13-15 N (Segou, Mopti, Kayes north)', (Y >= 13) & (Y < 15)),
       ('south of 13 N, west of 6 W (Kayes south, Koulikoro, Bamako)', (Y < 13) & (X < -6)),
       ('south of 13 N, east of 6 W (Sikasso, the far south-east)', Y < 13)]
left = ml.copy()
for name, m in REG:
    m = m & left
    left &= ~m
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / a:.3f} per km2 a year, WGLC {gm.sum() / 7 / a:.4f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}'
          f' | June-September share of year FLASHMAP {fm.sum(0)[5:9].sum() / fm.sum():.2f}, WGLC {gm.sum(0)[5:9].sum() / gm.sum():.2f}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fm.ravel(), gm.ravel())[0, 1]:.2f}')
print('cells left over:', int(left.sum()))

# Late 2025: the source has far fewer strokes over Africa and Europe from about 21 October 2025 (found while doing Zambia).
# In Mali the rains are from June to September, so these weeks are the end of the season.
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 3) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 4) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 4) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 5) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / np.maximum(f[:, 10:].sum((1, 2)), 1)])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 4), '| November and December of all seven years:', round(float(f[:, 10:].sum() / f.sum()), 4))
print('October by year, this grid:', [round(float(x), 3) for x in f[:, 9].sum(1) / area], '| WGLC:', [round(float(x), 4) for x in g[:, 9].sum(1) / area])
print('WGLC as a share of this grid in October, by year:', [round(float(x), 3) for x in g[:, 9].sum(1) / f[:, 9].sum(1)])
dd = d.sum(1)
for y in range(2019, 2026):
    k1 = [k for k, x in enumerate(days) if D.date(y, 10, 1) <= x <= D.date(y, 10, 20)]
    k2 = [k for k, x in enumerate(days) if D.date(y, 10, 21) <= x <= D.date(y, 12, 31)]
    print(f'{y}: strokes per day in Mali, 1-20 October {dd[k1].mean():.0f}, 21 October to 31 December {dd[k2].mean():.0f} | 21 October to 31 December as a share of the year {dd[k2].sum() / dd[yr == y].sum():.4f}')
k2 = [k for k, x in enumerate(days) if D.date(2025, 10, 21) <= x]
print('21 October to 31 December 2025 as a share of all seven years:', round(float(dd[k2].sum() / dd.sum()), 4))

# Where does WGLC see Mali better or worse? Its share of FLASHMAP in each cell, over seven years (cells with at least
# one FLASHMAP stroke per km2 a year, so the desert does not give shares of nothing over nothing).
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
ok = ml & (tot >= 1)
print('WGLC share by cell (cells with 1 or more per km2 a year:', int(ok.sum()), '): percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[ok], [5, 25, 50, 75, 95]), 3))
print('correlation of WGLC share with FLASHMAP density over those cells:', round(float(np.corrcoef(sh[ok], tot[ok])[0, 1]), 2),
      '| with latitude:', round(float(np.corrcoef(sh[ok], Y[ok])[0, 1]), 2), '| with longitude:', round(float(np.corrcoef(sh[ok], X[ok])[0, 1]), 2))
for a, b in ((10, 12), (12, 14), (14, 16), (16, 18), (18, 20), (20, 22), (22, 26)):
    m = ml & (Y >= a) & (Y < b)
    print(f'band {a}-{b} N: {int(m.sum())} cells | FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.3f}, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.4f}, share {G[..., m].sum() / F[..., m].sum():.3f}'
          f' | share 2019-2021 {G[:3][..., m].sum() / F[:3][..., m].sum():.3f}, 2022-2024 {G[3:6][..., m].sum() / F[3:6][..., m].sum():.3f}')

# The map shows a brighter row of cells in the desert at about 22 N, 4.75-3.25 W. Is it in WGLC too? The row against the
# rows of the same width just north (22.25-23 N) and south (21.25-22 N).
row = ml & (Y > 22) & (Y < 22.25) & (X > -4.75) & (X < -3.25)
for lab, m in (('the row 22-22.25 N, 4.75-3.25 W', row), ('north of it, 22.25-23 N', ml & (Y > 22.25) & (Y < 23) & (X > -4.75) & (X < -3.25)),
               ('south of it, 21.25-22 N', ml & (Y > 21.25) & (Y < 22) & (X > -4.75) & (X < -3.25))):
    print(f'{lab}: {int(m.sum())} cells | FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.3f}, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.4f} per km2 a year'
          f' | FLASHMAP by year {np.round(F[..., m].sum(axis=(1, 2)) / KM2[m].sum(), 2)} | WGLC by year {np.round(G[..., m].sum(axis=(1, 2)) / KM2[m].sum(), 3)}')
k = np.argsort(n[:, row].sum(1))[::-1][:5]
print('the row\'s busiest days:', [(str(days[q]), int(n[q, row].sum())) for q in k], '| share of its seven years on these five days:', round(float(n[k][:, row].sum() / n[:, row].sum()), 2))

# Does one network see the north better over the years? North of 17 N against south of 15 N, by year, in each network.
nn, ss = ml & (Y >= 17), ml & (Y < 15)
fn, fs = F[..., nn].sum(axis=(1, 2)) / KM2[nn].sum(), F[..., ss].sum(axis=(1, 2)) / KM2[ss].sum()
gn, gs = G[..., nn].sum(axis=(1, 2)) / KM2[nn].sum(), G[..., ss].sum(axis=(1, 2)) / KM2[ss].sum()
print('north of 17 N per km2 by year, FLASHMAP:', np.round(fn, 3), '| WGLC:', np.round(gn, 4))
print('south of 15 N per km2 by year, FLASHMAP:', np.round(fs, 3), '| WGLC:', np.round(gs, 4))
print('north as a share of south, by year, FLASHMAP:', np.round(fn / fs, 3), '| WGLC:', np.round(gn / gs, 3), '| correlation of the two over the years:', round(float(np.corrcoef(fn / fs, gn / gs)[0, 1]), 2))
print('the same, seven years: FLASHMAP', round(float(fn.sum() / fs.sum()), 3), '| WGLC', round(float(gn.sum() / gs.sum()), 3))
