"""stations.csv, normals.csv, sample.csv from the monthly values. usage: python3 groundwater/FI/tables.py FOLDER CLEAN.csv     needs numpy, pandas
Every well is measured from its own average of 1991-2026 (all twelve months counting the same; a month needs 8 years). The station's usual month is the middle one of its wells' usual months. Each reading is compared with the usual month of its own well, and the station's departure is the middle one of those. So it does no harm if only some of the wells are read.
normals.csv: for each station and month the years used, the middle value and the lowest and highest tenth, in cm from the station's average. A station needs 8 years in all twelve months.
history.csv: each year with at least ten months, in cm from the usual.
stations.csv also has the newest month with a reading: its value and the last day."""
import json, os, sys
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from clean import load


def departures(M):
    m = M[M.year >= 1991]; g = m.groupby(['well', 'part', 'month']).cm.agg(['median', 'size']); g = g[g['size'] >= 8]['median'].unstack(); g = g.dropna(); u = g.stack().rename('usual'); base = g.mean(axis=1).rename('base'); return M.join(u, on=['well', 'part', 'month'], how='inner').join(base, on=['well', 'part']).assign(d=lambda q: q.cm - q.usual, u=lambda q: q.usual - q.base)


if __name__ == '__main__':
    D, path = sys.argv[1:3]; M = pd.read_csv(path, dtype={'station': str, 'well': str}); st, W, of = load(D); P = {f['properties']['Id']: f['geometry']['coordinates'] for f in json.load(open(D + '/positions.json'))['features']}
    A = departures(M); S = A.groupby(['station', 'year', 'month']).d.median().reset_index(); N, R = [], []; used = A.groupby('station').well.nunique(); U = A.drop_duplicates(['well', 'part', 'month']).groupby(['station', 'month']).u.median()
    allw = M.groupby('station').agg(wells=('well', 'nunique'), first=('year', 'min'), last=('year', 'max'))
    for s in sorted(st, key=lambda s: -P[s['code']][1]):
        c = s['code']
        if c not in allw.index: continue
        q = S[(S.station == c)]; n = q[q.year >= 1991].groupby('month').d; ok = len(q) and (n.size().reindex(range(1, 13)).fillna(0) >= 8).all(); now = ('', '', '')
        if ok:
            for m, v in n: N.append([c, m, len(v), *(round(float(U[c, m] + v.quantile(p)), 1) for p in (.5, .1, .9))])
            l = q.sort_values(['year', 'month']).iloc[-1]; now = (int(l.year), int(l.month), round(float(U[c, int(l.month)] + l.d), 1))
        size = {'Pieni': 'small', 'Keskisuuri': 'medium', 'Suuri': 'large'}.get(s['pohjavesiesiintymanKoko']['filterItem'], ''); nm = ' '.join(w.capitalize() if w.isupper() else w for w in s['nimi'].split())
        R.append([c, nm, '%.3f' % P[c][1], '%.3f' % P[c][0], s['municipal']['filterItem'], size, int(allw.wells[c]), int(used.get(c, 0)) if ok else 0, s['korkeusCount'], s['korkeusFirst'][:10], s['korkeusLatest'][:10], *now])
    pd.DataFrame(R, columns='id,name,lat,lon,municipality,body,wells,wells_used,readings,first_day,last_day,now_year,now_month,now_cm'.split(',')).to_csv(H + '/stations.csv', index=False, lineterminator='\n')
    pd.DataFrame(N, columns='station,month,years,middle,low_tenth,high_tenth'.split(',')).to_csv(H + '/normals.csv', index=False, lineterminator='\n')
    h = S.merge(pd.DataFrame(N)[[0]].drop_duplicates().rename(columns={0: 'station'})).groupby(['station', 'year']).d.agg(['mean', 'size']); h = h[h['size'] >= 10]['mean'].round(1).rename('cm'); h.to_csv(H + '/history.csv', lineterminator='\n')
    k = M[(M.station == '0101') & (M.year >= 2020)].sort_values(['well', 'year', 'month']).head(1000); k.to_csv(H + '/sample.csv', index=False, lineterminator='\n')
    print(len(R), 'stations,', len({n[0] for n in N}), 'with a usual year')
