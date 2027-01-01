"""Added AFTER the second test was seen, because its check did not fail as it should: the year before also matched.
The same dates of every other year 2010-2025 show what slow drift inside a month can do alone. With and without the drift taken out (a straight line inside each month).
usage: test-world-check.py FOLDER wglc_timeseries_30m_daily.nc OUT.json"""
import json, sys
import netCDF4, numpy as np, pandas as pd
from scipy.stats import rankdata
from common import minutes, quiet
q = quiet(minutes(sys.argv[1])).dropna(); g = q.groupby(q.index.normalize()); d = g.median()[g.size() >= 12]
n = netCDF4.Dataset(sys.argv[2]); N = len(n['time']); la = np.asarray(n['lat'][:]); area = 6371.0088**2 * np.radians(.5) * np.abs(np.sin(np.radians(la + .25)) - np.sin(np.radians(la - .25)))
world = pd.Series(np.concatenate([(np.maximum(np.ma.filled(n['density'][i:i + 60], 0), 0).sum(2) * area).sum(1) for i in range(0, N, 60)]), index=pd.Timestamp('2010-01-01') + pd.to_timedelta(np.arange(N), 'D'))
ym = d.index.year * 12 + d.index.month; G = [np.flatnonzero(ym == m) for m in np.unique(ym)]; G = [i for i in G if len(i) >= 5]; day = d.index.day.to_numpy(float)


def part(v, line):
    L = []
    for i in G:
        r = (rankdata(v[i]) - (len(i) + 1) / 2) / len(i)
        if line: x = day[i] - day[i].mean(); r = r - x * (x @ r) / (x @ x)
        L.append(r)
    return np.concatenate(L)


out = {}
for line in (False, True):
    u = part(d.to_numpy(), line); R = {}
    for k in range(-10, 9):
        x = world.reindex(d.index + pd.DateOffset(years=k)).to_numpy()
        if not np.isnan(x).any(): v = part(x, line); R[k] = round(float(u @ v / np.sqrt((u @ u) * (v @ v))), 3)
    o = np.array([r for k, r in R.items() if k]); out['drift_removed' if line else 'as_planned'] = dict(same_year=R[0], other_years={str(k): r for k, r in R.items() if k}, other_mean=round(float(o.mean()), 3), other_spread=round(float(o.std(ddof=1)), 3), others_as_high=int((o >= R[0]).sum()), of=len(o), steps_above=round(float((R[0] - o.mean()) / o.std(ddof=1)), 1))
json.dump(out, open(sys.argv[3], 'w'), indent=1); print(json.dumps(out, indent=1))
