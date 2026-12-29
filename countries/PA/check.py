"""Panama: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
Part 1 looks at the grid alone: days, years, months, the busiest and the darkest cells. Part 2 puts WGLC on the same 0.25 degree
cells (three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by region. Part 3 is the end of
2025, when the source looks short of strokes over Africa and Europe. Part 4 compares the years over a wide box of Central America
and the seas beside it, as for Nicaragua, because Panama's northern neighbours found this grid falling towards 2024-2025.
The figures for the country use the 0.25 degree cells whose centre is inside Panama (101 cells; two of the four islands have
none, see test.py)."""
import os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import BOX, read
import wglc
import sides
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


pa = inside('PA')
area = KM2[pa].sum()
d = n[:, pa].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Panama:', int(pa.sum()), '| their area, km2:', round(area))
print('days in the file:', len(days), days[0], 'to', days[-1], '| days missing in between:', (days[-1] - days[0]).days + 1 - len(days))
print('days with no stroke in the whole country:', int((d.sum(1) == 0).sum()), '| fewest on a day:', int(d.sum(1).min()), '| most:', int(d.sum(1).max()), 'on', days[int(d.sum(1).argmax())])
print('all counts whole numbers:', bool((n == n.round()).all()), '| negative counts:', int((n < 0).sum()), '| largest count in one cell on one day inside Panama:', int(d.max()))
yr = np.array([x.year for x in days]); mo = np.array([x.month for x in days])
z = d.sum(1) == 0
print('days with no stroke in the whole country, by calendar month:', [int((z & (mo == m)).sum()) for m in range(1, 13)])
out = n.sum((1, 2)) - d.sum(1)                              # the rest of the box: neighbours and sea
print('days with no stroke in Panama from May to November (the rainy season), with the strokes that day in the rest of the box read and in Panama the day before and after:',
      [(str(days[k]), int(out[k]), int(d[k - 1].sum()), int(d[k + 1].sum()) if k + 1 < len(days) else None) for k in np.nonzero(z & (mo >= 5) & (mo <= 11))[0]])
print('fewest strokes on a day, by calendar month:', [int(d[mo == m].sum(1).min()) for m in range(1, 13)])
print('ground strokes, total:', int(d.sum()), '| per km2 a year:', round(d.sum() / 7 / area, 2))
print('per km2 by year:', {int(y): round(float(d[yr == y].sum() / area), 2) for y in range(2019, 2026)})
print('share of the strokes in each calendar month:', np.round([d[mo == m].sum() / d.sum() for m in range(1, 13)], 3))
tot = n.sum(0) / 7 / KM2
for k in np.argsort(np.where(pa, tot, 0).ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| with fewer than 0.01 per km2 a year:', int((tot[pa] < .01).sum()),
      '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[pa], [5, 50, 95]), 2))
e = pa & (n.sum(0) == 0)
if e.any():
    print('the cells with no stroke: latitudes', round(float(Y[e].min()), 3), 'to', round(float(Y[e].max()), 3), '| longitudes', round(float(X[e].min()), 3), 'to', round(float(X[e].max()), 3))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, pa]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))
print('the same on the logarithm of strokes per km2 + 0.01 (so the dark cells count as much as the bright ones):',
      np.round([np.corrcoef(np.log(by[k] / KM2[pa] + .01), np.log(by.sum(0) / 7 / KM2[pa] + .01))[0, 1] for k in range(7)], 2))

# Regions by cell centre. First the side of the isthmus: nearer the Pacific or nearer the Caribbean (sides.py, worked out on a
# wide grid so that the oceans can be told apart by the land between them). Then three bands cut by two straight lines of
# longitude, typed in by hand: the west (west of 80.5 W: Chiriqui, Bocas del Toro, most of Veraguas), the middle (80.5 W to
# 78.5 W: Azuero, the Canal and Panama City) and the east (east of 78.5 W: Darien and Guna Yala). The lines are rough and only
# there to see whether either network sees one part worse, not to draw the provinces.
WS, WN, WW, WE = 1.0, 15.0, -92.0, -72.0
X2, Y2 = np.meshgrid(np.arange(WW, WE, .25) + .125, np.arange(WS, WN, .25) + .125)
land2 = sides.land_mask(X2, Y2, BORDERS)
pac2, car2 = sides.oceans(X2, Y2, land2)
i0, j0 = int(round((S[0] - WS) * 4)), int(round((W[0] - WW) * 4))
sl = (slice(i0, i0 + len(S)), slice(j0, j0 + len(W)))
pa2 = np.zeros(X2.shape, bool)
pa2[sl] = pa
ps2, cs2 = sides.side(X2, Y2, pa2, pac2, car2)
pside, cside = ps2[sl], cs2[sl]
REG = []
for band, m in (('the west, west of 80.5 W', X < -80.5), ('the middle, 80.5 W to 78.5 W', (X >= -80.5) & (X < -78.5)), ('the east, east of 78.5 W', X >= -78.5)):
    REG += [(f'{band}, Pacific side', m & pside), (f'{band}, Caribbean side', m & cside)]
