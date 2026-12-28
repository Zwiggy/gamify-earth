"""Uganda: check the FLASHMAP grid against itself and against a second network. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE lakes.geojson
  FLASHMAP_FILE  the file fetch.py keeps
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): strokes per
                 month on 5 arc-minute cells from the WWLLN network. Download it once from that record.
  lakes.geojson  Natural Earth's lakes, 1:10 million (public domain), for the outlines of the lakes:
                 https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_lakes.geojson
Uganda's border in this project takes in Uganda's parts of Lakes Victoria, Albert and Edward and all of Lake Kyoga, so the
country's cells include lake cells. Uganda has no sea.
Part 1 looks at the grid alone: days, years, months, the busiest cells. Part 2 puts WGLC on the same 0.25 degree cells
(three by three WGLC cells make one) and compares 2019-2025 by year, by calendar month and by region. Part 3 looks at the
end of 2025, when the source seems short of strokes over Africa."""
import json, os, sys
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


ug = inside(BORDERS['UG']['rings'])
LAKES = {}                                                   # cells whose centre is on each big lake (Natural Earth's outline)
for f in json.load(open(sys.argv[3]))['features']:
    if f['properties'].get('name') in ('Lake Victoria', 'Lake Albert', 'Lake Kyoga', 'Lake Kwania', 'Lake Edward'):
        geo = f['geometry']
        LAKES[f['properties']['name']] = inside([p[0] for p in ([geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates'])])
lake = np.any(list(LAKES.values()), axis=0)
area = KM2[ug].sum()
d = n[:, ug].astype(float)                                   # day x cell, inside the country
print('PART 1. cells with their centre inside Uganda:', int(ug.sum()), '| their area, km2:', round(area), '| of them on a big lake:', int((ug & lake).sum()), round(KM2[ug & lake].sum()), 'km2')
others = {cc: inside(BORDERS[cc]['rings']) for cc in ('KE', 'TZ', 'CD', 'RW', 'SS')}
for name, m in LAKES.items():
    print(f'{name}: cells with their centre on it {int(m.sum())} in the box read | inside Uganda\'s border {int((m & ug).sum())}', end=' | ')
    for cc, o in others.items():
        if (m & o).any():
            print(f'{cc} {int((m & o).sum())}', end=' ')
    print(f'| in no country {int((m & ~ug & ~np.any(list(others.values()), axis=0)).sum())}')
over = ug & np.any([inside(b['rings']) for c, b in BORDERS.items() if c != 'UG'], axis=0)
print('cells inside Uganda\'s border that are also inside another country\'s border:', int(over.sum()))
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
for k in np.argsort(np.where(ug, tot, 0).ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.1f} per km2 a year, on a lake: {bool(lake[i, j])}')
for k in np.argsort(np.where(ug, tot, 1e9).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'darkest cells: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, {tot[i, j]:.2f} per km2 a year')
print('cells inside the country with no stroke in seven years:', int((d.sum(0) == 0).sum()), '| percentiles 5, 50, 95 of strokes per km2 a year:', np.round(np.percentile(tot[ug], [5, 50, 95]), 2))
by = np.array([n[yr == y].sum(0) for y in range(2019, 2026)])[:, ug]
print('correlation of each year\'s map with the seven-year map:', np.round([np.corrcoef(by[k], by.sum(0))[0, 1] for k in range(7)], 2))

lat, lon, months, w, _ = wglc.read(sys.argv[2], box=BOX)
assert abs(lat[0] - S[0] - 1 / 24) < 1e-6 and abs(lon[0] - W[0] - 1 / 24) < 1e-6   # three by three WGLC cells make one cell here
G = w.reshape(len(months) // 12, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))
first = months[0][0]
G = G[2019 - first:2026 - first]
F = np.zeros((7, 12) + X.shape)
for k in range(len(days)):
    F[yr[k] - 2019, mo[k] - 1] += n[k]
f, g = F[..., ug], G[..., ug]
print('PART 2. 2019-2025 inside Uganda: FLASHMAP', round(f.sum() / 7 / area, 2), 'ground strokes per km2 a year; WGLC', round(g.sum() / 7 / area, 2), '| share', round(float(g.sum() / f.sum()), 3))
print('per km2 by year, FLASHMAP:', np.round(f.sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g.sum(axis=(1, 2)) / area, 2))
print('WGLC as a share of FLASHMAP, by year:', np.round(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2)), 3))
print('January to October only, per km2 by year, FLASHMAP:', np.round(f[:, :10].sum(axis=(1, 2)) / area, 2), '| WGLC:', np.round(g[:, :10].sum(axis=(1, 2)) / area, 3),
      '| share:', np.round(g[:, :10].sum(axis=(1, 2)) / f[:, :10].sum(axis=(1, 2)), 3))
print('the whole box read (Uganda and parts of its neighbours and the lakes), per km2 by year, FLASHMAP:', np.round(F.sum(axis=(1, 2, 3)) / KM2.sum(), 2),
      '| WGLC:', np.round(G.sum(axis=(1, 2, 3)) / KM2.sum(), 3))
print('WGLC as a share of FLASHMAP by calendar month:', np.round(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2)), 3))
print('share of the year in each month, FLASHMAP:', np.round(f.sum(axis=(0, 2)) / f.sum(), 3))
print('share of the year in each month, WGLC:', np.round(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2), '| by year:', np.round([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)], 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
gt = G.sum(axis=(0, 1)) / 7 / KM2
for k in np.argsort(np.where(ug, gt, 1e9).ravel())[:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'quietest cells in WGLC: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, WGLC {gt[i, j]:.2f}, FLASHMAP {tot[i, j]:.2f} per km2 a year')
for k in np.argsort(np.where(ug, gt, 0).ravel())[::-1][:5]:
    i, j = divmod(int(k), X.shape[1])
    print(f'busiest cells in WGLC: centre {Y[i, j]:.3f} N {X[i, j]:.3f} E, WGLC {gt[i, j]:.2f}, FLASHMAP {tot[i, j]:.2f} per km2 a year')

# Regions by cell centre, in this order; a cell goes to the first that fits. The lakes are the cells inside Uganda's border
# whose centre is on the lake (Natural Earth's outline). The shore is the land within 50 km of a Lake Victoria cell's centre.
# The rest is split by simple lines of latitude and longitude, drawn by hand; they are rough areas, not regions of the
# government. The north-east (Karamoja) and the south-west are the dark areas the map shows.
dvic = np.full(X.shape, 1e9)                                   # km from each cell centre to the nearest Lake Victoria cell centre
for y, x in zip(Y[LAKES['Lake Victoria']], X[LAKES['Lake Victoria']]):
    dvic = np.minimum(dvic, np.hypot((Y - y) * 111.19, (X - x) * 111.19 * np.cos(np.radians(y))))
REG = [('Lake Victoria, Uganda\'s part', LAKES['Lake Victoria']), ('Lakes Albert, Kyoga, Kwania and Edward, Uganda\'s parts', lake),
       ('the land within 50 km of Lake Victoria', dvic <= 50),
       ('the north-east, Karamoja (east of 33.5 E, north of 1.5 N)', (X > 33.5) & (Y > 1.5)),
       ('the east, Mount Elgon (east of 33.5 E)', X > 33.5),
       ('the north (north of 2 N)', Y > 2), ('the south-west (south of 0.5 N, west of 31.5 E)', (Y < .5) & (X < 31.5)),
       ('the centre and the west by Lake Albert', np.ones(X.shape, bool))]
sh = G.sum(axis=(0, 1)) / np.maximum(F.sum(axis=(0, 1)), 1)
left = ug.copy()
RM = {}
for name, r in REG:
    m = r & left
    left &= ~m
    RM[name] = m
    a = KM2[m].sum()
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)                # year x month
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {fm.sum() / 7 / a:.2f} per km2 a year, WGLC {gm.sum() / 7 / a:.2f}, share {gm.sum() / fm.sum():.3f}'
          f' | share by year {np.round(gm.sum(1) / fm.sum(1), 3)} | busiest month FLASHMAP {int(fm.sum(0).argmax()) + 1}, WGLC {int(gm.sum(0).argmax()) + 1}'
          f' | correlation of the 84 monthly totals {np.corrcoef(fm.ravel(), gm.ravel())[0, 1]:.2f}')
