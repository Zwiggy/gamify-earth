"""Which river places are steered by the week? Nature knows no Sundays, and a power station does. Follows rivers/FI/plan.md.
usage: python3 rivers/FI/sundays.py FLOW-CLEAN.csv OUT.csv      needs numpy, pandas, scipy
For each day: is there less water than on the days 4 before and 3 after it, on average? Falling water curves, so any day looks a little low. Sundays are therefore judged against Tuesdays to Fridays, asked the same way.
One row for each place and ten years with at least 200 Sundays: how many percent less water on Sundays than that, and how often chance does as well."""
import sys, numpy as np, pandas as pd
from scipy.stats import norm

d = pd.read_csv(sys.argv[1], usecols=['id', 'day', 'value']); d['day'] = pd.to_datetime(d.day); d = d.drop_duplicates(['id', 'day']); d['n'] = (d.day - pd.Timestamp('1800-01-01')).dt.days; k = d.set_index(['id', 'n']).value
a, b = (k.reindex(pd.MultiIndex.from_arrays([d.id, d.n + q])).values for q in (-4, 3)); d = d.assign(w=(a + b) / 2, decade=d.day.dt.year // 10 * 10, sun=d.day.dt.day_of_week == 6); d = d[np.isfinite(d.w) & (d.w > 0) & d.day.dt.day_of_week.isin([1, 2, 3, 4, 6])]; d['low'] = d.value < d.w
g = d.groupby(['id', 'decade', 'sun']).agg(n=('low', 'size'), low=('low', 'mean'), v=('value', 'sum'), w=('w', 'sum')).unstack(); g = g[g.n[True] >= 200].dropna(); S, O = ({c: g[c][q] for c in ('n', 'low', 'v', 'w')} for q in (True, False))
less = 100 * (O['v'] / O['w'] - S['v'] / S['w']); m = (S['n'] * S['low'] + O['n'] * O['low']) / (S['n'] + O['n']); z = (S['low'] - O['low']) / np.sqrt(np.maximum(m * (1 - m), 1e-9) * (1 / S['n'] + 1 / O['n'])); p = pd.Series(norm.sf(z), z.index)
R = pd.DataFrame(dict(sundays=S['n'].astype(int), less_percent=less.round(1) + 0., chance=p.map('{:.0e}'.format), weekly=np.where((p < .001) & (less >= 2), 'yes', 'no'))).reset_index(); R.to_csv(sys.argv[2], index=False, lineterminator='\n')
g = R.groupby('id').weekly.apply(lambda v: (v == 'yes').any()); print(len(g), 'places judged,', int(g.sum()), 'steered by the week in some ten years'); print(R.groupby('decade').weekly.value_counts().unstack(fill_value=0).T.to_string())
f = pd.read_csv(sys.argv[0].replace('sundays.py', 'stations.csv'), dtype={'regulated': str}).set_index('id'); free = f.index[f.regulated == 'no']; hit = [i for i in free if g.get(i, False)]; print('of the first', len(free), 'unregulated places:'); print(R[R.id.isin(hit) & (R.weekly == 'yes')].assign(name=lambda q: q.id.map(f.name)).to_string())
