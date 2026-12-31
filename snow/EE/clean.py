"""Leave out snow depths that cannot be right. Follows plan.md, which follows Finland's rules.
usage: python3 snow/EE/clean.py DAYS.csv CLEAN.csv     needs numpy, pandas. Prints what went out and why.
Exact duplicate rows keep one copy; a station day given twice with different depths goes out
both times; nulls are missing. Then: "no snow" between two real depths, one-day spikes, and
whole station winters unlike every neighbour."""
import sys
import numpy as np, pandas as pd


def near(la, lo, y, x):
    return np.hypot((la - y) * 111.2, (lo - x) * 111.2 * np.cos(np.radians(y)))


def clean(s):
    out = {}
    out['missing (null)'] = s[s.snow_cm.isna()]
    s = s.dropna(subset=['snow_cm']).copy()
    s['v'] = s.snow_cm.clip(lower=0).astype(float)
    exact = s.duplicated(['id', 'day', 'v'], keep='first')
    out['exact duplicate rows'] = s[exact]
    s = s[~exact]
    clash = s.duplicated(['id', 'day'], keep=False)
    out['given twice, not the same'] = s[clash]
    s = s[~clash].copy()
    s['t'] = pd.to_datetime(s.day)
    s = s.sort_values(['id', 't']).reset_index(drop=True)
    # "no snow" between two real depths of 10 cm or more, at most 6 days apart
    p = s.v.where(s.v > 0)
    a, b = p.groupby(s.id).ffill(), p.groupby(s.id).bfill()
    ta = s.t.where(s.v > 0).groupby(s.id).ffill()
    tb = s.t.where(s.v > 0).groupby(s.id).bfill()
    k = (s.v == 0) & (a >= 10) & (b >= 10) & ((tb - ta).dt.days <= 6)
    out['no snow between two real depths'] = s[k]
    s = s[~k].reset_index(drop=True)
    # one-day spike of 30 cm up or down, neighbours within 2 days
    g = s.groupby('id')
    a, b = s.v - g.v.shift(), s.v - g.v.shift(-1)
    k = (g.t.diff().dt.days <= 2) & (-g.t.diff(-1).dt.days <= 2) & \
        (((a >= 30) & (b >= 30)) | ((a <= -30) & (b <= -30)))
    out['one-day spike of 30 cm'] = s[k]
    s = s[~k].reset_index(drop=True)
    # whole station winters: mid-March against at least 5 stations within 100 km
    s['w'] = s.t.dt.year + (s.t.dt.month >= 8)
    m = s[(s.t.dt.month == 3) & s.t.dt.day.between(10, 20)].groupby(['id', 'w']).agg(
        v=('v', 'mean'), lat=('lat', 'first'), lon=('lon', 'first'),
        n=('v', 'size'), name=('name', 'first')).reset_index()
    bad = []
    for w, q in m.groupby('w'):
        for r in q.itertuples():
            z = q[(near(q.lat, q.lon, r.lat, r.lon) <= 100) & (q.id != r.id)].v
            if len(z) >= 5 and ((r.v == 0 and z.median() >= 20 and z.min() > 0)
                                or r.v > 2 * z.max() + 10):
                bad.append((r.id, w, r.name, round(r.v, 1), len(z),
                            round(z.median(), 1), round(z.max(), 1)))
    B = pd.DataFrame(bad, columns='id w name depth near middle largest'.split())
    if len(B):
        k = pd.MultiIndex.from_frame(s[['id', 'w']]).isin(
            pd.MultiIndex.from_frame(B[['id', 'w']]))
    else:
        k = pd.Series(False, index=s.index)
    out['station winter unlike all its neighbours'] = s[k]
    return s[~k].drop(columns=['t', 'w']), out, B


if __name__ == '__main__':
    s = pd.read_csv(sys.argv[1], usecols=['id', 'name', 'lat', 'lon', 'day', 'snow_cm'])
    c, out, B = clean(s)
    print(len(s), 'rows in,', len(c), 'kept')
    for k, v in out.items():
        print(' ', len(v), k)
    if len(B):
        print(B.to_string())
    c.assign(snow_cm=c.v.astype(int)).drop(columns='v').to_csv(
        sys.argv[2], index=False, lineterminator='\n')
