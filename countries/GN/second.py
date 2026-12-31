"""Guinea: repeat the level-5 test in a second network, WGLC (Kaplan and Lau, from WWLLN).
Needs netCDF4, numpy and matplotlib.
usage: python3 second.py WGLC_FILE FLASHMAP_FILE
WGLC is monthly strokes (cloud and ground together, scaled up by its authors for the strokes
WWLLN misses) per km2 per day on 5-minute cells, 2010-2025, CC BY-SA 4.0 followed:
https://zenodo.org/records/20277101 . It is summed onto the same 0.25 degree cells test.py uses
(each quarter-degree cell holds 3 x 3 five-minute cells), and every comparison is repeated on
the same years, 2019-2025, and on WGLC's longer 2010-2025 record. The FLASHMAP file is read
only to print WGLC's share of FLASHMAP's ground strokes by band, year and month, and the cell
rank correlation between the networks. Nothing from WGLC is in the map."""
import csv, datetime as D, math, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from fetch import read
import netCDF4

BOX = -15.5, 7.0, -7.5, 13.0
south, west, days, cube = read(sys.argv[2], BOX)
X, Y = np.meshgrid(west + .125, south + .125)
mask = np.zeros(X.shape, bool)
for ring in BORDERS['GN']['rings']:
    mask |= Path(ring).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
cells = np.argwhere(mask)
latc, lonc = south[cells[:, 0]] + .125, west[cells[:, 1]] + .125


def cell_area(s, step=.25):
    return 6371.0088 ** 2 * math.radians(step) * (math.sin(math.radians(s + step / 2))
                                                  - math.sin(math.radians(s - step / 2)))


ar = np.array([cell_area(s + .125) for s in south[cells[:, 0]]])
flash_daily = cube[:, mask].astype(float)
flash_years = np.array([d.year for d in days]); flash_months = np.array([d.month for d in days])

ds = netCDF4.Dataset(sys.argv[1])
wla, wlo = np.array(ds['lat'][:], float), np.array(ds['lon'][:], float)
wt = [D.date(2010, 1, 1) + D.timedelta(days=int(x)) for x in ds['time'][:]]
rows = [r for r, c in enumerate(wla) if south[0] <= c < south[-1] + .25]
cols = [c for c, x in enumerate(wlo) if west[0] <= x < west[-1] + .25]
density = np.ma.filled(ds['density'][:, rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1], 0).astype(float)
density[density < 0] = 0
ds.close()
a5 = np.array([cell_area(c, 1 / 12) for c in wla[rows]])
mdays = np.array([(D.date(t.year + (t.month == 12), t.month % 12 + 1, 1) - t).days for t in wt], float)
counts = density * a5[None, :, None] * mdays[:, None, None]
ny, nx = len(south), len(west)
counts = counts[:, :ny * 3, :nx * 3].reshape(len(wt), ny, 3, nx, 3).sum(axis=(2, 4))
monthly = counts[:, mask]
wy = np.array([t.year for t in wt]); wm = np.array([t.month for t in wt])

pos = {tuple(c): k for k, c in enumerate(cells)}
border = np.array([any((i + di, j + dj) not in pos for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)))
                   for i, j in cells])
elev = {}
for r in csv.DictReader(open(os.path.join(HERE, 'elevation.csv'))):
    elev[(float(r['lat_south']), float(r['lon_west']))] = float(r['mean_elev_m'])
emean = np.full(len(cells), np.nan)
for k, (i, j) in enumerate(cells):
    vals = [elev.get((round(south[i] + a / 10, 1), round(west[j] + b / 10, 1)))
            for a in range(2) for b in range(2)]
    vals = [v for v in vals if v is not None]
    if vals:
        emean[k] = np.mean(vals)
have_elev = np.isfinite(emean)


