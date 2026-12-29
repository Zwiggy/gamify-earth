"""Spain: check the FLASHMAP grid against two other networks. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py WGLC_FILE FLASHMAP_FILE andalusia.csv [more.csv ...]
  WGLC_FILE      wglc_timeseries_05m_monthly.nc from https://zenodo.org/records/20277101 (896 MB, CC BY-SA 4.0): a second
                 world grid, from the WWLLN network. Fetch it once, by hand or with countries/VE/fetch.py.
  FLASHMAP_FILE  the file fetch.py keeps: the source of the map
  andalusia.csv  what andalusia.py writes, all years: single flashes from Spain's own network, Andalusia only
All three are put on FLASHMAP's 0.25 degree cells (three by three WGLC cells make one).
Part 1 covers all of Spain, 2019-2025: FLASHMAP against WGLC.
Part 2 covers Andalusia only, where Spain's own network can judge both: the cells well inside the region."""
import csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
from common import BORDERS
from wglc import read
BOX = -18.5, 27.5, 4.5, 44.0   # west, south, east, north: whole quarter degrees


def flashmap(path):
    """Ground strokes per (year, month, lat, lon) for 2019-2025 in BOX, and the south and west edges of the cells."""
    import netCDF4
    ds = netCDF4.Dataset(path)
    la, lo = np.array(ds['lat'][:], float), np.array(ds['lon'][:], float)
    i, j = int(np.argmin(abs(la - BOX[1]))), int(np.argmin(abs(lo - BOX[0])))
    ny, nx = int((BOX[3] - BOX[1]) * 4), int((BOX[2] - BOX[0]) * 4)
    t = netCDF4.num2date(ds['time'][:], ds['time'].units)
    out = np.zeros((7, 12, ny, nx))
    for k in range(0, len(t), 285):                # the file is stored in blocks of 285 days
        blk = sum(np.nan_to_num(np.ma.filled(ds[v][k:k + 285, i:i + ny, j:j + nx], 0)) for v in ('CG_positive_stroke_count', 'CG_negative_stroke_count'))
        for q in range(blk.shape[0]):
            out[t[k + q].year - 2019, t[k + q].month - 1] += blk[q]
    return out, la[i:i + ny], lo[j:j + nx]


F, S, W = flashmap(sys.argv[2])
lat, lon, months, n, _ = read(sys.argv[1], box=BOX)
G = n.reshape(16, 12, len(S), 3, len(W), 3).sum(axis=(3, 5))            # WGLC on the same cells, 2010-2025
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = (111.19 * .25) ** 2 * np.cos(np.radians(Y))
es = np.zeros(X.size, bool)
for r in BORDERS['ES']['rings']:
    es |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()])
es = es.reshape(X.shape)
rnd = lambda a, k=2: np.round(a, k).tolist()

print('PART 1. All of Spain, 2019-2025: FLASHMAP against WGLC. Cells:', int(es.sum()))
f, g = F[..., es], G[9:][..., es]
print('strokes per km2 a year: FLASHMAP (ground only)', round(f.sum() / 7 / KM2[es].sum(), 2), '| WGLC', round(g.sum() / 7 / KM2[es].sum(), 2))
print('WGLC as a share of FLASHMAP, by year:', rnd(g.sum(axis=(1, 2)) / f.sum(axis=(1, 2))))
print('the same by calendar month:', rnd(g.sum(axis=(0, 2)) / f.sum(axis=(0, 2))))
print('share of the year in each month, FLASHMAP:', rnd(f.sum(axis=(0, 2)) / f.sum(), 3))
print('share of the year in each month, WGLC:    ', rnd(g.sum(axis=(0, 2)) / g.sum(), 3))
print('correlation of the two maps over the cells, by year:', rnd([np.corrcoef(f[y].sum(0), g[y].sum(0))[0, 1] for y in range(7)]), '| all years:', round(float(np.corrcoef(f.sum(axis=(0, 1)), g.sum(axis=(0, 1)))[0, 1]), 2))
print('correlation of the 84 monthly totals:', round(float(np.corrcoef(f.sum(2).ravel(), g.sum(2).ravel())[0, 1]), 2))
for name, m in (('north coast, north of 42.5 N and west of 2 W', es & (Y > 42.5) & (X < -2)), ('north-east, east of 2 W and north of 40 N', es & (X >= -2) & (Y > 40) & (X < 3.5)),
                ('centre, 6 W to 2 W, 39 to 42.5 N', es & (X >= -6) & (X < -2) & (Y > 39) & (Y <= 42.5)), ('west, west of 6 W, 37.5 to 42.5 N', es & (X < -6) & (Y > 37.5) & (Y <= 42.5)),
                ('south-east, east of 2 W, south of 40 N', es & (X >= -2) & (X < 1) & (Y <= 40)), ('south, south of 39 N, west of 2 W, mainland', es & (Y <= 39) & (Y > 35.5) & (X < -2)),
                ('Balearic Islands', es & (X > 1) & (Y < 40.2)), ('Canary Islands', es & (Y < 30))):
    print(f'  {name}: cells {int(m.sum())}, FLASHMAP {F[..., m].sum() / 7 / KM2[m].sum():.2f} per km2 a year, WGLC {G[9:][..., m].sum() / 7 / KM2[m].sum():.2f}, share {G[9:][..., m].sum() / F[..., m].sum():.2f}')

