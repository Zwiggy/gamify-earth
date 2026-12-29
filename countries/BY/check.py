"""Belarus: check the map's source against itself and two other networks. Needs netCDF4, numpy, matplotlib.
usage: python3 check.py FLASHMAP_FILE WGLC_FILE fmi-2019.csv ... fmi-2025.csv
  FLASHMAP_FILE  the file fetch.py keeps          WGLC_FILE  wglc_timeseries_05m_monthly.nc, https://zenodo.org/records/20277101
  fmi-*.csv      what fmi.py writes, May to September
All three are put on FLASHMAP's cells of 0.25 degree. Three by three WGLC cells make one."""
import calendar, csv, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
import netCDF4
from common import BORDERS
from fetch import BOX, read
S, W, days, n = read(sys.argv[1])
X, Y = np.meshgrid(W + .125, S + .125)
KM2 = 27.8 ** 2 * np.cos(np.radians(Y))
by = np.zeros(X.shape, bool)
for r in BORDERS['BY']['rings']:
    by |= Path(r).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
area = KM2[by].sum(); d = n[:, by].astype(float)
yr, mo = np.array([x.year for x in days]), np.array([x.month for x in days])
R = lambda a, k=2: [float(round(float(v), k)) for v in a]
print('cells', int(by.sum()), 'km2', round(area), '| days', len(days), days[0], days[-1], '| whole numbers', bool((n == n.round()).all()), '| negative', int((n < 0).sum()))
print('ground strokes', int(d.sum()), '| per km2 a year', round(d.sum() / 7 / area, 2), '| by year', R(d[yr == y].sum() / area for y in range(2019, 2026)))
print('share by calendar month %', R((100 * d[mo == m].sum() / d.sum() for m in range(1, 13)), 1))
print('days without a stroke, May to September:', int(((d.sum(1) == 0) & (mo >= 5) & (mo <= 9)).sum()), 'of', int(((mo >= 5) & (mo <= 9)).sum()), '| busiest day', days[int(d.sum(1).argmax())], int(d.sum(1).max()))
print('October to December by year, per km2:', R((d[(yr == y) & (mo >= 10)].sum() / area for y in range(2019, 2026)), 3))
t = n.sum(0) / 7 / KM2
print('percentiles 5, 50, 95 per km2 a year', R(np.percentile(t[by], [5, 50, 95])), '| empty cells', int((d.sum(0) == 0).sum()))
for k in np.argsort(np.where(by, t, -1).ravel())[::-1][:3]:
    i, j = divmod(int(k), X.shape[1]); print(f'  bright cell centre {Y[i, j]:.3f} N {X[i, j]:.3f} E {t[i, j]:.2f}')
one = np.array([n[yr == y].sum(0)[by] for y in range(2019, 2026)])
print('each year against the seven-year map, correlation', R(np.corrcoef(o, one.sum(0))[0, 1] for o in one))

ds = netCDF4.Dataset(sys.argv[2]); la, lo = np.array(ds['lat'][:]), np.array(ds['lon'][:])
i, j = np.where((la > BOX[1]) & (la < BOX[3]))[0], np.where((lo > BOX[0]) & (lo < BOX[2]))[0]
tt = netCDF4.num2date(ds['time'][:], ds['time'].units); k = [a for a, z in enumerate(tt) if 2019 <= z.year <= 2025]
q = np.ma.filled(ds['density'][k[0]:k[-1] + 1, i[0]:i[-1] + 1, j[0]:j[-1] + 1], 0).astype(float)
q *= np.array([calendar.monthrange(tt[a].year, tt[a].month)[1] for a in k])[:, None, None] * ((111.195 / 12) ** 2 * np.cos(np.radians(la[i])))[None, :, None]
G = q.reshape(7, 12, len(S), 3, len(W), 3).sum((3, 5))
F = np.zeros_like(G)
for a in range(len(days)):
    F[yr[a] - 2019, mo[a] - 1] += n[a]
print('WGLC: per km2 a year', round(G[..., by].sum() / 7 / area, 2), '| share of FLASHMAP', round(G[..., by].sum() / F[..., by].sum(), 2), '| by year', R(G[..., by].sum((1, 2)) / F[..., by].sum((1, 2))), '| by month', R(G[..., by].sum((0, 2)) / F[..., by].sum((0, 2))))
M = np.zeros(X.shape)
for p in sys.argv[3:]:
    for r in csv.DictReader(open(p)):
        if r['kind'] == 'ground':
            a, b = int((float(r['lat']) - S[0]) * 4), int((float(r['lon']) - W[0]) * 4)
            if float(r['lat']) >= S[0] and float(r['lon']) >= W[0] and a < len(S) and b < len(W):
                M[a, b] += 1
f, g = F[:, 4:9].sum((0, 1)), G[:, 4:9].sum((0, 1))
print('correlation over the cells, all months, FLASHMAP and WGLC', round(np.corrcoef(F.sum((0, 1))[by], G.sum((0, 1))[by])[0, 1], 2), '| May to September, FLASHMAP and FMI', round(np.corrcoef(f[by], M[by])[0, 1], 2))
print('\nMay to September 2019-2025, for one FLASHMAP ground stroke\n| Part of the country | Cells | WGLC | FMI |\n|---|---|---|---|')
for name, m in (('north-west', (Y >= 54) & (X < 28)), ('north-east', (Y >= 54) & (X >= 28)), ('middle west', (Y >= 52.75) & (Y < 54) & (X < 28)), ('middle east', (Y >= 52.75) & (Y < 54) & (X >= 28)),
                ('south-west', (Y < 52.75) & (X < 28)), ('south-east', (Y < 52.75) & (X >= 28))):
    m = m & by; print(f'| {name} | {m.sum()} | {g[m].sum() / f[m].sum():.2f} | {M[m].sum() / f[m].sum():.2f} |')
