"""Have Finland's lakes warmed? Follows plan.md. usage: python3 lakes/FI/test.py DAYS.csv SAMPLES.csv     needs numpy, pandas, matplotlib. Writes result.json, years.csv and warming.png
The fit and the test against chance are the sea's own, from sea/FI/test.py."""
import importlib.util, json, os, sys
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('seatest', HERE + '/../../sea/FI/test.py'); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T)
MON = T.MON


def daily(path):
    """The daily places without impossible values and one-day spikes"""
    d = pd.read_csv(path); n = len(d); d = d.drop_duplicates(['id', 'day']); d = d[d.mean_c.between(-1, 32)]; d['t'] = pd.to_datetime(d.day); d = d.sort_values(['id', 't']); g = d.groupby('id')
    a, b = d.mean_c - g.mean_c.shift(), d.mean_c - g.mean_c.shift(-1); near = (g.t.diff().dt.days <= 2) & (-g.t.diff(-1).dt.days <= 2); spike = near & (((a >= 6) & (b >= 6)) | ((a <= -6) & (b <= -6)))
    d = d[~spike]; return d.assign(y=d.t.dt.year, m=d.t.dt.month), dict(readings=n, spikes=int(spike.sum()), used=len(d), first=d.day.min(), last=d.day.max())


def monthly(d, need=20):
    q = d.assign(dom=d.t.dt.day).groupby(['id', 'y', 'm']).agg(temp_c=('mean_c', 'mean'), day=('dom', 'mean'), n=('mean_c', 'size'), water=('water', 'first'), lat=('lat', 'first')).reset_index(); return q[q.n >= need].rename(columns={'id': 'place'})


def row(s, k, n=10000): a, c = T.trend(s, n); return {'years': f'{s.index[0]}-{s.index[-1]}', 'n_years': len(s), 'places': k, 'degrees_per_decade': a, 'chance_percent': c}
def job(a): T.g = np.random.default_rng(a[0]); return row(*a[1:])


def fake(a):
    """Made-up years with the real ups and downs and the real memory, with a set warming. Share that pass at 5 %"""
    seed, x, sd, ph, w, n = a; g = np.random.default_rng(seed); T.g = g; k = 0
    for _ in range(n):
        e = np.zeros(len(x)); e[0] = g.normal(0, sd)
        for i in range(1, len(x)): e[i] = ph * e[i - 1] + g.normal(0, sd * np.sqrt(1 - ph * ph))
        k += T.trend(pd.Series(e + w / 10 * x, index=x.astype(int)), 200)[1] < 5
    return k


if __name__ == '__main__':
    d, R = daily(sys.argv[1]); M = monthly(d); v, n = T.clean(sys.argv[2]); R = {'daily places': R, 'boat samples': {'samples': n, 'used': len(v), 'first': int(v.y.min()), 'last': int(v.y.max())}}
    Y = {MON[m - 1]: T.years(M, m, 10, 8) for m in (8, 5, 6, 7, 9, 10)}; Y['August, boat samples'] = T.years(v, 8); s, k = Y['August']; Y['August without first ten years'] = (s[s.index > s.index[0] + 9], k); Y['August without last ten years'] = (s[s.index <= s.index[-1] - 10], k)
    lake = M.water.notna(); 
    for q, w in (('August, lakes', lake), ('August, rivers', ~lake), ('August, south of 64 degrees', M.lat < 64), ('August, north of 64 degrees', M.lat >= 64)): Y[q] = T.years(M[w], 8, 10, 5)
    x = s.index.values.astype(float); r = s.values - T.slope(x, s.values) * (x - x.mean()); r -= r.mean(); ph = max(0, np.corrcoef(r[1:], r[:-1])[0, 1]); sd = r.std()
    with ProcessPoolExecutor(6) as X:
        A = X.map(job, [(i, *Y[q]) for i, q in enumerate(Y)]); F = [X.map(fake, [(99 + i + j * 10, x, sd, ph, w, 40) for i in range(5)]) for j, w in enumerate((0, .2, .3))]
        for q, a in zip(Y, A): R[q] = a; print(q, a, flush=True)
        for q, f in zip(('made up, no warming: passes, percent', 'made up, 0.2 per decade: found, percent', 'made up, 0.3 per decade: found, percent'), F): R[q] = sum(f) / 2; print(q, R[q])
    b = Y['August, boat samples'][0]; j = s.index.intersection(b.index); R['August, daily against boat, same years'] = {'years': len(j), 'correlation': round(float(np.corrcoef(s[j], b[j])[0, 1]), 3)}; print(R['August, daily against boat, same years'])
    R['yearly August'] = {str(a): round(float(c), 2) for a, c in s.items()}; json.dump(R, open(HERE + '/result.json', 'w'), indent=1); s.round(2).rename_axis('year').rename('august_c').to_csv(HERE + '/years.csv', lineterminator='\n')
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    plt.rcParams.update({'figure.facecolor': '#0d1117', 'axes.facecolor': '#0d1117', 'text.color': '#dbe2ea', 'axes.labelcolor': '#dbe2ea', 'xtick.color': '#9aa7b5', 'ytick.color': '#9aa7b5', 'axes.edgecolor': '#2b3442', 'font.size': 12})
    p, a = plt.subplots(figsize=(11, 4.6), layout='constrained'); a.bar(s.index, s.values, color=['#f2a33a' if c > 0 else '#5aa9e6' for c in s], width=.8); a.plot(x, np.median(s.values) + T.slope(x, s.values) * (x - np.median(x)), color='#ffffff', lw=2)
    a.set(title="Finland's lakes and rivers in August, compared with the average year", ylabel='Degrees C'); a.spines[['top', 'right']].set_visible(False); p.savefig(HERE + '/warming.png', dpi=130)
