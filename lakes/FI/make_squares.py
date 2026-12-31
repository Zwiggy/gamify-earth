"""Finland's lakes in a usual August, from boat samples: squares.csv. Also sample.csv for the reader, and the cleaned daily file that make_normals.py reads.
usage: python3 lakes/FI/make_squares.py DAYS.csv SAMPLES.csv CLEAN.csv     needs numpy, pandas. Each place's level comes from the same fit as in test.py, so a place sampled only in warm years is not made to look warm. Places with 3 or more Augusts."""
import sys
import numpy as np, pandas as pd
from test import HERE, T, daily
v, n = T.clean(sys.argv[2]); spring = v['name'].str.contains(r'lähde\b', case=False, regex=True); print('springs left out of the squares:', v[spring].place.nunique()); v = v[~spring]; s, P = T.years(v, 8, 3, 10, True); q = v.drop_duplicates('place').set_index('place').loc[P.index]; q['c'] = P
q['y0'], q['x0'] = np.floor(q.lat * 10 + 1e-6).astype(int), np.floor(q.lon * 10 + 1e-6).astype(int); g = q.groupby(['y0', 'x0']).c.agg(['size', 'mean']).reset_index()
g = pd.DataFrame({'lat_south': g.y0 / 10, 'lon_west': g.x0 / 10, 'places': g['size'], 'august_c': g['mean'].round(1)}); g.to_csv(HERE + '/squares.csv', index=False, lineterminator='\n'); print(len(v), 'samples used of', n, '|', v.place.nunique(), 'places,', len(P), 'with 3 Augusts,', len(g), 'squares', g.august_c.describe().round(1).to_dict())
d, info = daily(sys.argv[1]); print(info); d[['id', 'name', 'lat', 'lon', 'day', 'mean_c']].to_csv(sys.argv[3], index=False, lineterminator='\n')
a = d.sort_values('day'); a = a.iloc[np.linspace(0, len(a) - 1, 500).astype(int)]; b = v.sort_values('time'); b = b.iloc[np.linspace(0, len(b) - 1, 490).astype(int)]
pd.concat([pd.DataFrame({'id': a.id, 'name': a['name'], 'lat': a.lat, 'lon': a.lon, 'time': a.day, 'depth_m': '', 'temp_c': a.mean_c, 'source': 'daily place'}), pd.DataFrame({'id': b.place, 'name': b['name'], 'lat': b.lat, 'lon': b.lon, 'time': b.time, 'depth_m': b.depth_m, 'temp_c': b.temp_c, 'source': 'boat sample'})]).to_csv(HERE + '/sample.csv', index=False, lineterminator='\n')
