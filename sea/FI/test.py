"""Has Finland's sea warmed? Follows plan.md. usage: python3 sea/FI/test.py SAMPLES.csv FMI_DAYS.csv     needs numpy, pandas, matplotlib. Writes result.json and warming.png"""
import json, os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); g = np.random.default_rng(7); R = {}
MON = 'January February March April May June July August September October November December'.split()


def clean(path):
    d = pd.read_csv(path, dtype={'flag': str, 'abroad': str}); n = len(d); d = d[d.abroad.isna() & d.flag.isna() & d.temp_c.between(-1, 28)]
    t = pd.to_datetime(d.time); return d.assign(y=t.dt.year, m=t.dt.month, day=t.dt.day), n


def years(d, m, seen=10, wide=30, places=False):
    """What each year was like in month m, in degrees from the average year: place + year + day of the month, one value per place and year."""
    q = d[d.m == m].groupby(['place', 'y']).agg(t=('temp_c', 'mean'), day=('day', 'mean')).reset_index()
    while True:                                                                    # both limits have to hold together
        a = len(q); q = q[q.groupby('place').y.transform('nunique') >= seen]; q = q[q.groupby('y').place.transform('size') >= wide]
        if len(q) == a: break
    if not len(q): return None, 0
    p, y = pd.factorize(q.place)[0], pd.factorize(q.y, sort=True); yi, ys = y; t, x = q.t.values, q.day.values - 15.5; P, Y, b = np.zeros(p.max() + 1), np.zeros(len(ys)), 0.
    for _ in range(3000):
        P1 = np.bincount(p, t - Y[yi] - b * x) / np.bincount(p); Y1 = np.bincount(yi, t - P1[p] - b * x) / np.bincount(yi); Y1 -= Y1.mean(); b1 = ((t - P1[p] - Y1[yi]) * x).sum() / (x * x).sum(); e = max(abs(Y1 - Y).max(), abs(b1 - b)); P, Y, b = P1, Y1, b1
        if e < 1e-7: break
    if places: return pd.Series(Y, index=ys), pd.Series(P, index=pd.factorize(q.place)[1])
    return pd.Series(Y, index=ys), q.place.nunique()


def slope(x, v): i, j = np.triu_indices(len(x), 1); return float(np.median((v[j] - v[i]) / (x[j] - x[i])))


def trend(s, n=10000):
    x, v = s.index.values.astype(float), s.values; a = slope(x, v); B = [np.arange(i, min(i + 5, len(v))) for i in range(0, len(v), 5)]; i, j = np.triu_indices(len(x), 1); dx = x[j] - x[i]
    k = sum(abs(np.median((w[j] - w[i]) / dx)) >= abs(a) for w in (v[np.concatenate([B[q] for q in g.permutation(len(B))])] for _ in range(n))); return round(10 * a, 3), round(100 * (k + 1) / (n + 1), 2)


if __name__ == '__main__':
    d, n = clean(sys.argv[1]); R['samples'], R['used_after_cleaning'], R['first'], R['last'] = n, len(d), int(d.y.min()), int(d.y.max()); S = {}; print(R)
    for m in (8, 5, 6, 7, 9, 10):
        S[m], k = years(d, m); s = S[m]; sl, ch = trend(s); R[MON[m - 1]] = {'years': f'{s.index[0]}-{s.index[-1]}', 'n_years': len(s), 'places': k, 'degrees_per_decade': sl, 'chance_percent': ch}; print(MON[m - 1], R[MON[m - 1]], flush=True)
    s = S[8]; R['August without first ten years'] = trend(s[s.index > s.index[0] + 9], 2000); R['August without last ten years'] = trend(s[s.index <= s.index[-1] - 10], 2000); print({k: v for k, v in R.items() if 'without' in k})
    A = {'Gulf of Finland': (d.lon > 23.0) & (d.lat < 60.9), 'Archipelago Sea and Aland': (d.lon <= 23.0) & (d.lat < 60.7), 'Bothnian Sea': (d.lat >= 60.7) & (d.lat < 62.8) & (d.lon < 23), 'Bothnian Bay and the Quark': d.lat >= 62.8}
    for a, q in A.items(): s, k = years(d[q], 8); R['August, ' + a] = {'years': f'{s.index[0]}-{s.index[-1]}', 'n_years': len(s), 'places': k, 'degrees_per_decade': trend(s, 1)[0]}; print(a, R['August, ' + a])
    # made-up years: runs of warm years like the real ones, with and without warming
    s = S[8]; x = s.index.values.astype(float); r = s.values - slope(x, s.values) * (x - x.mean()); r -= r.mean(); ph = max(0, np.corrcoef(r[1:], r[:-1])[0, 1]); sd = r.std()
    def fake(w):
        e = np.zeros(len(x)); e[0] = g.normal(0, sd)
        for i in range(1, len(x)): e[i] = ph * e[i - 1] + g.normal(0, sd * np.sqrt(1 - ph * ph))
        return pd.Series(e + w / 10 * x, index=s.index)
    R['made up, no warming: passes, percent'] = round(100 * np.mean([trend(fake(0), 200)[1] < 5 for _ in range(200)]), 1); R['made up, 0.3 per decade: found, percent'] = round(100 * np.mean([trend(fake(.3), 200)[1] < 5 for _ in range(100)]), 1); print({k: v for k, v in R.items() if 'made up' in k}, 'year to year', round(sd, 2), 'memory', round(ph, 2))
    # hand samples against the automatic stations
    f = pd.read_csv(sys.argv[2]); f = f[f.mean_c.between(-1, 28)]; D = d.assign(date=d.time.str[:10]).merge(f[['name', 'lat', 'lon', 'day', 'mean_c']].rename(columns={'day': 'date', 'lat': 'la', 'lon': 'lo', 'name': 'station'}), on='date')
    km = np.hypot((D.lat - D.la) * 111.2, (D.lon - D.lo) * 111.2 * np.cos(np.radians(D.la))); D = D[km < 10]; e = D.temp_c - D.mean_c
    R['hand minus station'] = {'pairs': len(D), 'median': round(float(e.median()), 2), 'half_within': round(float((e - e.median()).abs().median()), 2), 'correlation': round(float(np.corrcoef(D.temp_c, D.mean_c)[0, 1]), 3)}; print(R['hand minus station'])
    R['yearly August'] = {str(k): round(float(v), 2) for k, v in S[8].items()}; json.dump(R, open(HERE + '/result.json', 'w'), indent=1)
    S[8].round(2).rename_axis('year').rename('august_c').to_csv(HERE + '/years.csv', lineterminator='\n')
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    plt.rcParams.update({'figure.facecolor': '#0d1117', 'axes.facecolor': '#0d1117', 'text.color': '#dbe2ea', 'axes.labelcolor': '#dbe2ea', 'xtick.color': '#9aa7b5', 'ytick.color': '#9aa7b5', 'axes.edgecolor': '#2b3442', 'font.size': 12}); s = S[8]; x = s.index.values.astype(float)
    p, a = plt.subplots(figsize=(11, 4.6), layout='constrained'); a.bar(s.index, s.values, color=['#f2a33a' if v > 0 else '#5aa9e6' for v in s], width=.8); a.plot(x, np.median(s.values) + slope(x, s.values) * (x - np.median(x)), color='#ffffff', lw=2)
    a.set(title="Finland's sea in August, compared with the average year", ylabel='Degrees C'); a.spines[['top', 'right']].set_visible(False); p.savefig(HERE + '/warming.png', dpi=130)
