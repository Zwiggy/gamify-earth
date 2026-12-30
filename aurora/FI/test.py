"""Finland: do people see aurora when the stations are active, and does a great storm move the action south?

usage: python3 test.py WEB_OBSERVATIONS.csv KP.txt field.csv [more.csv ...]
  sightings  https://zenodo.org/records/16783265 (cleaned file, CC0)
  Kp         https://kp.gfz.de/app/files/Kp_ap_since_1932.txt (CC BY 4.0)
Chance: each sighting's own hour is compared with the same hour of the day on the 15 days before and after, so season,
darkness and bedtime are the same. Reports made with the sun up are left out. Ranges: nights drawn again at random 2,000 times, because one storm brings many reports."""
import csv, datetime as D, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..')
from make_hours import swings
from make_sightings import sun
if len(sys.argv) < 4:
    sys.exit(__doc__)
W = swings('FI', sys.argv[3:]); S = [r for r in csv.DictReader(open(H + '/stations.csv', encoding='utf-8'))]; I = {r['id']: i for i, r in enumerate(S)}
h0 = D.datetime(2020, 1, 1); hr = lambda t: int((t - h0).total_seconds() // 3600); N = max(hr(D.datetime.fromisoformat(h + ':00')) for _, h in W) + 1
A = np.full((len(S), N), np.nan)
for (s, h), v in W.items(): A[I[s], hr(D.datetime.fromisoformat(h + ':00'))] = v
LA = np.array([float(r['lat']) for r in S]); LO = np.array([float(r['lon']) for r in S]); rng = np.random.default_rng(1)
print('station hours', int(np.isfinite(A).sum()), '| first', h0 + D.timedelta(hours=int(np.where(np.isfinite(A).any(0))[0][0])), '| last', h0 + D.timedelta(hours=N - 1))
print('\n| Station | Latitude | Hours | Active, 100 nT | Strong, 300 nT | Biggest swing in an hour |\n|---|---|---|---|---|---|')
for i, r in enumerate(S):
    v = A[i][np.isfinite(A[i])]; print(f"| {r['name']} | {LA[i]:.1f} | {len(v)} | {100 * (v >= 100).mean():.1f} % | {100 * (v >= 300).mean():.2f} % | {v.max():.0f} nT, {h0 + D.timedelta(hours=int(np.nanargmax(A[i]))):%Y-%m-%d %H} UTC |")
print('\nper year, active hours %, all stations:', {y: round(100 * float(np.nanmean((lambda q: np.where(np.isfinite(q), q >= 100, np.nan))(A[:, max(0, hr(D.datetime(y, 1, 1))):hr(D.datetime(y + 1, 1, 1))]))), 1) for y in range(2020, 2027)})
# 1. Kp, made by observatories elsewhere: does the storm move south?
K = np.full(N, np.nan)
for l in open(sys.argv[2]):
    if l[0] != '#' and l[:4] >= '2020':
        p = l.split(); k = hr(D.datetime(int(p[0]), int(p[1]), int(p[2]), int(float(p[3])))); K[k:k + 3] = float(p[7]) if float(p[7]) >= 0 else np.nan
D0 = hr(D.datetime(2024, 5, 10)); print('\n10 and 11 May 2024, biggest swing in an hour, north to south:', {r['name']: int(np.nanmax(A[i, D0:D0 + 48])) for i, r in enumerate(S)})
print('\n| Kp | Hours | Middle swing, north (Kevo) | middle (Oulujärvi) | south (Nurmijärvi) | Hours when the south swung more than the north |\n|---|---|---|---|---|---|')
n, o, s = I['KEV'], I['OUJ'], I['NUR']
for a, b in ((0, 2), (2, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9.1)):
    q = (K >= a) & (K < b) & np.isfinite(A[[n, o, s]]).all(0)
    if q.any(): print(f'| {a} to {min(b, 9)} | {q.sum()} | {np.median(A[n, q]):.0f} nT | {np.median(A[o, q]):.0f} nT | {np.median(A[s, q]):.0f} nT | {100 * (A[s, q] > A[n, q]).mean():.0f} % |')
# 2. Sightings
R = []
for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')):
    la, lo = float(r['st_y']), float(r['st_x'])
    if 59 <= la <= 70.5 and 19 <= lo <= 32 and sun(la, lo, D.datetime.fromisoformat(r['time_start'][:19])) <= 0:
        t = D.datetime.fromisoformat(r['time_start'][:19]) + D.timedelta(hours=float(r['duration'] or 0) / 2); k = hr(t); d = np.hypot((LA - la) * 111, (LO - lo) * 111 * np.cos(np.radians(la)))
        i = int(d.argmin()); days = [k + 24 * j for j in range(-15, 16) if j and 0 <= k + 24 * j < N]
        if d[i] < 250 and 0 <= k < N and np.isfinite(A[i, k]): R.append((r['see_aurora'] == 'True', (t - D.timedelta(hours=10)).date(), A[i, k], np.array([A[i, j] for j in days])))


def ratio(Q, lim):
    nights = sorted({q[1] for q in Q}); G = {x: [q for q in Q if q[1] == x] for x in nights}
    # one night counts once: the mean over its reports
    hit = np.array([np.mean([q[2] >= lim for q in G[x]]) for x in nights]); ch = np.array([np.mean([np.nanmean(np.where(np.isfinite(q[3]), q[3] >= lim, np.nan)) for q in G[x]]) for x in nights])
    b = rng.integers(0, len(nights), (2000, len(nights))); f = hit[b].mean(1) / np.maximum(ch[b].mean(1), 1e-9)
    return len(Q), len(nights), 100 * hit.mean(), 100 * ch.mean(), hit.mean() / ch.mean(), *np.percentile(f, [2.5, 97.5])


print('\n| Reports within 250 km of a station | Limit | Reports | Nights | Station active then | Same hour on nearby days | Ratio | Range |\n|---|---|---|---|---|---|---|---|')
for name, w in (('Saw aurora', True), ('Looked, saw none', False)):
    Q = [q for q in R if q[0] == w]
    for lim in (50, 100, 300):
        if len(Q) > 5: a = ratio(Q, lim); print(f'| {name} | {lim} nT | {a[0]} | {a[1]} | {a[2]:.0f} % | {a[3]:.0f} % | {a[4]:.1f} | {a[5]:.1f}-{a[6]:.1f} |')
Q = [q for q in R if q[0] and str(q[1])[:7] not in ('2024-05', '2024-10')]
a = ratio(Q, 100); print(f'| Saw aurora, without the storms of May and October 2024 | 100 nT | {a[0]} | {a[1]} | {a[2]:.0f} % | {a[3]:.0f} % | {a[4]:.1f} | {a[5]:.1f}-{a[6]:.1f} |')
# 3. Hours and seasons
B = np.where(np.isfinite(A), A >= 100, np.nan); hh = np.arange(N) % 24; mo = np.array([(h0 + D.timedelta(hours=k)).month for k in range(N)]); g = lambda q: 100 * np.nanmean(B[:, q])
print('\nactive hours % by hour UTC:', [round(float(g(hh == k)), 1) for k in range(24)]); print('active hours % by month:', [round(float(g(mo == k)), 1) for k in range(1, 13)])
print(f'equinox months (Mar, Apr, Sep, Oct) {g(np.isin(mo, (3, 4, 9, 10))):.1f} % | solstice months (Jun, Jul, Dec, Jan) {g(np.isin(mo, (6, 7, 12, 1))):.1f} %')
for y in range(2020, 2027): q = np.array([(h0 + D.timedelta(hours=k)).year == y for k in range(0, N)]); print(y, 'equinox', round(g(q & np.isin(mo, (3, 4, 9, 10))), 1), 'solstice', round(g(q & np.isin(mo, (6, 7, 12, 1))), 1))