print('cells left over:', int(left.sum()))
# On Lake Victoria (Tanzania's part) the two networks' seasons agreed least. Month by month here, and October to December by year.
for name in ('Lake Victoria, Uganda\'s part', 'the land within 50 km of Lake Victoria', 'the north (north of 2 N)'):
    m = RM[name]
    fm, gm = F[..., m].sum(2), G[..., m].sum(2)
    print(f'{name}: share of the year in each month, FLASHMAP {np.round(fm.sum(0) / fm.sum(), 3)} | WGLC {np.round(gm.sum(0) / gm.sum(), 3)}')
    print(f'{name}: October to December per km2 by year, FLASHMAP {np.round(fm[:, 9:].sum(1) / KM2[m].sum(), 2)} | WGLC {np.round(gm[:, 9:].sum(1) / KM2[m].sum(), 3)}'
          f' | January to March, FLASHMAP {np.round(fm[:, :3].sum(1) / KM2[m].sum(), 2)} | WGLC {np.round(gm[:, :3].sum(1) / KM2[m].sum(), 3)}')
# Where does WGLC see Uganda better or worse? Its share of FLASHMAP in each cell, over seven years.
print('WGLC share by cell: percentiles 5, 25, 50, 75, 95:', np.round(np.percentile(sh[ug], [5, 25, 50, 75, 95]), 3))
for lab, ks in (('lowest', np.argsort(np.where(ug, sh, 9).ravel())[:5]), ('highest', np.argsort(np.where(ug, sh, -9).ravel())[::-1][:5])):
    print(f'cells where WGLC\'s share is {lab}:', [(f'{Y[i, j]:.3f} N {X[i, j]:.3f} E', round(float(sh[i, j]), 3)) for i, j in [divmod(int(k), X.shape[1]) for k in ks]])