A = np.zeros((27, 12) + X.shape)                   # Andalusia: ground flashes per year 2000-2026, month, cell
for p in sys.argv[3:]:
    for r in csv.DictReader(open(p)):
        if r['kind'] == 'ground':
            i, j = int((float(r['lat']) - BOX[1]) * 4), int((float(r['lon']) - BOX[0]) * 4)
            A[int(r['time_utc'][:4]) - 2000, int(r['time_utc'][5:7]) - 1, i, j] += 1
late = A[16:].sum(axis=(0, 1))
an = es & (late >= np.percentile(late[late > 0], 25)) & (Y > 36.2) & (Y < 38.6)   # well inside the region: drops edge cells
print('\nPART 2. Andalusia only. Cells:', int(an.sum()))
a16, g16 = A[10:26][..., an], G[..., an]           # 2010-2025
print('2010-2025, per km2 a year: Andalusia ground flashes', round(a16.sum() / 16 / KM2[an].sum(), 2), '| WGLC strokes', round(g16.sum() / 16 / KM2[an].sum(), 2))
print('WGLC strokes per Andalusian ground flash, by year 2010-2025:', rnd(g16.sum(axis=(1, 2)) / a16.sum(axis=(1, 2))))
print('the same by calendar month:', rnd(g16.sum(axis=(0, 2)) / a16.sum(axis=(0, 2))))
print('correlation over the cells, 2010-2025: WGLC and Andalusia', round(float(np.corrcoef(g16.sum(axis=(0, 1)), a16.sum(axis=(0, 1)))[0, 1]), 2))
a7, g7, f7 = A[19:26][..., an], G[9:][..., an], F[..., an]
c = lambda p, q: round(float(np.corrcoef(p.sum(axis=(0, 1)), q.sum(axis=(0, 1)))[0, 1]), 2)
print('correlation over the cells, 2019-2025: WGLC and Andalusia', c(g7, a7), '| FLASHMAP and Andalusia', c(f7, a7), '| WGLC and FLASHMAP', c(g7, f7))
m = lambda p: p.sum(axis=2).ravel()
print('correlation of the 84 monthly totals: WGLC and Andalusia', round(float(np.corrcoef(m(g7), m(a7))[0, 1]), 2), '| FLASHMAP and Andalusia', round(float(np.corrcoef(m(f7), m(a7))[0, 1]), 2))
print('correlation of the 192 monthly totals 2010-2025, WGLC and Andalusia:', round(float(np.corrcoef(m(g16), m(a16))[0, 1]), 2))
print('FLASHMAP ground strokes per Andalusian ground flash, by year 2019-2025:', rnd(f7.sum(axis=(1, 2)) / a7.sum(axis=(1, 2))))
west, east = an & (X < -6), an & (X >= -3.5)
for name, D in (('Andalusia flashes', A[10:26]), ('WGLC', G), ('FLASHMAP 2019-2025', F)):
    print(f'  west of 6 W against east of 3.5 W, per km2: {name} {(D[..., west].sum() / KM2[west].sum()) / (D[..., east].sum() / KM2[east].sum()):.2f}')
