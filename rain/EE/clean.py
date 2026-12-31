"""Leave out precipitation days that cannot be right. Follows plan.md, which
follows Finland's rules.
usage: python3 rain/EE/clean.py DAYS.csv CLEAN.csv     needs numpy, pandas
Prints what went out and why, and writes sample.csv next to this file: 1,000
rows spread evenly over the cleaned days. Exact duplicate rows keep one copy;
a station day given twice with different amounts goes out both times; nulls
are missing, never zero. Then: single days far above everything around them,
and whole station years unlike their neighbours."""
import os, sys
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))


def near(la, lo, y, x):
    return np.hypot((la - y) * 111.2, (lo - x) * 111.2 * np.cos(np.radians(y)))


def clean(s):
    out = {}
    out['missing (null)'] = s[s.rain_mm.isna()]
    s = s.dropna(subset=['rain_mm']).copy()
    s['v'] = s.rain_mm.clip(lower=0).astype(float)
    exact = s.duplicated(['id', 'day', 'v'], keep='first')
    out['exact duplicate rows'] = s[exact]
    s = s[~exact]
    clash = s.duplicated(['id', 'day'], keep=False)
    out['given twice, not the same'] = s[clash]
    s = s[~clash].copy()
    s['t'] = pd.to_datetime(s.day)
    # a single day far above everything around it
    bad = []
    big = s[((s.t.dt.month.between(5, 9)) & (s.v >= 80)) |
            ((~s.t.dt.month.between(5, 9)) & (s.v >= 30))]
    for r in big.itertuples():
        q = s[(s.day == r.day) & (s.id != r.id)]
        z = q[near(q.lat, q.lon, r.lat, r.lon) <= 60]
        if len(z) >= 5 and z.v.max() < r.v / 10:
            bad.append(r.Index)
    out['single day far above its neighbours'] = s.loc[bad]
    s = s.drop(index=bad)
    # a whole station year under half or over double its neighbours
    s['y'] = s.t.dt.year
    a = s.groupby(['id', 'y']).agg(v=('v', 'sum'), n=('v', 'size'),
                                   lat=('lat', 'first'), lon=('lon', 'first'),
                                   name=('name', 'first')).reset_index()
    bad = []
    for y, q in a[a.n >= 350].groupby('y'):
        for r in q.itertuples():
            z = q[(near(q.lat, q.lon, r.lat, r.lon) <= 150) & (q.id != r.id)].v
            if len(z) >= 3 and (r.v < z.median() / 2 or r.v > 2 * z.median()):
                bad.append((r.id, y, r.name, round(r.v), len(z), round(z.median())))
    B = pd.DataFrame(bad, columns='id y name year_mm near middle'.split())
    if len(B):
        k = pd.MultiIndex.from_frame(s[['id', 'y']]).isin(
            pd.MultiIndex.from_frame(B[['id', 'y']]))
    else:
        k = pd.Series(False, index=s.index)
    out['station year unlike its neighbours'] = s[k]
    return s[~k].drop(columns=['t', 'y']), out, B


if __name__ == '__main__':
    s = pd.read_csv(sys.argv[1], usecols=['id', 'name', 'lat', 'lon', 'day', 'rain_mm'],
                    dtype={'id': str})
    c, out, B = clean(s)
    print(len(s), 'rows in,', len(c), 'kept')
    for k, v in out.items():
        print(' ', len(v), k)
        if k == 'single day far above its neighbours' and len(v):
            print(v[['id', 'name', 'day', 'v']].to_string(index=False))
    if len(B):
        print(B.to_string(index=False))
    c = c.sort_values(['day', 'id'])
    c.assign(rain_mm=c.v.round(1)).drop(columns='v').to_csv(
        sys.argv[2], index=False, lineterminator='\n')
    take = np.linspace(0, len(c) - 1, 1000).round().astype(int)
    c.iloc[take].assign(rain_mm=lambda q: q.v.round(1)).drop(columns='v').to_csv(
        os.path.join(HERE, 'sample.csv'), index=False, lineterminator='\n')
    print('sample.csv written, 1000 rows')
