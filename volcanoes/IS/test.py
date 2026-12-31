"""Do small earthquakes warn before a volcano erupts? Follows volcanoes/IS/plan.md. usage: python3 volcanoes/IS/test.py DIR     (the folder fetch.py filled; needs numpy, pandas, matplotlib)
Writes result.json, before.csv (one row per eruption) and before.png."""
import glob, json, os, sys
from multiprocessing import Pool
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); KM, MAG, QUIET, SPAN = 20, 1., 60, 365; R0 = pd.Timestamp('1992-01-01')
E = {'GRV': '1996-09-30 1998-12-18 2004-11-01 2011-05-21', 'HEK': '2000-02-26', 'EYJ': '2010-03-20 2010-04-14', 'BAR': '2014-08-29',
     'FAG': '2021-03-19 2022-08-03 2023-07-10', 'REY': '2023-12-18 2024-01-14 2024-02-08 2024-03-16 2024-05-29 2024-08-22 2024-11-20 2025-04-01 2025-07-16'}
NEW = ('FAG', 'REY')        # the Reykjanes peninsula


def near(q, lat, lon): return np.hypot((q.latitude - lat) * 111.2, (q.longitude - lon) * 111.32 * np.cos(np.radians(lat))) <= KM


def daily(d):
    """Quakes a day around each volcano, from 1 January 1992"""
    q = pd.concat([pd.read_csv(f, usecols=['time', 'latitude', 'longitude', 'magnitude', 'type']) for f in sorted(glob.glob(d + '/quakes-*.csv'))]); n = len(q); q = q[(q.magnitude >= MAG) & (q.type.isna() | (q.type == 'earthquake'))]
    q['day'] = (pd.to_datetime(q.time, format='ISO8601', utc=True).dt.tz_localize(None) - R0).dt.days; end = int(q.day.max()); q = q[(q.day >= 0) & (q.day < end)]; V = {v['code']: v for v in json.load(open(d + '/volcanoes.json'))}
    return n, len(q), {c: np.bincount(q.day[near(q, *V[c]['geom_point']['coordinates'][::-1])], minlength=end) for c in E}


def weeks(x, w): return np.concatenate([np.full(w, np.nan), np.convolve(x, np.ones(w), 'valid')])[:len(x)]        # day t: quakes on the w days before t


def table(X, starts, w):
    """For every day t and volcano: the rank (0-100) of the w days before t among those within a year of it, eruptions left out"""
    O = {}
    for c, x in X.items():
        s = weeks(x, w); bad = np.isnan(s)
        for d in starts[c]: bad[d:d + QUIET + w] = True                       # the window t-w..t-1 touches d..d+59
        O[c] = s, bad
    return O


def rank(O, c, t):
    s, bad = O[c]; a, b = max(0, t - SPAN), min(len(s), t + SPAN + 1); r = s[a:b][~bad[a:b]]; return 50. if len(r) < 100 or np.isnan(s[t]) else 100 * ((r < s[t]).mean() + (r == s[t]).mean() / 2)


def score(O, starts, keep=None): return float(np.mean([rank(O, c, t) for c, T in starts.items() for t in T if keep is None or (c, t) in keep]))


def test(X, starts, w, n, g, keep=None):
    O = table(X, starts, w); real = score(O, starts, keep); L = len(next(iter(X.values()))); k = 0; A = {c: np.array([rank(O, c, t) for t in range(L)]) for c in X if starts[c]}; Z = np.zeros(n); m = 0
    # A[c][t] is the rank of day t, so moving the eruptions is only a look into the table
    for c, T in starts.items():
        T = [t for t in T if keep is None or (c, t) in keep]
        if T: h = g.integers(0, L, n); m += len(T); Z += sum(A[c][(t + h) % L] for t in T)
    Z /= m; return real, 100 * (1 + int((Z >= real).sum())) / (n + 1), m, A


def fake(a):
    k, up, X, T = a; r = np.random.default_rng(100 + k); L = len(next(iter(X.values()))); Y = {c: x.copy() for c, x in X.items()}; Q = {c: sorted((t + int(r.integers(0, L))) % L for t in D) for c, D in T.items()}
    if up:
        for c, D in Q.items():
            for t in D: b = max(0, t - 7); Y[c][b:t] = Y[c][b:t] + r.poisson(2 * max(.15, np.mean(X[c][max(0, t - 365):t + 365])), t - b)
    return test(Y, Q, 7, 500, r)[1] < 5


