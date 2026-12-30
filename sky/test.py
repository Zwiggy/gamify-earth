"""Day, night and eclipse lightning, as set out in plan.md. usage: python3 sky/test.py FOLDER_FROM_FETCH     writes sky/result.json and sky/daynight.png
--fake removes half of the eclipse flashes, to see whether the test can find that."""
import glob, json, os, sys
import numpy as np
from sky import look
F = sys.argv[1]; FAKE = '--fake' in sys.argv; HERE = os.path.dirname(os.path.abspath(__file__)); g = np.random.default_rng(7); R = {}
SOLAR = '2019-07-02 2020-12-14 2021-06-10 2023-10-14 2024-04-08 2024-10-02 2026-08-12'.split()
LUNAR = '2019-01-21 2021-05-26 2022-05-16 2022-11-08 2025-03-14 2026-03-03'.split()
days = range(-5, 6)


def load(n):
    z = np.load(f'{F}/{n}.npz'); return z['f'], z['start'], int(z['wanted'])


def eclipse(kind, d):
    """Flashes of the 11 days, in the places and at the clock times of the eclipse; second row: the hour after."""
    files = {k: load(f'{kind}-{d}-{k:+d}') for k in days}; c = np.zeros((2, 11)); got = []; common = None
    step = 240 if kind == 'solar' else 720; first = files[0][1][0]; slot = lambda s, k: np.round((s - k * 86400 - first) / step).astype(int)   # which of the planned moments; files start a few seconds apart from day to day
    full = max(len(v[1]) for v in files.values()); use = [k for k in days if k == 0 or len(files[k][1]) >= .9 * full]   # a day with a gap is left out
    for k in use:                                                                # only times that every day has
        q = set(slot(files[k][1], k).tolist()); common = q if common is None else common & q; got.append(len(files[k][1]))
    c[:, [i for i, k in enumerate(days) if k not in use]] = np.nan
    for i, k in enumerate(days):
        if k not in use: continue
        f, st, w = files[k]; f = f[np.isin(slot(f[:, 0], k), list(common))]; t = f[:, 0] - k * 86400
        for u in np.unique(t):
            q = f[t == u]; la, lo = q[:, 2], q[:, 3]
            if kind == 'lunar': c[0, i] += (look(u, la, lo)[1] > 0).sum(); continue
            hit = look(u, la, lo)[2] >= .5; late = ~hit & np.any([look(u - 600 * j, la, lo)[2] >= .5 for j in range(1, 7)], axis=0)
            if FAKE and k == 0: hit = hit & (g.random(len(q)) < .5)
            c[0, i] += hit.sum(); c[1, i] += late.sum()
    return c, len(common), min(got), w


def together(rows):
    """Mean rank of the eclipse day (0 to 1), and how often chance is at least as far from the middle: each day is as likely as any other."""
    rows = [np.r_[r[5], np.delete(r, 5)] for r in rows]; rows = [r[~np.isnan(r)] for r in rows]; rows = [r for r in rows if r[1:].sum() >= 100]; n = len(rows)
    if not n: return None
    rk = [np.array([((r < v).sum() + ((r == v).sum() - 1) / 2) / (len(r) - 1) for v in r]) for r in rows]; me = np.mean([v[0] for v in rk])
    sim = np.mean([v[g.integers(0, len(v), 200000)] for v in rk], axis=0)
    return {'eclipses': n, 'mean_rank': round(float(me), 3), 'chance_percent': round(100 * float((abs(sim - .5) >= abs(me - .5) - 1e-9).mean()), 2)}


for kind, L in (('solar', SOLAR), ('lunar', LUNAR)):
    rows = []
    for d in L:
        c, n, least, want = eclipse(kind, d); rows.append(c); o = np.delete(c[0], 5); o = o[~np.isnan(o)]
        r = R[f'{kind} {d}'] = {'times_compared': n, 'times_wanted': want, 'eclipse_day': int(c[0, 5]), 'other_days': o.astype(int).tolist(), 'ratio_to_median': round(float(c[0, 5] / max(np.median(o), 1)), 2)}
        if kind == 'solar': r['hour_after'] = int(c[1, 5]); r['hour_after_other_days'] = [int(v) for v in np.delete(c[1], 5) if v == v]
        print(kind, d, r, flush=True)
    R[f'{kind} together'] = together([c[0] for c in rows]); print('TOGETHER', kind, R[f'{kind} together'])
    if kind == 'solar': R['hour after together'] = together([c[1] for c in rows]); print('TOGETHER hour after', R['hour after together'])