print('correlation of WGLC share with FLASHMAP density over the cells:', round(float(np.corrcoef(sh[ug], tot[ug])[0, 1]), 2),
      '| with latitude:', round(float(np.corrcoef(sh[ug], Y[ug])[0, 1]), 2), '| with longitude:', round(float(np.corrcoef(sh[ug], X[ug])[0, 1]), 2),
      '| with distance from Lake Victoria:', round(float(np.corrcoef(sh[ug], dvic[ug])[0, 1]), 2))
print(f'WGLC share on the lake cells {sh[lake & ug].mean():.3f}, on the land cells {sh[ug & ~lake].mean():.3f} (mean of cells)')
land_ug = ug & ~lake
print(f'Uganda\'s land cells only: {int(land_ug.sum())} cells, FLASHMAP {F[..., land_ug].sum() / 7 / KM2[land_ug].sum():.2f} per km2 a year, WGLC {G[..., land_ug].sum() / 7 / KM2[land_ug].sum():.2f}'
      f' | correlation of the two maps on land cells only: {np.corrcoef(F.sum(axis=(0, 1))[land_ug], G.sum(axis=(0, 1))[land_ug])[0, 1]:.2f}')
order = np.argsort(np.where(ug, tot, -1).ravel())[::-1]
for k in (10, 50, 100):
    print(f'of Uganda\'s {k} brightest cells in this grid, on a lake: {int(lake.ravel()[order[:k]].sum())}', end='; ')
    print(f'in WGLC: {int(lake.ravel()[np.argsort(np.where(ug, gt, -1).ravel())[::-1][:k]].sum())}')
