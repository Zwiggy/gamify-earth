"""Does lightning in Finland strike more often near springs? Follows plan.md. usage: python3 test.py FOLDER     needs numpy, matplotlib, pillow
FOLDER holds: strokes.npy (lat, lon, unix time, multiplicity, peak current, cloud, error km), springs.npy (east, north, ...), areas.json, lineaments.json (lines), soil-1m.json (GTK 1:1,000,000, for land and lakes), towers.json (OpenStreetMap), finland.json (outline, lon lat). Metres in ETRS-TM35FIN.
Writes result.json beside this file. Memory about 3 GB."""
import json, os, re, sys, time
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1] + '/'; C, X0, Y0, NX, NY = 100, 40000, 6590000, 7100, 12100; t0 = time.time(); J = lambda f: json.load(open(D + f))


def tm35(lat, lon):
    a, f = 6378137.0, 1 / 298.257222101; n = f / (2 - f); A = a / (1 + n) * (1 + n * n / 4 + n ** 4 / 64); al = [n / 2 - 2 * n * n / 3 + 5 * n ** 3 / 16, 13 * n * n / 48 - 3 * n ** 3 / 5, 61 * n ** 3 / 240]
    ph, la = np.radians(lat), np.radians(lon - 27); k = 2 * np.sqrt(n) / (1 + n); t = np.sinh(np.arctanh(np.sin(ph)) - k * np.arctanh(k * np.sin(ph))); xi, et = np.arctan2(t, np.cos(la)), np.arctanh(np.sin(la) / np.sqrt(1 + t * t)); X, E = xi.copy(), et.copy()
    for j, v in enumerate(al, 1): X += v * np.sin(2 * j * xi) * np.cosh(2 * j * et); E += v * np.cos(2 * j * xi) * np.sinh(2 * j * et)
    return 500000 + .9996 * A * E, .9996 * A * X


def cell(x, y): return np.clip(((y - Y0) / C).astype(int), 0, NY - 1), np.clip(((x - X0) / C).astype(int), 0, NX - 1)
def points(x, y): M = np.zeros((NY, NX), bool); M[cell(x, y)] = True; return M
def px(q): return [((p[0] - X0) / C, (p[1] - Y0) / C) for p in q]
def area(q): q = np.array(q, float); return .5 * np.sum(q[:-1, 0] * q[1:, 1] - q[1:, 0] * q[:-1, 1])


def near(x, y, r):
    """The 100 m squares whose middle is within r metres of a point (exact distances, not squares)"""
    M = np.zeros((NY, NX), bool); m = int(r / C) + 1; i, j = ((y - Y0) / C).astype(int), ((x - X0) / C).astype(int)
    for a in range(-m, m + 1):
        for b in range(-m, m + 1): p, q = i + a, j + b; ok = (np.hypot((q + .5) * C + X0 - x, (p + .5) * C + Y0 - y) <= r) & (p >= 0) & (p < NY) & (q >= 0) & (q < NX); M[p[ok], q[ok]] = True
    return M


def along(L):
    P = [];
    for l in L:
        l = np.array(l, float)[:, :2]
        for p, q in zip(l[:-1], l[1:]): P.append(p + (q - p) * np.linspace(0, 1, int(np.hypot(*(q - p)) / 50) + 2)[:, None])
    return np.vstack(P)


