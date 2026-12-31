"""Is there less snow in Estonia than before? Follows plan.md.
usage: python3 snow/EE/test.py CLEAN.csv     needs numpy, pandas, matplotlib
Writes result.json, years.csv and march.png next to this file. Each station is compared
only with itself; the slope is the middle of all slopes between pairs of years, against
10,000 shuffles of five-year blocks, as in Finland's snow test. The winter still going
on is left out: mid-month tests end in 2026, snow-day winters are named by spring year."""
import json, os, sys
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
g = np.random.default_rng(7)


def years(q, seen=10, wide=8):
    """q: place, y, t. What each year was like, from the average year: place + year."""
    while True:
        a = len(q)
        q = q[q.groupby('place').y.transform('nunique') >= seen]
        q = q[q.groupby('y').place.transform('size') >= wide]
        if len(q) == a:
            break
    p = pd.factorize(q.place)[0]
    yi, ys = pd.factorize(q.y, sort=True)
    t = q.t.values.astype(float)
    Y = np.zeros(len(ys))
    for _ in range(20000):
        P = np.bincount(p, t - Y[yi]) / np.bincount(p)
        Y1 = np.bincount(yi, t - P[p]) / np.bincount(yi)
        Y1 -= Y1.mean()
        e = abs(Y1 - Y).max()
        Y = Y1
        if e < 1e-9:
            break
    return pd.Series(Y, index=ys), q.place.nunique(), float(t.mean())


def slope(x, v):
    i, j = np.triu_indices(len(x), 1)
    return float(np.median((v[j] - v[i]) / (x[j] - x[i])))


def trend(s, n=10000):
    x, v = s.index.values.astype(float), s.values
    a = slope(x, v)
    B = [np.arange(i, min(i + 5, len(v))) for i in range(0, len(v), 5)]
    i, j = np.triu_indices(len(x), 1)
    dx = x[j] - x[i]
    sh = np.array([np.median((w[j] - w[i]) / dx)
                   for w in (v[np.concatenate([B[q] for q in g.permutation(len(B))])]
                             for _ in range(n))])
    k = int((np.abs(sh) >= abs(a)).sum())
    lo, hi = np.percentile(10 * sh, [2.5, 97.5])
    return round(10 * a, 3), round(100 * (k + 1) / (n + 1), 2), [round(float(lo), 2),
                                                                  round(float(hi), 2)]


def job(Y, key, n=10000):
    s, k, m = Y[key]
    b, c, rng = trend(s, n)
    return {'years': f'{s.index[0]}-{s.index[-1]}', 'n_years': len(s), 'places': k,
            'usual': round(m, 1), 'change_per_decade': b, 'chance_percent': c,
            'shuffle_range_per_decade': rng}


def fake(x, sd, ph, w, n=200):
    """Made-up years with the real ups and downs and memory, with a set change.
    Share that pass at 5 %, in percent."""
    k = 0
    for _ in range(n):
        e = np.zeros(len(x))
        e[0] = g.normal(0, sd)
        for i in range(1, len(x)):
            e[i] = ph * e[i - 1] + g.normal(0, sd * np.sqrt(1 - ph * ph))
        k += trend(pd.Series(e + w / 10 * x, index=x.astype(int)), 200)[1] < 5
    # trend returns change, chance percent, and the shuffle range
    return round(100 * k / n, 1)