if FAKE: sys.exit()

# Day and night, 2024. Area watched: 1-degree squares that had a flash in the sample.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.path import Path
B = json.load(open(os.path.join(HERE, '..', 'data', 'borders.json')))
Y = [load(os.path.basename(p)[:-4]) for p in sorted(glob.glob(F + '/year-*.npz'))]; f = np.concatenate([y[0] for y in Y]); st = np.concatenate([y[1] for y in Y]); f = f[np.argsort(f[:, 0], kind='stable')]
la, lo = np.floor(f[:, 2]).astype(int), np.floor(f[:, 3]).astype(int); cells = np.array(sorted(set(zip(la.tolist(), lo.tolist())))); C = cells + .5; land = np.zeros(len(C), bool)
for b in B.values():
    for r in b['rings']: land |= Path(np.array(r)[:, :2]).contains_points(C[:, ::-1])
idx = {tuple(c): i for i, c in enumerate(cells.tolist())}; w = np.cos(np.radians(C[:, 0])) * 12364; fl = land[[idx[x] for x in zip(la.tolist(), lo.tolist())]]
sun = np.concatenate([look(t, f[f[:, 0] == t, 2], f[f[:, 0] == t, 3])[0] for t in np.unique(f[:, 0])]); E = np.arange(-90, 91, 10); ex = np.zeros((2, 18)); exh = np.zeros((2, 24))
for t in st:
    s = look(t, C[:, 0], C[:, 1])[0]; h = ((t / 3600 + C[:, 1] / 15) % 24).astype(int)
    for q in (0, 1): ex[q] += np.histogram(s[land == q], E, weights=w[land == q])[0]; exh[q] += np.bincount(h[land == q], w[land == q], 24)
hr = ((f[:, 0] / 3600 + f[:, 3] / 15) % 24).astype(int); rate = lambda n, a: np.where(a > a.max() * .005, n / np.maximum(a, 1) * 180 * 1e6, np.nan)   # per 20 s and km2 -> per hour and million km2
bys = np.array([rate(np.histogram(sun[fl == q], E)[0], ex[q]) for q in (0, 1)]); byh = np.array([rate(np.bincount(hr[fl == q], minlength=24), exh[q]) for q in (0, 1)]); day = sun > -.83; area = f[:, 4]
R['day and night 2024'] = {'files': len(st), 'flashes': len(f), 'by_day_percent': round(100 * float(day.mean()), 1), 'land_by_day_percent': round(100 * float(day[fl].mean()), 1), 'sea_by_day_percent': round(100 * float(day[~fl].mean()), 1),
    'median_area_km2_day_night': [round(float(np.median(area[day]))), round(float(np.median(area[~day])))], 'peak_hour_land_sea': [int(np.nanargmax(byh[1])), int(np.nanargmax(byh[0]))],
    'land_per_hour_and_million_km2_by_solar_hour': np.round(byh[1]).tolist(), 'sea_per_hour_and_million_km2_by_solar_hour': np.round(byh[0]).tolist()}
print(json.dumps(R['day and night 2024'])); json.dump(R, open(os.path.join(HERE, 'result.json'), 'w'), indent=1)
plt.rcParams.update({'figure.facecolor': '#0d1117', 'axes.facecolor': '#0d1117', 'text.color': '#dbe2ea', 'axes.labelcolor': '#dbe2ea', 'xtick.color': '#9aa7b5', 'ytick.color': '#9aa7b5', 'axes.edgecolor': '#2b3442', 'font.size': 12})
a = plt.subplots(1, 2, figsize=(13, 4.8), layout='constrained')[1]
for q, c, n in ((1, '#f2a33a', 'Land'), (0, '#6fb7ff', 'Sea')):
    a[0].plot(np.arange(24) + .5, byh[q], color=c, lw=2.5, label=n); a[1].plot(E[:-1] + 5, bys[q], color=c, lw=2.5, marker='o', label=n)
a[0].set(title="By the Sun's own clock (12 = Sun at its highest)", xlabel='Local solar hour', ylabel='Flashes per hour and million km²', xlim=(0, 24), xticks=range(0, 25, 3))
a[1].set(title='By the height of the Sun', xlabel='Degrees above the horizon (shaded: night)'); a[1].axvspan(-90, -.83, color='#1b2540', zorder=0)
for q in a: q.legend(frameon=False); q.set_ylim(0); q.spines[['top', 'right']].set_visible(False)
plt.savefig(os.path.join(HERE, 'daynight.png'), dpi=130)
