"""Singapore: the figures in quality.md. Needs numpy and matplotlib.
usage: python3 check.py DAYS_FOLDER 2026-01-01 2026-12-27      (the folder sg-days that fetch.py keeps; first and last Singapore day)"""
import collections, datetime as D, json, os, sys
import numpy as np
from matplotlib.path import Path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
from common import BORDERS

a, b = D.date.fromisoformat(sys.argv[2]), D.date.fromisoformat(sys.argv[3])
slots, T, LA, LO, G, missing = {}, [], [], [], [], []
d = a
while d <= b:
    p = f'{sys.argv[1]}/{d}.json'
    if not os.path.exists(p):
        missing.append(str(d))
    else:
        r = json.load(open(p))
        slots[str(d)] = r['slots']
        for t, la, lo, ty in r['events']:
            T.append(t); LA.append(la); LO.append(lo); G.append(ty)
    d += D.timedelta(days=1)
la, lo, g = np.array(LA, float), np.array(LO, float), np.array(G) == 'G'
print('days asked for:', (b - a).days + 1, '| day files missing:', missing)
v = np.array(list(slots.values()))
print('two-minute slots per day: 720 on', int((v == 720).sum()), 'days | fewer on', int((v < 720).sum()), '| fewest:', sorted((x, k) for k, x in slots.items())[:5], '| share of all slots present:', round(v.sum() / 720 / len(v), 4))
print('events:', len(T), '| types:', dict(collections.Counter(G)), '| ground share:', round(g.mean(), 4))
print('box of all events: lat', la.min(), la.max(), 'lon', lo.min(), lo.max())
print('same time to the millisecond, same place, same type, listed twice:', len(T) - len(set(zip(T, LA, LO, G))))
print('decimals in latitude:', dict(collections.Counter(len(x.split('.')[-1]) if '.' in x else 0 for x in LA)))
sg = np.zeros(len(la), bool)
for r in BORDERS['SG']['rings']:
    sg |= Path(r).contains_points(np.c_[lo, la])
ring = np.array(BORDERS['SG']['rings'][0])
x, y = ring[:, 0] * 111.19 * np.cos(np.radians(1.35)), ring[:, 1] * 111.19
km2 = abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1))) / 2
yrs = ((b - a).days + 1) / 365.25
print(f"inside the project's border for Singapore ({km2:.0f} km2): ground {int((sg & g).sum())}, cloud {int((sg & ~g).sum())} | ground per km2 a year: {(sg & g).sum() / km2 / yrs:.1f}")
box = (la > 1.15) & (la < 1.5) & (lo > 103.55) & (lo < 104.1)
print('ground per km2 a year, by 0.1 degree cell, rows north to south 1.6..1.0, columns 103.3..104.4:')
for iy in range(16, 9, -1):
    print('  ', ' '.join(f'{((np.floor(la * 10 + 1e-9) == iy) & (np.floor(lo * 10 + 1e-9) == ix) & g).sum() / 123.6 / yrs:5.1f}' for ix in range(1032, 1045)))
mon = [t[:7] for t in T]
print('by month: ground, cloud, ground share')
for m in sorted(set(mon)):
    k = np.array(mon) == m
    print('  ', m, int((k & g).sum()), int((k & ~g).sum()), round((k & g).sum() / k.sum(), 4))
hr = collections.Counter(int(t[11:13]) for t, q in zip(T, g) if q)
print('ground strokes by hour, Singapore time:', [hr[h] for h in range(24)])
dg = collections.Counter(t[:10] for t, q in zip(T, g) if q)
top = sorted(dg.items(), key=lambda z: -z[1])
print('days with a ground stroke:', len(dg), '| busiest:', top[:3], '| share of the ground strokes on the ten busiest days:', round(sum(z[1] for z in top[:10]) / g.sum(), 3))
ms = np.array([D.datetime.fromisoformat(t).timestamp() for t in np.array(T)[g][:200000]])
gap = np.diff(np.sort(ms))
print('ground strokes less than half a second after the one before (first 200,000):', round(float((gap < .5).mean()), 3))
