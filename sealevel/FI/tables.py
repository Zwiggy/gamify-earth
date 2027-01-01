"""Small tables for the map. usage: python3 sealevel/FI/tables.py FOLDER     (after test.py; same FOLDER) needs numpy, pandas
stations.csv, normals.csv (the last ten full years, because the ground keeps rising), history.csv (yearly means, cm above the mean of the last ten), sample.csv"""
import importlib.util, os, sys
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('leveltest', HERE + '/test.py'); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T)
D = sys.argv[1]; H = T.hours(D); P = pd.concat([pd.read_csv(f, dtype=str).drop_duplicates('id')[['id', 'name', 'lat', 'lon']] for f in sorted(T.glob.glob(D + '/20*.csv'))]).drop_duplicates('id', keep='last').set_index('id')
find = lambda n: next((i for i, v in T.NOW.items() if v in n), None); R = pd.read_csv(HERE + '/rates.csv').set_index('id'); S, N, Y = [], [], []
last = H.y.max(); B = H[(H.y > last - 10) & (H.y <= last)] if H.time.max()[5:10] == '12-31' else H[(H.y >= last - 10) & (H.y < last)]
for i, d in H.groupby('id'):
    n = P.name[i]; k = find(n); r = R.loc[k] if k else None; b = B[B.id == i]
    S.append(dict(id=i, name=n, lat=P.lat[i], lon=P.lon[i], first_hour=d.time.min(), last_hour=d.time.max(), hours=len(d), usual=round(b.cm.median(), 1), highest=d.cm.max(), highest_time=d.time[d.cm.idxmax()], lowest=d.cm.min(), lowest_time=d.time[d.cm.idxmin()], rate_mm=r.rate_all if k else '', rate_30_mm=r.rate_30 if k else '', ground_mm=r.ground if k else ''))
    for m, q in b.groupby('m').cm: N.append((i, m, len(q), round(q.median(), 1), round(q.quantile(.1), 1), round(q.quantile(.9), 1)))
    if k: Y.append((i, n, k))
M = T.months(D); q = T.yearly(M); A = [(i, int(y), round((v - q[q.g == k].v.iloc[-10:].mean()) / 10, 1)) for i, n, k in Y for y, v in q[q.g == k][['y', 'v']].values]
pd.DataFrame(S).sort_values('lat').to_csv(HERE + '/stations.csv', index=False, lineterminator='\n'); pd.DataFrame(N, columns='station month hours middle low_tenth high_tenth'.split()).to_csv(HERE + '/normals.csv', index=False, lineterminator='\n')
pd.DataFrame(A, columns='station year cm'.split()).to_csv(HERE + '/history.csv', index=False, lineterminator='\n'); H.sample(1000, random_state=1).sort_values(['time', 'id'])[['id', 'name', 'time', 'cm']].to_csv(HERE + '/sample.csv', index=False, lineterminator='\n'); print(len(S), 'gauges,', len(A), 'gauge years')
