"""Is there less snow in Finland than before? Follows plan.md. usage: python3 snow/FI/test.py CLEAN.csv WALKS.csv     needs numpy, pandas, matplotlib. Writes result.json, years.csv and march.png
The slope and the shuffles are the sea's own, from sea/FI/test.py. The ice test uses the functions here."""
import importlib.util, json, os, sys
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('seatest', HERE + '/../../sea/FI/test.py'); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T)


def years(q, seen=10, wide=30):
    """q: place, y, t. What each year was like, from the average year: place + year, one value for each"""
    while True:
        a = len(q); q = q[q.groupby('place').y.transform('nunique') >= seen]; q = q[q.groupby('y').place.transform('size') >= wide]
        if len(q) == a: break
    p = pd.factorize(q.place)[0]; yi, ys = pd.factorize(q.y, sort=True); t = q.t.values.astype(float); Y = np.zeros(len(ys))
    for _ in range(20000):
        P = np.bincount(p, t - Y[yi]) / np.bincount(p); Y1 = np.bincount(yi, t - P[p]) / np.bincount(yi); Y1 -= Y1.mean(); e = abs(Y1 - Y).max(); Y = Y1
        if e < 1e-6: break
    return pd.Series(Y, index=ys), q.place.nunique(), float(t.mean())


def job(a): seed, s, k, mean, n = a; T.g = np.random.default_rng(seed); b, c = T.trend(s, n); return {'years': f'{s.index[0]}-{s.index[-1]}', 'n_years': len(s), 'places': k, 'usual': round(mean, 1), 'change_per_decade': b, 'chance_percent': float(c)}


def fake(a):
    """Made-up years with the real ups and downs and the real memory, with a set change. Share that pass at 5 %"""
    seed, x, sd, ph, w, n = a; g = np.random.default_rng(seed); T.g = g; k = 0
    for _ in range(n):
        e = np.zeros(len(x)); e[0] = g.normal(0, sd)
        for i in range(1, len(x)): e[i] = ph * e[i - 1] + g.normal(0, sd * np.sqrt(1 - ph * ph))
        k += T.trend(pd.Series(e + w / 10 * x, index=x.astype(int)), 200)[1] < 5
    return k


def run(Y, main, sizes, R, n=10000):
    """Tests every entry of Y (name: series, places, usual), adds the main one without its first and last ten years, and made-up years"""
    s, k, m = Y[main]; Y[main + ', without the first ten years'] = (s[s.index > s.index[0] + 9], k, m); Y[main + ', without the last ten years'] = (s[s.index <= s.index[-1] - 10], k, m)
    x = s.index.values.astype(float); r = s.values - T.slope(x, s.values) * (x - x.mean()); r -= r.mean(); ph = max(0, np.corrcoef(r[1:], r[:-1])[0, 1]); sd = r.std()
    with ProcessPoolExecutor(6) as X:
        A = X.map(job, [(i, *Y[q], n) for i, q in enumerate(Y)]); F = [X.map(fake, [(99 + i + j * 10, x, sd, ph, w, 40) for i in range(5)]) for j, w in enumerate((0, *sizes))]
        for q, a in zip(Y, A): R[q] = a; print(q, a, flush=True)
        for w, f in zip((0, *sizes), F): q = f'made up, change of {w} per decade: passes, percent'; R[q] = sum(f) / 2; print(q, R[q])


def draw(s, path, title, unit, up, down):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; x = s.index.values.astype(float)
    plt.rcParams.update({'figure.facecolor': '#0d1117', 'axes.facecolor': '#0d1117', 'text.color': '#dbe2ea', 'axes.labelcolor': '#dbe2ea', 'xtick.color': '#9aa7b5', 'ytick.color': '#9aa7b5', 'axes.edgecolor': '#2b3442', 'font.size': 12})
    p, a = plt.subplots(figsize=(11, 4.6), layout='constrained'); a.bar(s.index, s.values, color=[up if c > 0 else down for c in s], width=.8); a.plot(x, np.median(s.values) + T.slope(x, s.values) * (x - np.median(x)), color='#ffffff', lw=2)
    a.set(title=title, ylabel=unit); a.spines[['top', 'right']].set_visible(False); p.savefig(path, dpi=130)


if __name__ == '__main__':
    d = pd.read_csv(sys.argv[1], usecols=['id', 'lat', 'day', 'snow_cm']); d['y'] = d.day.str[:4].astype(int); d['m'] = d.day.str[5:7].astype(int); d['dd'] = d.day.str[8:].astype(int)
    R = {'station_days': len(d), 'stations': int(d.id.nunique()), 'first': d.day.min(), 'last': d.day.max()}; print(R); lat = d.groupby('id').lat.last()
    q = d[(d.m == 3) & d.dd.between(10, 20)].groupby(['id', 'y']).snow_cm.agg(['mean', 'size']).reset_index(); q = q[q['size'] >= 8].rename(columns={'id': 'place', 'mean': 't'}); q = q[q.y >= 1959]
    w = d[(d.m >= 10) | (d.m <= 5)]; w = w.assign(y=w.y + (w.m >= 10), on=w.snow_cm >= 1).groupby(['id', 'y']).on.agg(['sum', 'size']).reset_index(); w = w[(w['size'] >= 238) & (w.y >= 1960)].rename(columns={'id': 'place', 'sum': 't'})
    v = pd.read_csv(sys.argv[2]); v['t'] = pd.to_datetime(v.day); v['off'] = (v.t - pd.to_datetime(v.day.str[:4] + '-03-16')).dt.days.abs(); v = v[v.off <= 7].assign(y=v.day.str[:4].astype(int)).sort_values('off').drop_duplicates(['id', 'y'])
    v = v.rename(columns={'id': 'place'})[['place', 'y', 'water_mm']].rename(columns={'water_mm': 't'}); M = 'mid-March depth, cm'; n = q.place.map(lat)
    Y = {M: years(q), 'snow days, October to May': years(w), 'water in the snow, mid-March, mm': years(v, 10, 8), M + ', to 2005': years(q[q.y <= 2005]), 'snow days, to 2005 (added after the results)': years(w[w.y <= 2005]), 'snow days, south of 64 degrees (added)': years(w[w.place.map(lat) < 64], 10, 8), 'snow days, north of 64 degrees (added)': years(w[w.place.map(lat) >= 64], 10, 8), M + ', south of 64 degrees': years(q[n < 64], 10, 8), M + ', north of 64 degrees': years(q[n >= 64], 10, 8)}
    run(Y, M, (-2, -4), R); a, b = Y[M][0], Y['water in the snow, mid-March, mm'][0]; j = a.index.intersection(b.index); R['depth against snow walks, same years'] = {'years': len(j), 'correlation': round(float(np.corrcoef(a[j], b[j])[0, 1]), 3)}; print(R['depth against snow walks, same years'])
    R['yearly ' + M] = {str(i): round(float(c), 1) for i, c in a.items()}; json.dump(R, open(HERE + '/result.json', 'w'), indent=1); a.round(1).rename_axis('year').rename('march_cm').to_csv(HERE + '/years.csv', lineterminator='\n')
    draw(a, HERE + '/march.png', 'Snow in Finland in the middle of March, compared with the average year', 'Centimetres', '#b9dcff', '#c9a26b')
