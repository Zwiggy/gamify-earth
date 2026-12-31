"""Does the spring flood come earlier in Estonia's rivers, and do its lakes rise less
in spring? Follows rivers/EE/plan.md and levels/EE/plan.md, Finland's test shape.
usage: python3 rivers/EE/test.py flow|level CLEAN.csv   needs numpy, pandas, matplotlib
Writes result.json, years.csv and spring.png/rise.png into rivers/EE or levels/EE.
Each place only with itself; median pairwise slope per decade; chance from 10,000
shuffles of five-year blocks, two-sided. Unchecked current year (2026) is left out."""
import json, os, sys
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
G = np.random.default_rng(20261231)
SEEN, WIDE = 20, 5


def slope(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    i, j = np.triu_indices(len(x), 1)
    return float(np.median((y[j] - y[i]) / (x[j] - x[i])) * 10)


def trend(s, n=10000):
    """Slope per decade and how often five-year-block shuffles do as well, percent."""
    x = s.index.values.astype(float); y = s.values.astype(float)
    b = slope(x, y); blocks = [y[i:i + 5] for i in range(0, len(y), 5)]
    hits = 0
    for _ in range(n):
        order = G.permutation(len(blocks))
        hits += abs(slope(x, np.concatenate([blocks[i] for i in order]))) >= abs(b)
    return round(b, 3), round(100 * (hits + 1) / (n + 1), 3)


def years(q, seen=SEEN, wide=WIDE):
    """q: place, y, t -> yearly figure from the average year, places, usual."""
    while True:
        a = len(q)
        q = q[q.groupby('place').y.transform('nunique') >= seen]
        q = q[q.groupby('y').place.transform('size') >= wide]
        if len(q) == a:
            break
    if q.empty:
        return pd.Series(dtype=float), 0, float('nan')
    p = pd.factorize(q.place)[0]; yi, ys = pd.factorize(q.y, sort=True)
    t = q.t.values.astype(float); Y = np.zeros(len(ys))
    for _ in range(20000):
        P = np.bincount(p, t - Y[yi]) / np.bincount(p)
        Y1 = np.bincount(yi, t - P[p]) / np.bincount(yi); Y1 -= Y1.mean()
        if abs(Y1 - Y).max() < 1e-6:
            Y = Y1; break
        Y = Y1
    return pd.Series(Y, index=ys), int(q.place.nunique()), float(t.mean())


def grids(path):
    d = pd.read_csv(path, usecols=['id', 'day', 'value', 'part'])
    d = d[d.day.str[:4].astype(int) <= 2025]
    t = pd.to_datetime(d.day); k = (t.dt.month == 2) & (t.dt.day == 29)
    d, t = d[~k], t[~k]; leap = t.dt.is_leap_year & (t.dt.month > 2)
    d = d.assign(y=t.dt.year.values, j=(t.dt.day_of_year - leap).values - 1)
    O = {}
    for (i, h), q in d.groupby(['id', 'part']):
        a = q.y.min(); G_ = np.full((q.y.max() - a + 1, 365), np.nan)
        G_[q.y - a, q.j] = q.value; O[i, h] = a, G_
    return O


def full(G_, a, b):
    return np.isfinite(G_[:, a:b]).mean(1) >= .9


def fill(v):
    i = np.arange(len(v)); k = np.isfinite(v)
    return np.interp(i, i[k], v[k])


def flow(i, a, G_):
    R = []; Y = a + np.arange(len(G_)); h = 181
    for r, y in zip(G_[full(G_, 0, h)], Y[full(G_, 0, h)]):
        v = fill(r[:h]); c = v.cumsum()
        if c[-1] > 0:
            R += [(i, y, 'mid', float(np.interp(.5, c / c[-1], np.arange(h) + 1.))),
                  (i, y, 'peak', int(v.argmax()) + 1)]
    ok = full(G_, 0, 365)
    for r, y in zip(G_[ok], Y[ok]):
        v = fill(r)
        R += [(i, y, 'april', 100 * v[90:120].sum() / v.sum()),
              (i, y, 'year', v.mean())]
    Q = np.vstack([np.full(365, np.nan), G_])[:-1]
    U = np.hstack([Q[:, 334:], G_[:, :59]])
    for r, y in zip(U[full(U, 0, U.shape[1])], Y[full(U, 0, U.shape[1])]):
        R.append((i, y, 'winter', np.nanmean(r)))
    k = full(G_, 151, 273)
    for r, y in zip(G_[k], Y[k]):
        R.append((i, y, 'low', np.convolve(fill(r[151:273]), np.ones(7) / 7, 'valid').min()))
    return R


def level(i, a, G_):
    R = []; Y = a + np.arange(len(G_)); T = full(G_, 0, 243)
    for r, y in zip(G_[T], Y[T]):
        v = fill(r[:243]); p = 59 + int(v[59:].argmax())
        R += [(i, y, 'rise', v[p] - v[:p + 1].min()), (i, y, 'peak', p + 1)]
    k = full(G_, 0, 365) & full(G_, 0, 90)
    return R + [(i, y, 'winter', np.nanmean(r[:90]) - np.nanmean(r))
                for r, y in zip(G_[k], Y[k])]


def job(s, k, mean):
    b, c = trend(s)
    return {'years': f'{s.index[0]}-{s.index[-1]}', 'n_years': len(s), 'places': k,
            'usual': round(mean, 2), 'change_per_decade': b, 'chance_percent': c}


def fake(s, sizes):
    """Made-up years, real ups/downs/memory, set change: share passing at 5 %."""
    x = s.index.values.astype(float)
    r = s.values - slope(x, s.values) / 10 * (x - x.mean()); r -= r.mean()
    ph = max(0.0, np.corrcoef(r[1:], r[:-1])[0, 1]); sd = r.std(); out = {}
    for w in (0, *sizes):
        hits = 0
        for _ in range(200):
            e = np.zeros(len(x)); e[0] = G.normal(0, sd)
            for i in range(1, len(x)):
                e[i] = ph * e[i - 1] + G.normal(0, sd * np.sqrt(1 - ph * ph))
            hits += trend(pd.Series(e + w / 10 * x, index=x.astype(int)), 200)[1] < 5
        out[f'made up, change of {w} per decade: passes, percent'] = hits / 2
    return out


def draw(s, path, title, unit):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    x = s.index.values.astype(float)
    plt.rcParams.update({'figure.facecolor': '#0d1117', 'axes.facecolor': '#0d1117',
        'text.color': '#dbe2ea', 'axes.labelcolor': '#dbe2ea', 'xtick.color': '#9aa7b5',
        'ytick.color': '#9aa7b5', 'axes.edgecolor': '#2b3442', 'font.size': 12})
    f, a = plt.subplots(figsize=(11, 4.6), layout='constrained')
    a.bar(s.index, s.values, color=['#6fb7ff' if c > 0 else '#f2a33a' for c in s], width=.8)
    a.plot(x, np.median(s.values) + slope(x, s.values) / 10 * (x - np.median(x)),
           color='#ffffff', lw=2)
    a.set(title=title, ylabel=unit); a.spines[['top', 'right']].set_visible(False)
    f.savefig(path, dpi=130)


if __name__ == '__main__':
    kind, path = sys.argv[1:3]
    A = pd.read_csv(path, usecols=['id', 'name', 'lat', 'lon', 'water', 'basin', 'regulated'],
                    dtype={'regulated': str}).drop_duplicates('id').set_index('id')
    d = pd.DataFrame([(*r, h) for (i, h), (a, G_) in grids(path).items()
                      for r in (flow if kind == 'flow' else level)(i, a, G_)],
                     columns=['place', 'y', 'q', 't', 'part'])
    d['share'] = 100 * d.t / d.groupby(['place', 'part', 'q']).t.transform('mean')
    free = A.index[A.regulated == 'no']; other = A.index[A.regulated != 'no']

    def pick(q, places, share=False, seen=SEEN, wide=WIDE):
        z = d[(d.q == q) & d.place.isin(places)].copy()
        z['place'] = z.place * 10 + z.part
        z = z[['place', 'y', 'share' if share else 't']].rename(columns={'share': 't'})
        return years(z[np.isfinite(z.t)], seen, wide)

    R = {'places': len(A), 'unregulated places': len(free)}
    if kind == 'flow':
        M = "middle of the half-year's water, day of the year"
        Y = {M: pick('mid', free), 'day of the highest flow': pick('peak', free),
             "April's share of the year's flow, percentage points": pick('april', free),
             'winter flow, percent of usual': pick('winter', free, True),
             'summer low flow, percent of usual': pick('low', free, True),
             'whole year, percent of usual': pick('year', free, True),
             M + ', places kept apart': pick('mid', other)}
        # described groups among the unregulated
        groups = {'south-east upland': ['Korela', 'Taheva', 'Kirumpää', 'Tõlliste'],
                  'Pandivere karst and north': ['Tõrve', 'Vanaküla', 'Arbavere', 'Sämi', 'Pudisoo', 'Varangu'],
                  'west lowland and islands': ['Oore', 'Kasari', 'Audru', 'Luguse', 'Uue-Lõve', 'Elu'],
                  'north coast': ['Keila', 'Hüüru', 'Vihterpalu', 'Alajõe', 'Roostoja', 'Separa']}
        by_name = {v: k for k, v in A.name.items()}
        for gname, names in groups.items():
            ids = [by_name[n] for n in names if n in by_name]
            Y[M + ', ' + gname] = pick('mid', ids, wide=2)
        made = (-1, -2); OUT = HERE; pic = '/spring.png'
        title = "The middle of the spring water in Estonia's unregulated rivers, against the average year"
        unit = 'Days later (up) or earlier (down)'
    else:
        M = 'spring rise, cm'
        Y = {M: pick('rise', free, wide=3), 'day of the highest level': pick('peak', free, wide=3),
             'winter against the year, cm': pick('winter', free, wide=3),
             M + ', regulated reservoir': pick('rise', other, seen=10, wide=1)}
        # Peipsi as one lake: average its three gauges' yearly rises first
        peipsi = A.index[A.water == 'Peipsi']
        z = d[(d.q == 'rise')].copy()
        z['lake'] = z.place.map(lambda i: 'Peipsi' if i in peipsi else A.water.get(i, i))
        z = z[z.place.isin(free)].groupby(['lake', 'y']).t.mean().reset_index() \
             .rename(columns={'lake': 'place'})
        Y[M + ', Peipsi counted once'] = years(z, SEEN, 2)
        for sid in free:
            Y[M + ', ' + A.name[sid] + ' alone'] = pick('rise', [sid], wide=1)
        made = (-2, -5); OUT = HERE + '/../../levels/EE'; pic = '/rise.png'
        title = "How much Estonia's unregulated lakes rise in spring, against the average year"
        unit = 'Centimetres'
    s, k, m = Y[M]
    Y[M + ', without the first ten years'] = (s[s.index > s.index[0] + 9], k, m)
    Y[M + ', without the last ten years'] = (s[s.index <= s.index[-1] - 10], k, m)
    for q, (series, places, usual) in Y.items():
        if len(series) >= 10:
            R[q] = job(series, places, usual); print(q, R[q], flush=True)
    R.update(fake(s, made))
    for q in list(R):
        if q.startswith('made up'):
            print(q, R[q])
    R['yearly ' + M] = {str(a): round(float(b), 1) for a, b in s.items()}
    json.dump(R, open(OUT + '/result.json', 'w'), indent=1)
    s.round(1).rename_axis('year').rename('value').to_csv(OUT + '/years.csv', lineterminator='\n')
    draw(s, OUT + pic, title, unit)