def crossings(L):
    seg = np.array([(*p[:2], *q[:2], k) for k, l in enumerate(L) for p, q in zip(l[:-1], l[1:])], float); B = {}; G = 10000
    for s, (a, b, c, d, _) in enumerate(seg):
        for u in range(int(min(a, c) // G), int(max(a, c) // G) + 1):
            for v in range(int(min(b, d) // G), int(max(b, d) // G) + 1): B.setdefault((u, v), []).append(s)
    O = set()
    for ids in B.values():
        a, b = np.triu_indices(len(ids), 1); ids = np.array(ids); P, Q = seg[ids[a]], seg[ids[b]]; m = P[:, 4] != Q[:, 4]; P, Q = P[m], Q[m]; r, s, w = P[:, 2:4] - P[:, :2], Q[:, 2:4] - Q[:, :2], Q[:, :2] - P[:, :2]; d = r[:, 0] * s[:, 1] - r[:, 1] * s[:, 0]; d[d == 0] = np.nan
        t, u = (w[:, 0] * s[:, 1] - w[:, 1] * s[:, 0]) / d, (w[:, 0] * r[:, 1] - w[:, 1] * r[:, 0]) / d; h = (t >= 0) & (t <= 1) & (u >= 0) & (u <= 1); O.update(map(tuple, np.round(P[h, :2] + t[h, None] * r[h], -1)))
    return np.array(sorted(O))


g = np.load(D + 'strokes.npy', mmap_mode='r'); g = np.array(g[g[:, 6] <= .2]); x, y = tm35(g[:, 0], g[:, 1]); I = cell(x, y); pos = g[:, 4] > 0; days, ix = np.unique((g[:, 2] // 86400).astype(int), return_inverse=True)
f = np.array(J('finland.json')); im = Image.new('L', (NX, NY), 0); ImageDraw.Draw(im).polygon(px(np.c_[tm35(f[:, 1], f[:, 0])]), fill=1); FIN = np.array(im) > 0
im = Image.new('L', (NX, NY), 0); d = ImageDraw.Draw(im)
for _, w, q in sorted(((abs(area(q)), s['attributes']['TUNNUS'] == 'Ve', q) for s in J('soil-1m.json') for q in s['geometry']['rings'] if len(q) > 3 and area(q) < 0), key=lambda s: -s[0]): d.polygon(px(q), fill=2 if w else 1)
LAND = (np.array(im) == 1) & FIN; T, HI = [], []
for e in J('towers.json')['elements']:
    c = e.get('center') or e; m = re.match(r'[\d.]+', str(e.get('tags', {}).get('height', '')).replace(',', '.'))
    if 'lat' in c: T.append((c['lat'], c['lon'])); HI.append(bool(m and float(m.group()) >= 150 and e['tags'].get('generator:source') != 'wind'))
T, HI = np.array(T), np.array(HI); tx, ty = tm35(T[:, 0], T[:, 1]); DOM = LAND & ~near(tx[HI], ty[HI], 1000); DOM2 = DOM & ~near(tx, ty, 500)
R = np.random.default_rng(5); K = []
for _ in range(6): r, th = R.uniform(3000, 8000, len(x)), R.uniform(0, 2 * np.pi, len(x)); K.append(cell(x + r * np.cos(th), y + r * np.sin(th)))
DRAW = R.multinomial(len(days), [1 / len(days)] * len(days), 1000).astype(np.float32); OUT = {'strokes_on_land': int(LAND[I].sum()), 'storm_days': len(days), 'towers': len(T), 'masts_150_m': int(HI.sum()), 'tests': {}}
def ready(dom): return dom[I], [dom[k] for k in K]


def rep(name, M, dom, q, say=True):
    inn, ck = q; v = M[I] & inn; c = np.mean([(M[k] & o).sum() / o.sum() for k, o in zip(K, ck)]); r = v.sum() / inn.sum() / c
    if not say: return float(r)
    N, V = np.bincount(ix, inn, len(days)), np.bincount(ix, v, len(days)); b = (DRAW @ V) / (DRAW @ N) / c; o = dict(strokes=int(v.sum()), land_share_percent=round(100 * float((M & dom).sum() / dom.sum()), 2), times_chance=round(float(r), 3), range95=[round(float(p), 3) for p in np.percentile(b, [2.5, 97.5])], range99=[round(float(p), 3) for p in np.percentile(b, [.5, 99.5])])
    for s, w in ((pos, 'positive'), (~pos, 'negative')): o[w] = round(float((v & s).sum() / (inn & s).sum() / c), 3)
    OUT['tests'][name] = o; print(name, o, round(time.time() - t0), 's', flush=True)


qL, q1, q2 = ready(LAND), ready(DOM), ready(DOM2); s = np.load(D + 'springs.npy'); sx, sy = s[:, 0], s[:, 1]
rep('check: within 300 m of a mast of 150 m or more', near(tx[HI], ty[HI], 300), LAND, qL); M = near(sx, sy, 200); rep('MAIN: within 200 m of a spring', M, DOM, q1); rep('within 200 m of a spring, away from all towers', M, DOM2, q2)
F = [rep('', near(sx + r * np.cos(a), sy + r * np.sin(a), 200), DOM, q1, False) for r, a in zip(R.uniform(2000, 4000, 20), R.uniform(0, 2 * np.pi, 20))]; OUT['made_up_springs'] = sorted(round(f, 3) for f in F); print('made-up springs', OUT['made_up_springs'], flush=True)
M = near(sx, sy, 500); rep('within 500 m of a spring', M, DOM, q1); b = {}
for i, k in enumerate(zip((sx // 300).astype(int), (sy // 300).astype(int))): b.setdefault(k, []).append(i)
n = np.array([sum(np.hypot(sx[j] - sx[i], sy[j] - sy[i]) <= 300 for u in (-1, 0, 1) for v in (-1, 0, 1) for j in b.get((int(sx[i] // 300) + u, int(sy[i] // 300) + v), [])) - 1 for i in range(len(sx))]); k = n >= 2; OUT['springs_with_two_more_within_300_m'] = int(k.sum()); rep('within 200 m of a group of springs', near(sx[k], sy[k], 200), DOM, q1)
im = Image.new('L', (NX, NY), 0); d = ImageDraw.Draw(im)
for a in J('areas.json'):
    for r in a['r']: d.polygon(px(r), fill=1)
A = np.array(im) > 0; rep('inside a groundwater area', A, DOM, q1); rep('inside a groundwater area, away from all towers', A, DOM2, q2)
L = J('lineaments.json'); p = along(L); rep('within 500 m of a long line in the bedrock', near(p[:, 0], p[:, 1], 500), DOM, q1); c = crossings(L); OUT['line_crossings'] = len(c); rep('within 500 m of a crossing of two', near(c[:, 0], c[:, 1], 500), DOM, q1)
json.dump(OUT, open(HERE + '/result.json', 'w'), indent=1); print(round(time.time() - t0), 's')
