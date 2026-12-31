"""Take the faults out of Finland's daily rain, by the rules in plan.md, and write sample.csv. usage: python3 rain/FI/clean.py RAW.csv CLEAN.csv     needs numpy, pandas"""
import os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); km = lambda a, b, c, d: np.hypot((a - c) * 111.2, (b - d) * 111.2 * np.cos(np.radians(a)))
d = pd.read_csv(sys.argv[1], usecols=['id', 'name', 'lat', 'lon', 'day', 'rain_mm'], dtype={'id': str}).dropna(subset=['rain_mm']); n = len(d); d = d.drop_duplicates(['id', 'day', 'rain_mm']); two = d.duplicated(['id', 'day'], keep=False)
print(n, 'station days,', int(two.sum()), 'rows out: two stations at one place that disagree,', sorted(d[two].name.unique())); d = d[~two]; m = d.day.str[5:7].astype(int); big = d[(d.rain_mm >= 80) | ((d.rain_mm >= 30) & ~m.between(5, 9))]
D = {k: g for k, g in d[d.day.isin(big.day.unique())].groupby('day')}; out = []
for i, r in big.iterrows():
    g = D[r.day]; q = g[(g.id != r.id) & (km(r.lat, r.lon, g.lat, g.lon) < 60)]
    if len(q) >= 5 and q.rain_mm.max() < r.rain_mm / 10: out.append(i); print('  out:', r['name'], r.day, r.rain_mm, 'mm; the most within 60 km:', max(0, q.rain_mm.max()))
print(len(out), 'single days out of', len(big), 'looked at'); d = d.drop(out); d['y'] = d.day.str[:4]
Y = d.assign(r=d.rain_mm.clip(lower=0)).groupby(['id', 'y']).agg(t=('r', 'sum'), n=('r', 'size'), lat=('lat', 'last'), lon=('lon', 'last'), name=('name', 'last')).reset_index(); F = Y[Y.n >= 350]; bad = []
for y, g in F.groupby('y'):
    K = km(g.lat.values[:, None], g.lon.values[:, None], g.lat.values, g.lon.values)
    for i, r in enumerate(g.itertuples()):
        q = g.t.values[(K[i] < 150) & (np.arange(len(g)) != i)]
        if len(q) >= 3 and not .5 <= r.t / np.median(q) <= 2: bad.append((r.id, y)); print('  year out:', r.name, y, round(r.t), 'mm; around it', round(np.median(q)))
print(len(bad), 'station years out of', len(F)); d = d[~pd.MultiIndex.from_frame(d[['id', 'y']]).isin(bad)].drop(columns='y'); d.to_csv(sys.argv[2], index=False, lineterminator='\n'); print(len(d), 'station days left,', d.id.nunique(), 'stations')
s = d.sort_values(['day', 'id']); s.iloc[np.linspace(0, len(s) - 1, 990).astype(int)].to_csv(HERE + '/sample.csv', index=False, lineterminator='\n')
