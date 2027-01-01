"""The clock check and the third test: does the field swing before lightning strikes nearby? usage: test-storms.py FOLDER ground-all.npy OUT.json"""
import json, sys
import numpy as np
from common import minutes, strokes
s = minutes(sys.argv[1]); t0 = int(s.index[0].timestamp()) // 60; v = s.to_numpy(); ok = ~np.isnan(v); T, D = strokes(sys.argv[2], t0 * 60, (t0 + len(v)) * 60); R = np.random.default_rng(3)
# clock: the jump between one minute and the next, around strokes within 5 km
j = np.abs(np.diff(v, prepend=np.nan)); m5 = np.unique((T[D < 5] // 60).astype(int) - t0); lag = {}
for k in range(-180, 181): i = m5 + k; i = i[(i > 0) & (i < len(v))]; lag[k] = float(np.nanmedian(j[i]))
best = sorted(lag, key=lag.get)[::-1][:4]; print('strongest jumps at minutes', [(k, round(lag[k])) for k in best], 'usual', round(np.median(list(lag.values()))))
near = np.unique(T[D < 10]); ev = near[np.diff(np.r_[-1e12, near]) > 3 * 3600]; far = T[D < 30]
win = lambda m: v[m - 30:m]; full = lambda m: m >= 30 and m <= len(v) and ok[m - 30:m].sum() >= 25; big = lambda m, lim=500: bool(np.nanmax(np.abs(win(m))) > lim)
E = [int(e // 60) - t0 for e in ev]; E = [e for e in E if full(e)]; C = []
for e in E:
    c = []
    for k in list(range(-15, 0)) + list(range(1, 16)):
        m = e + 1440 * k
        if full(m):
            u = (m + t0) * 60; a, b = np.searchsorted(far, [u - 10800, u + 3600])
            if a == b: c.append(m)
    C.append(c)
E, C = zip(*[(e, c) for e, c in zip(E, C) if c]); out = dict(clock_strongest_minute=best[0], clock_jump=round(lag[best[0]]), clock_usual_jump=round(float(np.median(list(lag.values())))), strokes_10km=len(near), events_all=len(ev), events=len(E), controls=sum(map(len, C)))
for lim in (500, 300, 1000):
    o = np.mean([big(e, lim) for e in E]); P = [np.array([big(m, lim) for m in c]) for c in C]; H = np.mean([R.choice(p, 10000) for p in P], 0)
    out[f'over_{lim}'] = dict(before_lightning=int(round(o * len(E))), of=len(E), share=round(float(o), 3), ordinary_days=round(float(np.mean([p.mean() for p in P])), 3), chance=float((1 + (H >= o).sum()) / 10001))
lead = []
for e in E:
    w = np.nan_to_num(np.abs(v[max(0, e - 180):e])); i = np.flatnonzero(w > 500); lead.append(int(len(w) - i[0]) if len(i) and big(e) else None)
L = [x for x in lead if x]; out['first_swing_minutes_before'] = dict(each=sorted(L), middle=float(np.median(L)) if L else None)
# false alarms: swings in June to August that start after an hour without one
hot = np.nan_to_num(np.abs(v)) > 500; i = np.flatnonzero(hot); st = i[np.diff(np.r_[-1e9, i]) > 60]; st = [x for x in st if s.index[x].month in (6, 7, 8)]; f = lambda x, a: np.searchsorted(a, (x + t0 + 61) * 60) > np.searchsorted(a, (x + t0) * 60)
out['summer_swings'] = dict(all=len(st), lightning_10km_within_hour=int(sum(f(x, near) for x in st)), lightning_30km_within_hour=int(sum(f(x, far) for x in st)))
out['events_utc'] = [str(s.index[e]) for e in E]
json.dump(out, open(sys.argv[3], 'w'), indent=1); print(json.dumps({k: q for k, q in out.items() if k != 'events_utc'}, indent=1))
