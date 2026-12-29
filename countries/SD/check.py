"""Sudan: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, years, months, the busiest and darkest cells. Part 2 puts WGLC on the same 0.25 degree
cells (three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by band of latitude, from the
Sahara in the north to the wet south. Then the end of 2025, which looks short in the source over Africa, and where WGLC sees
Sudan better or worse."""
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


sd = inside(BORDERS['SD']['rings'])
area = KM2[sd].sum()
d = n[:, sd].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Sudan:', int(sd.sum()), '| their area, km2:', round(area))
print('a cell is', round(111.19 * .25, 1), 'km north-south and', round(111.19 * .25 * np.cos(np.radians(Y[sd].max())), 1), 'to', round(111.19 * .25 * np.cos(np.radians(Y[sd].min())), 1), 'km east-west in Sudan')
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
tot_in = np.where(sd, tot, 0)
for k in np.argsort(tot_in.ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
print('darkest cells:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(tot[i, j]), 3)) for i, j in [divmod(int(k), X.shape[1]) for k in np.argsort(np.where(sd, tot, 1e9).ravel())[:5]]])
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[sd], [5, 50, 95]), 2))
print('cells under 1 stroke per km2 a year:', int((tot[sd] < 1).sum()), '| under 0.1:', int((tot[sd] < .1).sum()))
cnt = d.sum(0)
print('strokes per cell in seven years, fewest:', int(cnt.min()), '| cells with fewer than 100:', int((cnt < 100).sum()), '| fewer than 1,000:', int((cnt < 1000).sum()))
print('days on which each cell has at least one stroke in seven years: percentiles 5, 50, 95:', np.round(np.percentile((n[:, sd] > 0).sum(0), [5, 50, 95])))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, sd]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))
print('the same on the logarithm of strokes per cell (so the dark north weighs as much as the bright south):', np.round([np.corrcoef(np.log1p(by[k]), np.log1p(by.sum(0)))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
assert abs(lat[0] - S[0] - 1 / 24) < 1e-6 and abs(lon[0] - W[0] - 1 / 24) < 1e-6   # three by three WGLC cells make one cell here
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., sd], G[..., sd]
print('PART 2. 2019-2025 inside Sudan: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 3))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 3))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 3))
print('the same by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 3))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('the same on the logarithm of strokes per cell:', round(float(np.corrcoef(np.log1p(f.sum(axis=(0, 1))), np.log1p(g.sum(axis=(0, 1))))[0, 1]), 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
gt = G.sum(axis=(0, 1)) / 7 / KM2
print('WGLC cells inside Sudan with no stroke in seven years (on 0.25 degree cells):', int((G.sum(axis=(0, 1))[sd] == 0).sum()))

# Bands of latitude by cell centre, from the Sahara to the wet south. Borders of the bands are round numbers, not provinces.
BANDS = [('north of 20 N (the Nubian and Libyan desert)', Y >= 20), ('18-20 N', (Y >= 18) & (Y < 20)), ('16-18 N', (Y >= 16) & (Y < 18)),
         ('14-16 N', (Y >= 14) & (Y < 16)), ('12-14 N', (Y >= 12) & (Y < 14)), ('10-12 N', (Y >= 10) & (Y < 12)), ('south of 10 N', Y < 10)]
for name, m in BANDS:
    m = m & sd
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / a:.3f} per km2 a year, WGLC {gm.sum() / 7 / a:.4f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | FLASHMAP per km2 by year {np.round(fm.sum(1) / a, 3)}'
          f' | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}'
          f' | Jun-Sep share of year FLASHMAP {fm.sum(0)[5:9].sum() / fm.sum():.2f}, WGLC {gm.sum(0)[5:9].sum() / gm.sum():.2f}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fm.ravel(), gm.ravel())[0, 1]:.2f}'
          f' | median strokes per cell in seven years {np.median(F[..., m].sum((0, 1))):.0f}')
    db = n[:, m].sum(1)
    print(f'    {name}: WGLC per km2 by year {np.round(gm.sum(1) / a, 4)} | days with any stroke in the band {int((db > 0).sum())}'
          f' | share of its seven-year strokes on its 10 busiest days {np.sort(db)[::-1][:10].sum() / db.sum():.2f}, in its busiest year {fm.sum(1).max() / fm.sum():.2f}')

# Regions from west to east, south of 16 N where most strokes fall: Darfur (west of 27 E), Kordofan and the White Nile (27-32.5 E)
# and the east (east of 32.5 E: the Blue Nile, Gedaref, Kassala). Plus the Red Sea state, north of 16 N and east of 35 E.
# Straight lines by cell centre, round numbers, not the state borders.
REG = [('west, south of 16 N, west of 27 E (Darfur)', (Y < 16) & (X < 27)), ('middle, south of 16 N, 27-32.5 E (Kordofan, White Nile)', (Y < 16) & (X >= 27) & (X < 32.5)),
       ('east, south of 16 N, east of 32.5 E (Blue Nile, Gedaref, Kassala)', (Y < 16) & (X >= 32.5)), ('north-east, north of 16 N, east of 35 E (Red Sea hills and coast)', (Y >= 16) & (X >= 35))]
for name, m in REG:
    m = m & sd
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / a:.3f} per km2 a year, WGLC {gm.sum() / 7 / a:.4f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fm.ravel(), gm.ravel())[0, 1]:.2f}')

# Late 2025: the source has far fewer strokes over Africa and Europe from about 21 October 2025 (found while doing Zambia).
print('LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 3) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 4) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 4) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 4) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 4))
print('November and December as a share of each year, this grid:', [round(float(x), 4) for x in f[:, 10:].sum((1, 2)) / f.sum((1, 2))], '| WGLC:', [round(float(x), 4) for x in g[:, 10:].sum((1, 2)) / g.sum((1, 2))])
print('October by year, this grid:', [round(float(x), 3) for x in f[:, 9].sum(1) / area], '| WGLC:', [round(float(x), 4) for x in g[:, 9].sum(1) / area])
print('WGLC as a share of this grid in October, by year:', [round(float(x), 3) for x in g[:, 9].sum(1) / f[:, 9].sum(1)])
dd = d.sum(1)
for y in range(2019, 2026):
    k1 = [k for k, x in enumerate(days) if D.date(y, 10, 1) <= x <= D.date(y, 10, 20)]
    k2 = [k for k, x in enumerate(days) if D.date(y, 10, 21) <= x <= D.date(y, 12, 31)]
    print(f'{y}: strokes per day in Sudan, 1-20 October {dd[k1].mean():.0f}, 21 October to 31 December {dd[k2].mean():.0f}'
          f' | 21 October to 31 December as a share of the year {dd[k2].sum() / dd[yr == y].sum():.4f}')
k2 = [k for k, x in enumerate(days) if x >= D.date(2025, 10, 21)]
print('21 October to 31 December 2025 as a share of all seven years:', round(float(dd[k2].sum() / dd.sum()), 4))
print('WGLC share in November and December over its share in the whole year, by year:', [round(float(x), 2) for x in (g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))) / (g.sum((1, 2)) / f.sum((1, 2)))])
# The north-east (Red Sea hills and coast) gets rain in the cool season too, so the late months matter more there.
m = (Y >= 16) & (X >= 35) & sd
fm, gm = F[..., m].sum(2), G[..., m].sum(2)
print('north-east: November to February as a share of each year (Nov-Dec of the year and Jan-Feb of the same year), this grid:', np.round((fm[:, 10:].sum(1) + fm[:, :2].sum(1)) / fm.sum(1), 3),
      '| WGLC:', np.round((gm[:, 10:].sum(1) + gm[:, :2].sum(1)) / gm.sum(1), 3))
