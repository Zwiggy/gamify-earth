"""The Bahamas: do the islands stand out in a second network too? Added in review. Needs netCDF4, numpy, matplotlib.
usage: python3 second.py wglc_timeseries_05m_monthly.nc
The file is WGLC (Kaplan and Lau, CC BY-SA 4.0), https://zenodo.org/records/20277101 : strokes per month on cells of 1/12 degree,
from the worldwide WWLLN radio network, 2010-2025. The same method as test.py: add up the cells whose centre is on the island,
slide its outline about 30 to 90 km to every place where it lies wholly on open sea, and add up again. The range (95 %) comes from
resampling the 16 years 2,000 times. The sizes of the cells differ by less than 2 % between the places compared, and this is not corrected."""
import json, os, sys
import numpy as np
from matplotlib.path import Path
import netCDF4
HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(HERE + '/../../data/borders.json'))
ds = netCDF4.Dataset(sys.argv[1])
lat, lon = np.array(ds['lat'][:]), np.array(ds['lon'][:])
i, j = np.where((lat > 22.5) & (lat < 28.3))[0], np.where((lon > -80.6) & (lon < -74.4))[0]
D = np.ma.filled(ds['density'][:, i[0]:i[-1] + 1, j[0]:j[-1] + 1], 0).astype(float)
F = D.reshape(-1, 12, D.shape[1], D.shape[2]).sum(1)          # per year
X, Y = np.meshgrid(lon[j], lat[i])
P = np.c_[X.ravel(), Y.ravel()]
RNG = np.random.default_rng(1)


def land(codes, grow=0.0):
    m = np.zeros(len(P), bool)
    for c in codes:
        for r in B[c]['rings']:
            m |= Path(r).contains_points(P, radius=grow) | Path(r).contains_points(P, radius=-grow)
    return m.reshape(X.shape)


bs, any_land = land(['BS']), land(['BS', 'US', 'CU'], 0.08)
moves = [(a, b) for a in range(-10, 11) for b in range(-10, 11) if 3.6 <= (a * a + b * b) ** .5 <= 9.7]
print('| Island cells | Cells | Times the sea around, WGLC | Range | Sea positions used | Highest of them |\n|---|---|---|---|---|---|')
for name, w, s, e, n in (('Andros', -78.6, 23.6, -77.4, 25.3), ('Abaco', -77.7, 25.8, -76.9, 27.0), ('Grand Bahama', -79.1, 26.4, -77.75, 26.8),
                         ('Eleuthera, Cat Island, Exuma and Long Island', -76.9, 23.5, -74.8, 25.6)):
    m = bs & (X >= w) & (X <= e) & (Y >= s) & (Y <= n)
    Q = np.argwhere(m); obs, S = F[:, m].sum(1), []
    for a, b in moves:
        q = Q + (a, b)
        if q.min() < 0 or (q >= m.shape).any() or any_land[q[:, 0], q[:, 1]].any():
            continue
        S.append(F[:, q[:, 0], q[:, 1]].sum(1))
    S = np.array(S); exp = S.mean(0); k = RNG.multinomial(len(F), np.full(len(F), 1 / len(F)), 2000)
    lo, hi = np.percentile((k @ obs) / (k @ exp), [2.5, 97.5])
    print(f'| {name} | {m.sum()} | {obs.sum() / exp.sum():.2f} | {lo:.2f}-{hi:.2f} | {len(S)} | {S.sum(1).max() / exp.sum():.2f} |', flush=True)
