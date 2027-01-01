"""Radiation in Finland: do the volunteers see the official map, does snow hide the ground, does rain bring radiation down, is it changing? Plan: plan.md. Needs numpy, pandas, scipy.
usage: python3 radiation/FI/test.py OFFICIAL_FOLDER VOLUNTEERS.csv WEATHER.csv OUT.json
OFFICIAL_FOLDER and VOLUNTEERS.csv come from fetch.py, WEATHER.csv from rain/FI/fetch.py WEATHER.csv 2010"""
import glob, json, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
from scipy.stats import binomtest, rankdata
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/../../'


def km(a, o, b, p): a, o, b, p = (np.radians(v) for v in (a, o, b, p)); return 12742 * np.arcsin(np.sqrt(np.sin((b - a) / 2) ** 2 + np.cos(a) * np.cos(b) * np.sin((p - o) / 2) ** 2))
def week(f): return pd.read_csv(f, dtype={'id': 'int32', 'unix': 'int64', 'usv_h': 'float64'})
def spear(a, b): return float(np.corrcoef(rankdata(a), rankdata(b))[0, 1])


def official(P):
    with ProcessPoolExecutor(6) as X: d = pd.concat(list(X.map(week, sorted(glob.glob(P + '/*.csv.gz')), chunksize=20)))
    d = d.drop_duplicates(['id', 'unix']).reset_index(drop=True); t = pd.to_datetime(d.unix, unit='s'); return d.assign(t=t, day=(t - pd.Timedelta('6h')).dt.normalize())       # the rain day runs from 06 to 06 UTC


def volunteers(f):
    from matplotlib.path import Path
    d = pd.read_csv(f, usecols=range(7), low_memory=False); d.columns = ['id', 'user', 't', 'lat', 'lon', 'cpm', 'unit']; assert (d.unit == 'cpm').all(); d = d.drop_duplicates(['t', 'lat', 'lon', 'cpm']); B = json.load(open(ROOT + 'data/borders.json', encoding='utf-8')); k = np.zeros(len(d), bool); p = d[['lon', 'lat']].values
    for c in ('FI', 'AX'):
        for r in B[c]['rings']: k |= Path(r).contains_points(p)
    return d[k]


