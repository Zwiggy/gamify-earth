"""Small tables for the map. usage: python3 magnetic/FI/tables.py FOLDER KP.txt     (after test.py; same FOLDER) needs numpy, pandas
stations.csv, normals.csv (how the needle moves on a calm day, by month and hour, in sixtieths of a degree, east is plus), sample.csv"""
import importlib.util, os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('magtest', HERE + '/test.py'); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T)
st, F, K, _ = T.load(*sys.argv[1:3]); G = T.igrf(HERE + '/../igrf14coeffs.txt'); R = pd.read_csv(HERE + '/directions.csv').set_index('id'); S, N, E = [], [], []
calm = K.reshape(-1, T.STEP).max(axis=1) <= 3; mon = np.array([(T.T0 + pd.Timedelta(days=i)).month for i in range(len(calm))]); when = lambda i: str(T.T0 + pd.Timedelta(minutes=10 * int(i)))[:16]
for j, s in st.iterrows():
    gx, gy, _ = G(s.lat, s.lon, 2023.5); H = np.hypot(gx, gy); a = np.degrees((F['y'][:, j] * gx - F['x'][:, j] * gy) / H / H).reshape(-1, T.STEP); w = np.where(~np.isnan(F['x'][:, j]))[0]; full = np.sum(~np.isnan(a), axis=1) >= 130
    d = (a - np.nanmean(a, axis=1)[:, None]) * 60; d[np.nanmax(np.abs(np.where(np.isnan(d), 0, d)), axis=1) > 60] = np.nan; r = np.nanmax(a, axis=1) - np.nanmin(a, axis=1)
    S.append(dict(id=s.id, name=s['name'], lat=s.lat, lon=s.lon, first=when(w[0]), last=when(w[-1]), readings=len(w), usual_day_deg=round(float(np.median(r[full])), 2), biggest_turn_deg=R.biggest_turn_deg[s.id], biggest_turn_hour=R.biggest_turn_hour[s.id]))
    for m in range(1, 13):
        q = d[full & calm & (mon == m)]
        for h in range(24): N.append((s.id, m, h, len(q), round(float(np.nanmean(q[:, 6 * h:6 * h + 6])), 2)))
    E += [(s.id, when(i), *(F[p][i, j] for p in 'xyz')) for i in np.random.default_rng(j).choice(w, 100, replace=False)]
pd.DataFrame(S).to_csv(HERE + '/stations.csv', index=False, lineterminator='\n'); pd.DataFrame(N, columns='station month hour days sixtieths'.split()).to_csv(HERE + '/normals.csv', index=False, lineterminator='\n'); pd.DataFrame(E, columns='id time x y z'.split()).to_csv(HERE + '/sample.csv', index=False, lineterminator='\n'); print(pd.DataFrame(S).to_string()); print(sum(s['readings'] for s in S))