if __name__ == '__main__':
    g = np.random.default_rng(1); n, used, X = daily(sys.argv[1]); day = lambda s: (pd.Timestamp(s) - R0).days; T = {c: [day(s) for s in v.split()] for c, v in E.items()}; F = {}
    for c, D in T.items():
        for t in D:
            others = [u for u in D if u < t]; F[c, t] = not others or t - max(others) >= 365
    first = {k for k, v in F.items() if v}; L = len(next(iter(X.values()))); R = {'quakes in the files': n, 'of magnitude 1 or more, earthquakes, since 1992': used, 'days': L, 'eruptions': len(F)}
    for name, w, keep in (('7 days before', 7, None), ('1 day before', 1, None), ('30 days before', 30, None), ('7 days before, after a year of quiet', 7, first), ('7 days before, without Reykjanes', 7, {k for k in F if k[0] not in NEW})):
        r, p, m, A = test(X, T, w, 10000, g, keep); R[name] = {'average rank': round(r, 1), 'chance_percent': round(p, 2), 'eruptions': m}; print(name, R[name], flush=True)
        if name == '7 days before': A7 = A
    O = table(X, T, 7); O1 = table(X, T, 1); W = []
    for (c, t), q in sorted(F.items(), key=lambda v: v[0][1]):
        s, bad = O[c]; a, b = max(0, t - SPAN), min(L, t + SPAN + 1); W.append([c, str((R0 + pd.Timedelta(days=t)).date()), int(s[t]), float(np.median(s[a:b][~bad[a:b]])), round(rank(O, c, t), 1), int(O1[c][0][t]), round(rank(O1, c, t), 1), 'yes' if q else 'no'])
    B = pd.DataFrame(W, columns='volcano,eruption,quakes_7_days,usual_7_days,rank_7_days,quakes_last_day,rank_last_day,after_a_year_of_quiet'.split(',')); B.to_csv(H + '/before.csv', index=False, lineterminator='\n'); print(B.to_string())
    mid = float(B.rank_7_days.median()); busy = hit = 0
    for c in X:
        s, bad = O[c]; ok = [t for t in range(7, L - 7) if not bad[t]][::7]; b = [t for t in ok if A7[c][t] >= mid]; busy += len(b); hit += sum(any(t <= u < t + 7 for u in T[c]) for t in b)
    R['false alarms'] = {'rank of the middle eruption week': mid, 'separate weeks at least that busy': busy, 'followed by an eruption within 7 days': hit}; print(R['false alarms'])
    for up, k in ((False, 200), (True, 100)):
        with Pool(5) as pool: v = 100 * float(np.mean(pool.map(fake, [(i, up, X, T) for i in range(k)])))
        R['made up, ' + ('three times the usual quakes' if up else 'no link') + ': passes, percent'] = round(v, 1); print('fake', up, v, flush=True)
    json.dump(R, open(H + '/result.json', 'w'), indent=1)
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#e6edf3', 'font.size': 11}); f, a = plt.subplots(figsize=(10, 7), facecolor='#0d1117'); a.set_facecolor('#0d1117'); V = {v['code']: v['name'] for v in json.load(open(sys.argv[1] + '/volcanoes.json'))}; y = np.arange(len(B))[::-1]
    a.axvspan(0, 50, color='#161d27'); a.axvline(50, color='#7d8a98', lw=1, ls='--'); a.hlines(y, 50, B.rank_7_days, color='#3b4757', lw=2); a.scatter(B.rank_7_days, y, s=70, c=['#ff6b4a' if v == 'yes' else '#f2b04a' for v in B.after_a_year_of_quiet], zorder=3)
    a.set_yticks(y, [f'{V[c]}, {d}' for c, d in zip(B.volcano, B.eruption)]); a.set_xlim(0, 103); a.set_xlabel('Rank of the week before: 100 = no week within a year had more, 50 = an ordinary week'); a.set_title('Earthquakes in the week before each eruption (red: after a year of quiet)', fontsize=13); a.spines[:].set_visible(False); a.tick_params(length=0)
    f.text(.5, .01, 'Data: Icelandic Meteorological Office, CC BY 4.0, processed.', ha='center', fontsize=9, color='#9aa7b4'); f.tight_layout(rect=(0, .03, 1, 1)); f.savefig(H + '/before.png', dpi=110, facecolor=f.get_facecolor())