if __name__ == '__main__':
    d = official(sys.argv[1]); v = volunteers(sys.argv[2]); w = pd.read_csv(sys.argv[3], parse_dates=['day']); g = np.random.default_rng(1); R = {'official readings': len(d), 'stations': int(d.id.nunique()), 'volunteer readings': len(v), 'volunteers': int(v.user.nunique())}
    S = d.groupby('id').agg(name=('name', 'last'), lat=('lat', 'last'), lon=('lon', 'last')); m = d.t.dt.month; S['summer'] = d[m.between(6, 9)].groupby('id').usv_h.median()

    # main: the volunteers' middle reading within 5 km of each station
    q = [v.cpm.values[km(s.lat, s.lon, v.lat.values, v.lon.values) <= 5] for s in S.itertuples()]; S['n'] = [len(x) for x in q]; S['cpm'] = [np.median(x) if len(x) >= 30 else np.nan for x in q]; a = S.dropna(subset=['cpm', 'summer']); r = spear(a.cpm, a.summer)
    free = np.array([spear(a.cpm, g.permutation(a.summer.values)) for _ in range(10000)])
    c = a[['lat', 'lon']].values * [1, .47]; z = np.zeros(len(a), int); o = np.argsort(c[:, 0])      # ten groups of near stations: five bands from south to north, each cut in two from west to east
    for i, b in enumerate(np.array_split(o, 5)): b = b[np.argsort(c[b, 1])]; h = len(b) // 2; z[b[:h]], z[b[h:]] = 2 * i, 2 * i + 1
    def inside(): s = a.summer.values.copy(); [s.__setitem__(z == j, g.permutation(s[z == j])) for j in range(10)]; return s
    near = np.array([spear(a.cpm, inside()) for _ in range(10000)]); boot = [spear(a.cpm.values[i], a.summer.values[i]) for i in (g.integers(0, len(a), len(a)) for _ in range(2000))]
    R['main: volunteers against the official stations'] = dict(stations=len(a), rank_correlation=round(r, 3), range95=[round(float(x), 2) for x in np.percentile(boot, [2.5, 97.5])], chance_percent=round(100 * (1 + (free >= r).sum()) / 10001, 2), chance_percent_among_neighbours=round(100 * (1 + (near >= r).sum()) / 10001, 2), counts_per_microsievert=round(float((a.cpm / a.summer).median()))); print(R, flush=True); print(a.sort_values('summer')[['name', 'summer', 'cpm', 'n']].to_string())

    D = d.groupby(['id', 'day']).usv_h.agg(['median', 'max', 'size']).reset_index(); D = D[D['size'] >= 18]
    def nearest(col, far, least):
        u = w[w[col].notna()]; n = u.groupby('id').agg(lat=('lat', 'last'), lon=('lon', 'last'), n=('day', 'size')); n = n[n.n >= least]; out = {}
        for s in S.itertuples(): k = km(s.lat, s.lon, n.lat.values, n.lon.values); i = k.argmin(); out[s.Index] = n.index[i] if k[i] <= far else -1
        return D.assign(wid=D.id.map(out)).merge(u[['id', 'day', col]].rename(columns={'id': 'wid'}), on=['wid', 'day'])
    # 1. snow
    x = nearest('snow_cm', 50, 2000); mo = x.day.dt.month; deep, bare = x[x.snow_cm >= 30], x[(x.snow_cm <= 0) & mo.between(4, 11)]; i = deep.groupby('id')['median'].agg(['median', 'size']); j = bare.groupby('id')['median'].agg(['median', 'size']); b = i[i['size'] >= 30].join(j[j['size'] >= 100], how='inner', rsuffix='_bare'); ch = 100 * (b['median'] / b.median_bare - 1); lo = int((ch < 0).sum())
    R['1 snow: deep snow against bare ground'] = dict(stations=len(b), lower_at=lo, middle_change_percent=round(float(ch.median()), 1), tenth_to_tenth=[round(float(y), 1) for y in np.percentile(ch, [10, 90])], chance_percent=float(f'{100 * binomtest(lo, len(b), .5, "greater").pvalue:.1e}'))
    st = x[mo.isin([11, 12, 1, 2, 3, 4])].merge(j['median'].rename('bare'), left_on='id', right_index=True); st['r'] = 100 * st['median'] / st.bare; bins = pd.cut(st.snow_cm, [-2, 0, 10, 20, 30, 40, 50, 60, 80, 200]); R['by snow depth, percent of bare ground'] = {str(k): round(float(y), 1) for k, y in st.groupby(bins, observed=True).r.median().items()}
    # 2. rain
    x = nearest('rain_mm', 20, 2000); sn = nearest('snow_cm', 50, 2000)[['id', 'day', 'snow_cm']]; x = x.merge(sn, on=['id', 'day']); x = x[x.snow_cm <= 0].sort_values(['id', 'day']); x['before'] = x.groupby('id')['max'].shift(1); x['dry'] = x.groupby('id').rain_mm.shift(1) <= 0; x['gap'] = x.groupby('id').day.diff().dt.days; x = x[x.dry & (x.gap == 1)]; x['up'] = x['max'] - x.before
    e = x[x.rain_mm >= 10].groupby('id').up.agg(['median', 'size']); e = e[e['size'] >= 20]; c0 = x[x.rain_mm <= 0].groupby('id').up.median(); up = int((e['median'] > 0).sum()); n0 = int((e['median'] != 0).sum())
    R['2 rain: highest hour on a day of 10 mm or more against the dry day before'] = dict(stations=len(e), rainy_days=int(e['size'].sum()), higher_at=up, middle_change=round(float(e['median'].median()), 4), on_dry_days_after_dry=round(float(c0.median()), 4), middle_change_percent=round(float((100 * e['median'] / S.summer[e.index]).median()), 1), chance_percent=float(f'{100 * binomtest(up, n0, .5, "greater").pvalue:.1e}'))
    R['by rain, rise of the highest hour, microsieverts an hour'] = {str(k): round(float(y), 4) for k, y in x.groupby(pd.cut(x.rain_mm, [-2, 0, 1, 3, 10, 20, 40, 300]), observed=True).up.mean().items()}
    # 3. years
    Y = d[m.between(6, 9)].groupby(['id', d.t.dt.year]).usv_h.agg(['mean', 'size']); Y = Y[Y['size'] >= 1500]['mean'].unstack(); Y = Y[Y.notna().sum(axis=1) >= 12]; y = Y.columns.values.astype(float)
    def slopes(M):
        out = []
        for row in M: k = np.isfinite(row); u, s = y[k], row[k]; f = np.subtract.outer(s, s)[np.tril_indices(len(s), -1)] / np.subtract.outer(u, u)[np.tril_indices(len(u), -1)]; out.append(np.median(f) * 10)
        return np.array(out)
    M = (Y.div(Y.mean(axis=1), axis=0) * 100).values; s = slopes(M); t = float(np.median(s)); sh = np.array([np.median(slopes(M[:, g.permutation(len(y))])) for _ in range(1000)])
    R['3 years: June to September, 2010-2026'] = dict(stations=len(Y), percent_per_decade=round(t, 2), falling_at=int((s < 0).sum()), chance_percent=round(100 * (1 + (abs(sh) >= abs(t)).sum()) / 1001, 2)); R['yearly percent of usual'] = {str(int(k)): round(float(q), 2) for k, q in zip(y, np.nanmedian(M, 0))}
    print(json.dumps(R, indent=1)); json.dump(R, open(sys.argv[4], 'w'), indent=1)
