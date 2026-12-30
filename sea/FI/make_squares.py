"""Finland's sea in a usual August, from hand samples: squares.csv, and sample.csv for the reader. usage: python3 sea/FI/make_squares.py SAMPLES.csv FMI_DAYS.csv   needs numpy, pandas
Each place's level comes from the same fit as in test.py, so a place measured only in warm years is not made to look warm. Places with 3 or more Augusts."""
import os, sys
import numpy as np, pandas as pd
from test import HERE, clean, years
d, n = clean(sys.argv[1]); s, P = years(d, 8, 3, 10, True); q = d.drop_duplicates('place').set_index('place').loc[P.index]; q['c'] = P
q['y0'], q['x0'] = np.floor(q.lat * 10 + 1e-6).astype(int), np.floor(q.lon * 10 + 1e-6).astype(int); g = q.groupby(['y0', 'x0']).c.agg(['size', 'mean']).reset_index()
g = pd.DataFrame({'lat_south': g.y0 / 10, 'lon_west': g.x0 / 10, 'places': g['size'], 'august_c': g['mean'].round(1)}); g.to_csv(HERE + '/squares.csv', index=False, lineterminator='\n'); print(len(P), 'places,', len(g), 'squares', g.august_c.describe().round(1).to_dict())
a = d.sort_values('time')[['place', 'name', 'lat', 'lon', 'time', 'depth_m', 'temp_c']]; b = pd.read_csv(sys.argv[2]); b = b[b.day == '2026-08-01']
pd.concat([a.iloc[np.linspace(0, len(a) - 1, 500).astype(int)].assign(source='Syke, by hand'), pd.DataFrame({'place': b.id, 'name': b.name, 'lat': b.lat, 'lon': b.lon, 'time': b.day, 'depth_m': '', 'temp_c': b.mean_c, 'source': 'FMI, automatic, mean of the day'})]).to_csv(HERE + '/sample.csv', index=False, lineterminator='\n')