def dist(lat, lon):
    return 2 * 6371 * np.arcsin(np.sqrt(np.sin(np.radians(latc - lat) / 2) ** 2
                                        + math.cos(math.radians(lat)) * np.cos(np.radians(latc))
                                        * np.sin(np.radians(lonc - lon) / 2) ** 2))


G = {}
for lo, hi in [(7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13)]:
    G[f'lat {lo}-{hi}'] = (latc >= lo) & (latc < hi)
G['south under 9 N'] = latc < 9
G['north at least 11 N'] = latc >= 11
for lo, hi in [(-15, -14), (-14, -13), (-13, -12), (-12, -11), (-11, -10), (-10, -9), (-9, -7)]:
    G[f'lon {lo} to {hi}'] = (lonc >= lo) & (lonc < hi)
G['west, west of 12.5 W'] = lonc < -12.5
G['west-north, west of 12.5 W and at least 10.5 N'] = (lonc < -12.5) & (latc >= 10.5)
G['west-south, west of 12.5 W and under 10.5 N'] = (lonc < -12.5) & (latc < 10.5)
G['Basse Guinee approx, west of 12.5 W and under 11 N'] = (lonc < -12.5) & (latc < 11)
G['Boke-Gaoual country, 10.5-12 N, 14.75-13 W'] = (latc >= 10.5) & (latc < 12) & (lonc >= -14.75) & (lonc < -13)
G['Fouta Djallon box, at least 10 N, 13.5-11 W'] = (latc >= 10) & (lonc >= -13.5) & (lonc < -11)
G['Fouta high ground, box and at least 600 m'] = G['Fouta Djallon box, at least 10 N, 13.5-11 W'] & (emean >= 600)
G['rest of the Fouta box'] = G['Fouta Djallon box, at least 10 N, 13.5-11 W'] & ~(emean >= 600)
G['Haute Guinee box, at least 9.5 N, east of 10.5 W'] = (latc >= 9.5) & (lonc >= -10.5)
G['Guinee Forestiere box, under 9 N, east of 10.5 W'] = (latc < 9) & (lonc >= -10.5)
G['Mount Nimba country, 7-8.25 N, 8.75-8 W'] = (latc >= 7) & (latc < 8.25) & (lonc >= -8.75) & (lonc < -8)
G['border strip'] = border
for lo, hi in [(0, 100), (100, 200), (200, 400), (400, 600), (600, 800), (800, 1000)]:
    G[f'elev {lo}-{hi} m'] = have_elev & (emean >= lo) & (emean < hi)
G['elev at least 1000 m'] = have_elev & (emean >= 1000)
for th in (200, 400, 600, 800):
    G[f'elev at least {th} m'] = have_elev & (emean >= th)
    G[f'elev under {th} m'] = have_elev & (emean < th)
for name, la, lo in [('Conakry', 9.51, -13.71), ('Boke', 10.94, -14.29), ('Kindia', 10.06, -12.87),
                     ('Labe', 11.32, -12.28), ('Mamou', 10.38, -12.09), ('Faranah', 10.04, -10.74),
                     ('Kankan', 10.38, -9.31), ('Siguiri', 11.42, -9.17),
                     ('Kissidougou', 9.19, -10.10), ('Nzerekore', 7.76, -8.82)]:
    G[name + ' country, within 40 km'] = dist(la, lo) <= 40

COMPARISONS = []
for name in G:
    if name.startswith('elev under') or name == 'rest of the Fouta box':
        continue
    if name == 'elev at least 1000 m' or (name.startswith('elev ') and 'at least' not in name):
        COMPARISONS.append((name + ', against under 200 m', name, 'elev under 200 m', None))
    elif name.startswith('elev at least'):
        COMPARISONS.append((name + f", against under {name.split()[3]} m", name,
                            f"elev under {name.split()[3]} m", None))
    else:
        COMPARISONS.append((name + ', against the rest', name, None, None))