REG = [('the Pacific side, all', pside), ('the Caribbean side, all', cside)] + REG
lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., pa], G[..., pa]
print('PART 2. 2019-2025 inside Panama: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 2))
print('the same over the whole box read (Panama and parts of Costa Rica, Colombia and the sea), FLASHMAP:', np.round(F.sum(axis=(1, 2, 3)) / KM2.sum(), 2), '| WGLC:', np.round(G.sum(axis=(1, 2, 3)) / KM2.sum(), 2))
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
print('cells inside Panama with no WGLC stroke in seven years:', int((G.sum(axis=(0, 1))[pa] == 0).sum()))
for lab, t in (('FLASHMAP', tot), ('WGLC', gt)):
    print(f'darkest cells in {lab}:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(tot[i, j]), 3), round(float(gt[i, j]), 3))
                                       for i, j in [divmod(int(k), X.shape[1]) for k in np.argsort(np.where(pa, t, 1e9).ravel())[:5]]], '(FLASHMAP, WGLC per km2 a year)')
for lab, t in (('FLASHMAP', tot), ('WGLC', gt)):
    print(f'busiest cells in {lab}:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(tot[i, j]), 2), round(float(gt[i, j]), 2))
                                       for i, j in [divmod(int(k), X.shape[1]) for k in np.argsort(np.where(pa, t, -1).ravel())[::-1][:5]]], '(FLASHMAP, WGLC per km2 a year)')
for name, m in REG:
    m = m & pa
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / a:.2f} per km2 a year, WGLC {gm.sum() / 7 / a:.3f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fm.ravel(), gm.ravel())[0, 1]:.2f}')
print('cells on neither side:', int((pa & ~pside & ~cside).sum()))
# Where does WGLC see Panama better or worse? Its share of FLASHMAP in each cell, over seven years, in cells with at least 1 stroke
# per km2 a year in FLASHMAP (below that the share is mostly noise).
ok = pa & (tot >= 1)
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
    print(f'{y}, strokes per day in Panama, 1-20 October: {dd[:20].mean():.0f}, 21-31 October: {dd[20:31].mean():.0f}, November: {dd[31:61].mean():.0f}, December: {dd[61:].mean():.0f}')

# Part 4. Panama's northern neighbours found this grid falling towards 2024-2025 while WGLC stayed level. Is that so over a wide box
# of Central America and the seas beside it (92 W to 77 W, 7 N to 18 N, the box used for Nicaragua), and over Panama's own box?
CA = -92.0, 7.0, -77.0, 18.0
S3, W3, days3, n3 = read(sys.argv[1], box=CA)
yr3 = np.array([x.year for x in days3])
fy = np.array([n3[yr3 == y].sum() for y in range(2019, 2026)])
del n3
_, _, months3, w3, _ = wglc.read(sys.argv[2], box=CA)
gy = w3.reshape(len(months3) // 12, -1).sum(1)[2019 - months3[0][0]:2026 - months3[0][0]]
print('PART 4. wide box of Central America, 92 W to 77 W, 7 N to 18 N, millions of strokes by year, FLASHMAP:', np.round(fy / 1e6, 2), '| WGLC:', np.round(gy / 1e6, 2), '| WGLC share:', np.round(gy / fy, 3))
print('Panama alone, millions by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / 1e6, 3), '| WGLC:', np.round(g.sum(axis=(1, 2)) / 1e6, 3))
print('2024-2025 against 2019-2023, mean per year, Panama: FLASHMAP', round(float(f[5:].sum() / 2 / (f[:5].sum() / 5)), 3), '| WGLC', round(float(g[5:].sum() / 2 / (g[:5].sum() / 5)), 3),
      '| wide box: FLASHMAP', round(float(fy[5:].mean() / fy[:5].mean()), 3), '| WGLC', round(float(gy[5:].mean() / gy[:5].mean()), 3))
for name, m in REG[:2]:
    m = m & pa
    print(f'{name}, per km2 by year, FLASHMAP:', np.round(F[..., m].sum(axis=(1, 2)) / KM2[m].sum(), 2), '| WGLC:', np.round(G[..., m].sum(axis=(1, 2)) / KM2[m].sum(), 2))
