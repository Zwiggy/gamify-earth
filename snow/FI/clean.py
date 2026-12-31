"""Leave out snow depths that cannot be right. Follows plan.md. usage: python3 snow/FI/clean.py DAYS.csv CLEAN.csv     needs numpy, pandas. Prints what went out and why"""
import sys
import numpy as np, pandas as pd


def near(la, lo, y, x): return np.hypot((la - y) * 111.2, (lo - x) * 111.2 * np.cos(np.radians(y)))


def clean(s):
    out = {}; s = s.dropna(subset=['snow_cm']).copy(); s['v'] = s.snow_cm.clip(lower=0).astype(float)
    k = s.duplicated(['id', 'day'], keep=False) & (s.groupby(['id', 'day']).v.transform('max') != s.groupby(['id', 'day']).v.transform('min')) if s.duplicated(['id', 'day']).any() else pd.Series(False, index=s.index)
    out['given twice, not the same'] = s[k]; s = s[~k].drop_duplicates(['id', 'day']); s['t'] = pd.to_datetime(s.day); s = s.sort_values(['id', 't']).reset_index(drop=True)
    # "no snow" between two real depths of 10 cm or more, at most 6 days apart: the stick was not read that day
    p = s.v.where(s.v > 0); a, b = p.groupby(s.id).ffill(), p.groupby(s.id).bfill(); ta, tb = s.t.where(s.v > 0).groupby(s.id).ffill(), s.t.where(s.v > 0).groupby(s.id).bfill()
    k = (s.v == 0) & (a >= 10) & (b >= 10) & ((tb - ta).dt.days <= 6); out['no snow between two real depths'] = s[k]; s = s[~k].reset_index(drop=True)
    g = s.groupby('id'); a, b = s.v - g.v.shift(), s.v - g.v.shift(-1); k = (g.t.diff().dt.days <= 2) & (-g.t.diff(-1).dt.days <= 2) & (((a >= 30) & (b >= 30)) | ((a <= -30) & (b <= -30)))
    out['one-day spike of 30 cm'] = s[k]; s = s[~k].reset_index(drop=True)
    # whole station winters: mid-March depth against at least 5 stations within 100 km
    s['w'] = s.t.dt.year + (s.t.dt.month >= 8); m = s[(s.t.dt.month == 3) & s.t.dt.day.between(10, 20)].groupby(['id', 'w']).agg(v=('v', 'mean'), lat=('lat', 'first'), lon=('lon', 'first'), n=('v', 'size'), name=('name', 'first')).reset_index(); bad = []
    for w, q in m.groupby('w'):
        for r in q.itertuples():
            z = q[(near(q.lat, q.lon, r.lat, r.lon) <= 100) & (q.id != r.id)].v
            if len(z) >= 5 and ((r.v == 0 and z.median() >= 20 and z.min() > 0) or r.v > 2 * z.max() + 10): bad.append((r.id, w, r.name, round(r.v), len(z), round(z.median()), round(z.max())))
    # the deepest day of a winter, for depths of 100 cm or more
    e = s.loc[s[s.v >= 100].groupby(['id', 'w']).v.idxmax()]; D = dict(tuple(s[s.t.isin(set(e.t))].groupby('t')))
    for r in e.itertuples():
        q = D[r.t]; z = q[(near(q.lat, q.lon, r.lat, r.lon) <= 100) & (q.id != r.id)].v
        if len(z) >= 5 and r.v > 2 * z.max() + 10: bad.append((r.id, r.w, r.name, round(r.v), len(z), round(z.median()), round(z.max())))
    B = pd.DataFrame(bad, columns='id w name depth near middle largest'.split()); k = pd.MultiIndex.from_frame(s[['id', 'w']]).isin(pd.MultiIndex.from_frame(B[['id', 'w']])); out['station winter unlike all its neighbours'] = s[k]
    return s[~k].drop(columns=['t', 'w']), out, B


if __name__ == '__main__':
    s = pd.read_pickle(sys.argv[1]) if sys.argv[1].endswith('.pkl') else pd.read_csv(sys.argv[1], usecols=['id', 'name', 'lat', 'lon', 'day', 'snow_cm']); n = len(s.dropna(subset=['snow_cm'])); c, out, B = clean(s)
    print(n, 'station days,', len(c), 'kept'); [print(' ', len(v), k) for k, v in out.items()]; print(B.to_string()); c.assign(snow_cm=c.v).drop(columns='v').to_csv(sys.argv[2], index=False, lineterminator='\n')
    q = out['no snow between two real depths']; print(q.groupby(q.day.str[:3] + '0s').agg(days=('id', 'size'), stations=('id', 'nunique')))