# The dark north-east, strip by strip of longitude: is it dark in both networks?
for x0 in (33.5, 34.0, 34.5):
    m = land_ug & (X > x0) & (X < x0 + .5) & (Y > 1.5)
    print(f'land north of 1.5 N, {x0}-{x0 + .5} E: {int(m.sum())} cells | FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f}, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.3f}, share {G[..., m].sum() / F[..., m].sum():.3f}')
# The map shows a bright block in the north around Gulu and Amuru, and a dark south-west. Are they in both networks?
for name, m in (('the bright north block (2.5-3.5 N, 31.75-32.75 E)', land_ug & (Y > 2.5) & (Y < 3.5) & (X > 31.75) & (X < 32.75)),
                ('the dark south-west block (1 S-0.25 N, 30.25-31.5 E)', land_ug & (Y > -1) & (Y < .25) & (X > 30.25) & (X < 31.5)),
                ('all other land in Uganda', land_ug & ~(((Y > 2.5) & (Y < 3.5) & (X > 31.75) & (X < 32.75)) | ((Y > -1) & (Y < .25) & (X > 30.25) & (X < 31.5))))):
    print(f'{name}: {int(m.sum())} cells | FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f}, WGLC {G[..., m].sum() / 7 / KM2[m].sum():.3f}, share {G[..., m].sum() / F[..., m].sum():.3f}'
          f' | per km2 by year FLASHMAP {np.round(F[..., m].sum((1, 2)) / KM2[m].sum(), 2)} | WGLC {np.round(G[..., m].sum((1, 2)) / KM2[m].sum(), 2)}')

# Late 2025: the source has far fewer strokes over Africa and Europe from about 21 October 2025 than in any other year.
print('PART 3. LATE 2025. this grid, strokes per km2 in November by year:', [round(float(x), 2) for x in f[:, 10].sum(1) / area], '| December:', [round(float(x), 2) for x in f[:, 11].sum(1) / area])
print('WGLC, November by year:', [round(float(x), 3) for x in g[:, 10].sum(1) / area], '| December:', [round(float(x), 3) for x in g[:, 11].sum(1) / area])
print('WGLC as a share of this grid in November and December together, by year:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / f[:, 10:].sum((1, 2))])
print('November and December 2025 as a share of all seven years of this grid:', round(float(f[6, 10:].sum() / f.sum()), 3),
      '| the same for WGLC:', round(float(g[6, 10:].sum() / g.sum()), 3))
print('November and December of each year as a share of all seven years, this grid:', [round(float(x), 3) for x in f[:, 10:].sum((1, 2)) / f.sum()],
      '| WGLC:', [round(float(x), 3) for x in g[:, 10:].sum((1, 2)) / g.sum()])
print('October by year, this grid:', [round(float(x), 2) for x in f[:, 9].sum(1) / area], '| WGLC:', [round(float(x), 3) for x in g[:, 9].sum(1) / area])
for y in range(2019, 2026):
    o = [k for k, x in enumerate(days) if x.year == y and x.month == 10]
    print(f'October {y} inside Uganda, strokes per day on days 1-20 and 21-31:', round(float(d[o[:20]].sum() / 20)), round(float(d[o[20:]].sum() / 11)))
# Southern and central Uganda have two rainy seasons (March to May and September to November), the north one long season
# (April to October). November and December by year, north and south of 2 N, and by region.
for name, m in [('north of 2 N', ug & (Y > 2)), ('south of 2 N', ug & (Y <= 2))] + list(RM.items()):
    a = KM2[m].sum()
    print(f'{name}: {int(m.sum())} cells | November and December per km2 by year, FLASHMAP {[round(float(x), 2) for x in F[:, 10:][..., m].sum((1, 2)) / a]}'
          f' | WGLC {[round(float(x), 3) for x in G[:, 10:][..., m].sum((1, 2)) / a]} | share {[round(float(x), 3) for x in G[:, 10:][..., m].sum((1, 2)) / F[:, 10:][..., m].sum((1, 2))]}')
