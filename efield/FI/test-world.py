"""Second test: more lightning in the world, stronger field the same day? usage: test-world.py FOLDER wglc_timeseries_30m_daily.nc OUT.json"""
import json, sys
import netCDF4, numpy as np, pandas as pd
from scipy.stats import rankdata
from common import minutes, quiet
q = quiet(minutes(sys.argv[1])); g = q.dropna().groupby(q.dropna().index.normalize()); d = g.median()[g.size() >= 12]
n = netCDF4.Dataset(sys.argv[2]); z = pd.Timestamp('2010-01-01'); a, b = (pd.Timestamp('2016-06-01') - z).days, (pd.Timestamp('2022-06-01') - z).days
la = np.asarray(n['lat'][:]); area = 6371.0088**2 * np.radians(.5) * np.abs(np.sin(np.radians(la + .25)) - np.sin(np.radians(la - .25)))
world = np.concatenate([(np.maximum(np.ma.filled(n['density'][i:min(i + 60, b)], 0), 0).sum(2) * area).sum(1) for i in range(a, b, 60)]); world = pd.Series(world, index=z + pd.to_timedelta(np.arange(a, b), 'D'))
R = np.random.default_rng(2); ym = d.index.year * 12 + d.index.month; G = [np.flatnonzero(ym == m) for m in np.unique(ym)]; G = [i for i in G if len(i) >= 5]; I = np.concatenate(G)


def test(x, many=10000):
    """Ranks inside each month, so that seasons and slow changes cannot help"""
    rank = lambda v: np.concatenate([(rankdata(v[i]) - (len(i) + 1) / 2) / len(i) for i in G]); u, v = rank(d.to_numpy()), rank(x); E = np.cumsum([0] + [len(i) for i in G]); s = np.sqrt((u**2).sum() * (v**2).sum()); r = u @ v / s
    H = np.array([sum(u[p:q] @ R.permutation(v[p:q]) for p, q in zip(E, E[1:])) / s for _ in range(many)]); return dict(r=round(float(r), 3), chance=float((1 + (H >= r).sum()) / (many + 1)), chance_lower=float((1 + (H <= r).sum()) / (many + 1)))


at = lambda k: world.reindex(d.index + pd.DateOffset(years=k)).to_numpy(); out = dict(days=len(I), months=len(G), same_day=test(at(0)), year_later=test(at(1)), year_earlier=test(at(-1)))
json.dump(out, open(sys.argv[3], 'w'), indent=1); print(out)