print('north-east: November and December per km2 by year, this grid:', np.round(fm[:, 10:].sum(1) / KM2[m].sum(), 4), '| WGLC:', np.round(gm[:, 10:].sum(1) / KM2[m].sum(), 4),
      '| WGLC share in Nov-Dec by year:', np.round(gm[:, 10:].sum(1) / np.maximum(fm[:, 10:].sum(1), 1), 3))
print('north-east: WGLC share by calendar month, seven years:', np.round(gm.sum(0) / np.maximum(fm.sum(0), 1), 3), '| share of the year in each month, this grid:', np.round(fm.sum(0) / fm.sum(), 3), '| WGLC:', np.round(gm.sum(0) / gm.sum(), 3))

# Where does WGLC see Sudan better or worse? Its share of FLASHMAP in each cell, over seven years (cells with at least
# one FLASHMAP stroke per km2 a year, so the desert does not give shares of next to nothing over next to nothing).
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
ok = sd & (tot >= 1)
print('WGLC share by cell (cells with 1 or more per km2 a year:', int(ok.sum()), '): percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[ok], [5, 25, 50, 75, 95]), 3))
print('correlation of WGLC share with FLASHMAP density over those cells:', round(float(np.corrcoef(sh[ok], tot[ok])[0, 1]), 2),
      '| with latitude:', round(float(np.corrcoef(sh[ok], Y[ok])[0, 1]), 2), '| with longitude:', round(float(np.corrcoef(sh[ok], X[ok])[0, 1]), 2))
for lab, ks in (('lowest', np.argsort(np.where(ok, sh, 9).ravel())[:5]), ('highest', np.argsort(np.where(ok, sh, -9).ravel())[::-1][:5])):
    print(f'cells where WGLC\'s share is {lab}:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(sh[i, j]), 3)) for i, j in [divmod(int(k), X.shape[1]) for k in ks]])
for k in np.argsort(np.where(sd, gt, 1e9).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'quietest cells in WGLC: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, WGLC {gt[i, j]:.4f}, FLASHMAP {tot[i, j]:.3f} per km2 a year')

# Where the rows of sample.csv lie, by the project's borders (sample.csv holds 1,000 strokes drawn from fetch.py's box for 2025).
import csv, collections
rows = list(csv.DictReader(open(HERE + '/sample.csv')))
cnt = collections.Counter()
for r in rows:
    p = (float(r['lon']), float(r['lat']))
    cnt[next((c for c, b in BORDERS.items() if any(Path(q).contains_point(p) for q in b['rings'])), 'sea or none')] += 1
print('sample.csv:', len(rows), 'rows, by country:', dict(cnt.most_common()), '| first and last day:', min(r['time_utc'] for r in rows)[:10], max(r['time_utc'] for r in rows)[:10])