def draw(s, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    x = s.index.values.astype(float)
    plt.rcParams.update({'figure.facecolor': '#0d1117', 'axes.facecolor': '#0d1117',
                         'text.color': '#dbe2ea', 'axes.labelcolor': '#dbe2ea',
                         'xtick.color': '#9aa7b5', 'ytick.color': '#9aa7b5',
                         'axes.edgecolor': '#2b3442', 'font.size': 12})
    p, a = plt.subplots(figsize=(11, 4.6), layout='constrained')
    a.bar(s.index, s.values, color=['#b9dcff' if v > 0 else '#c9a26b' for v in s], width=.8)
    a.plot(x, np.median(s.values) + slope(x, s.values) * (x - np.median(x)),
           color='#ffffff', lw=2)
    a.set(title='Snow in Estonia in the middle of March, compared with the average year',
          ylabel='Centimetres')
    a.spines[['top', 'right']].set_visible(False)
    p.savefig(path, dpi=130)


if __name__ == '__main__':
    d = pd.read_csv(sys.argv[1], usecols=['id', 'name', 'lat', 'lon', 'day', 'snow_cm'])
    d['y'] = d.day.str[:4].astype(int)
    d['m'] = d.day.str[5:7].astype(int)
    d['dd'] = d.day.str[8:].astype(int)
    R = {'station_days': len(d), 'stations': int(d.id.nunique()),
         'first': d.day.min(), 'last': d.day.max(),
         'days_at_least_1cm': int((d.snow_cm >= 1).sum())}
    print(R)
    lon = d.groupby('id').lon.last()

    def mid(month):
        q = d[(d.m == month) & d.dd.between(10, 20) & (d.y <= 2026)] \
            .groupby(['id', 'y']).snow_cm.agg(['mean', 'size']).reset_index()
        q = q[q['size'] >= 8].rename(columns={'id': 'place', 'mean': 't'})
        return q

    def snowdays(cm):
        w = d[((d.m >= 10) | (d.m <= 5)) & (d.y <= 2026)].copy()
        w['y'] = w.y + (w.m >= 10)
        w = w[w.y.between(1992, 2026)]
        w = w.assign(on=w.snow_cm >= cm).groupby(['id', 'y']).on \
            .agg(['sum', 'size']).reset_index()
        w = w[w['size'] >= 238].rename(columns={'id': 'place', 'sum': 't'})
        return w

    march = mid(3)
    Y = {'mid-March depth, cm': years(march),
         'snow days at least 1 cm, October to May': years(snowdays(1)),
         'snow days at least 10 cm, October to May': years(snowdays(10)),
         'snow days at least 20 cm, October to May': years(snowdays(20)),
         'mid-January depth, cm': years(mid(1)),
         'mid-February depth, cm': years(mid(2)),
         'mid-April depth, cm': years(mid(4)),
         'mid-March depth, west of 25.5E (described)':
             years(march[march.place.map(lon) < 25.5]),
         'mid-March depth, east of 25.5E (described)':
             years(march[march.place.map(lon) >= 25.5]),
         'mid-March depth, without Narva and Pärnu (described)':
             years(march[~march.place.isin(['AJNARV01', 'AJPARN01'])])}
    main = 'mid-March depth, cm'
    s = Y[main][0]
    Y[main + ', without the first ten years'] = (s[s.index > s.index[0] + 9], *Y[main][1:])
    Y[main + ', without the last ten years'] = (s[s.index <= s.index[-1] - 10], *Y[main][1:])
    for key in Y:
        R[key] = job(Y, key)
        print(key, R[key], flush=True)
    x = s.index.values.astype(float)
    r = s.values - slope(x, s.values) * (x - x.mean())
    r -= r.mean()
    ph = max(0, np.corrcoef(r[1:], r[:-1])[0, 1])
    sd = r.std()
    for w in (0, -2, -4):
        R[f'made up, change of {w} per decade: passes, percent'] = fake(x, sd, ph, w)
        print(w, R[f'made up, change of {w} per decade: passes, percent'])
    R['year to year sd, cm'] = round(float(sd), 2)
    R['memory'] = round(float(ph), 2)
    R['yearly mid-March depth, cm'] = {str(i): round(float(c), 1) for i, c in s.items()}
    json.dump(R, open(HERE + '/result.json', 'w'), indent=1, ensure_ascii=False)
    s.round(1).rename_axis('year').rename('march_cm').to_csv(
        HERE + '/years.csv', lineterminator='\n')
    draw(s, HERE + '/march.png')