COMPARISONS += [
    ('south under 9 N, against north at least 11 N', 'south under 9 N', 'north at least 11 N', None),
    ('west-north, against west-south', 'west-north, west of 12.5 W and at least 10.5 N',
     'west-south, west of 12.5 W and under 10.5 N', None),
    ('Fouta high ground, against the rest of the Fouta box',
     'Fouta high ground, box and at least 600 m', 'rest of the Fouta box', None),
]
SEASONS = {'dry November-April': [11, 12, 1, 2, 3, 4], 'monsoon June-September': [6, 7, 8, 9],
           'peak July-August': [7, 8], 'May': [5], 'October': [10],
           'December-February': [12, 1, 2], 'March-May': [3, 4, 5], 'September-November': [9, 10, 11]}
for sname, ms in SEASONS.items():
    for gname in ['south under 9 N', 'north at least 11 N', 'west, west of 12.5 W',
                  'Fouta Djallon box, at least 10 N, 13.5-11 W',
                  'Guinee Forestiere box, under 9 N, east of 10.5 W',
                  'Haute Guinee box, at least 9.5 N, east of 10.5 W', 'elev at least 400 m']:
        COMPARISONS.append((f'{gname}, {sname}', gname,
                            'elev under 400 m' if gname.startswith('elev') else None, ms))


def ratio(mat, sel, other):
    return (mat[:, sel].sum() / ar[sel].sum()) / (mat[:, other].sum() / ar[other].sum())


same = monthly[wy >= 2019]
print(f'WGLC cells {len(cells)} strokes 2019-2025 {same.sum():.0f} density {same.sum() / (ar.sum() * 7):.3f} '
      f'per km2 a year; 2010-2025 {monthly.sum():.0f} density {monthly.sum() / (ar.sum() * 16):.3f}')
print(f'WGLC share of FLASHMAP ground strokes 2019-2025 {same.sum() / flash_daily.sum():.3f}')
rank = lambda a: np.argsort(np.argsort(a))
print(f'cell rank correlation with FLASHMAP {np.corrcoef(rank(flash_daily.sum(0) / ar), rank(same.sum(0) / ar))[0, 1]:.2f}')
wdens = same.sum(0) / (ar * 7); k = int(np.argmax(wdens))
print(f'WGLC busiest cell centre {latc[k]:.3f} N {-lonc[k]:.3f} W density {wdens[k]:.3f}')
print('WGLC strokes by year', {int(y): round(monthly[wy == y].sum()) for y in range(2010, 2026)})
print('WGLC share of FLASHMAP by year',
      {int(y): round(monthly[wy == y].sum() / flash_daily[flash_years == y].sum(), 3) for y in range(2019, 2026)})
print('WGLC share of FLASHMAP by month',
      {int(m): round(monthly[(wy >= 2019) & (wm == m)].sum() / flash_daily[flash_months == m].sum(), 3)
       for m in range(1, 13)})
for name in ['west, west of 12.5 W', 'south under 9 N', 'north at least 11 N',
             'Fouta Djallon box, at least 10 N, 13.5-11 W', 'elev at least 400 m', 'border strip']:
    sel = G[name]
    print(f'WGLC share in {name}: {same[:, sel].sum() / flash_daily[:, sel].sum():.3f}; '
          f'in the rest {same[:, ~sel].sum() / flash_daily[:, ~sel].sum():.3f}')
print()
for label, gname, oname, ms in COMPARISONS:
    sel = G[gname]; other = ~sel if oname is None else G[oname]
    if gname.startswith('elev') or (oname or '').startswith('elev'):
        sel, other = sel & have_elev, other & have_elev
    m_same = np.ones(len(wt), bool) if ms is None else np.isin(wm, ms)
    a = ratio(monthly[m_same & (wy >= 2019)], sel, other)
    b = ratio(monthly[m_same], sel, other)
    print(f'{label}: WGLC same years {a:.2f}, longer 2010-2025 {b:.2f}')
