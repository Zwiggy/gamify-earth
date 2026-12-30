"""United States, lower 48, state by state: does the highest quarter of a state's land get more lightning than its lowest quarter?
usage: python3 test_high.py      after fetch.py --all, reduce.py and heights.py. Needs numpy, matplotlib. About 10 seconds.
Chance: the state's outline takes its heights from up to 1,000 places 100 to 400 km away (where at least 80 % is land) and the sum is
done again with the state's own lightning. Range: years resampled 1,000 times."""
import json, glob, numpy as np
from matplotlib.path import Path
from fetch import DATA
S = DATA + '/'
Z = [np.load(f) for f in sorted(glob.glob(S + 'nldn-20*.npz'))]
A = Z[0]['area']; T = np.array([z['month'].sum(0) for z in Z], float); lat, lon = Z[0]['lat'], Z[0]['lon']; X, Y = np.meshgrid(lon, lat); P = np.c_[X.ravel(), Y.ravel()]
d = np.load(S + 'height.npz'); el, ls = d['mean'], d['land']
lake = np.zeros(len(P), bool)
for f in json.load(open(S + 'lakes.geojson'))['features']:
    for p in (f['geometry']['coordinates'] if f['geometry']['type'] == 'MultiPolygon' else [f['geometry']['coordinates']]):
        p = np.array(p[0])[:, :2]
        if p[:, 0].max() > -126 and p[:, 0].min() < -66 and p[:, 1].max() > 23 and p[:, 1].min() < 52:
            lake |= Path(p).contains_points(P)
land = ~lake.reshape(X.shape) & (A > 0) & (ls > .5)
rng = np.random.default_rng(1); SH = [(int(a), int(b)) for a, b in rng.integers(-40, 41, (9000, 2)) if 10 <= np.hypot(a, b * .78) <= 40][:1000]
pick = rng.integers(0, 23, (1000, 23)); out = []
for f in json.load(open(S + 'states.geojson'))['features']:
    p = f['properties']; g = f['geometry']
    if p['iso_a2'] != 'US' or p['postal'] in ('AK', 'HI', 'DC'):
        continue
    m = np.zeros(len(P), bool)
    for q in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
        m |= Path(np.array(q[0])).contains_points(P)
    m = m.reshape(X.shape) & land; ix = np.argwhere(m); h = el[m]; t = T[:, m]; a = A[m]

    def r(h, t):
        lo, hi = np.percentile(h, [25, 75]); H, L = h >= hi, h <= lo
        return (t[..., H].sum(-1) / a[H].sum()) / (t[..., L].sum(-1) / a[L].sum()), hi, lo
    R, hi, lo = r(h, t.sum(0)); yr = r(h, t)[0]; bt = r(h, t[pick].sum(1))[0]; s = []
    for i, j in SH:
        u, v = ix[:, 0] + i, ix[:, 1] + j
        if u.min() < 0 or v.min() < 0 or u.max() >= 290 or v.max() >= 600:
            continue
        k = el[u, v]
        if (ls[u, v] > .5).mean() > .8:
            s.append(np.log(r(k + rng.random(len(k)) * .01, t.sum(0))[0]))
    s = np.array(s); w = np.log(R)
    out.append((R, p['name'], m.sum(), lo, hi, np.percentile(bt, 2.5), np.percentile(bt, 97.5), int((yr > 1).sum()), len(s), np.mean(abs(s) >= abs(w)) if len(s) >= 50 else np.nan))
for o in sorted(out, reverse=True):
    print('| %s | %.2f | %.0f m | %.0f m | %.2f-%.2f | %d of 23 | %d | %.3f |' % (o[1], o[0], o[3], o[4], o[5], o[6], o[7], o[8], o[9]))
print('states with at least 50 places', sum(o[8] >= 50 for o in out), 'under 0.05:', sum(o[9] < .05 for o in out), 'under 0.01', sum(o[9] < .01 for o in out))
