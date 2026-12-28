"""Singapore: is the ground near tall structures struck more often than chance? Needs numpy.
usage: python3 test.py tall.json strokes.csv [more.csv ...]
The csv files are what fetch.py writes. tall.json is the answer from OpenStreetMap's Overpass API (overpass-api.de) to:
  area["ISO3166-1"="SG"][admin_level=2]->.a;
  (nwr["man_made"~"^(mast|tower|chimney|communications_tower)$"](area.a);
   nwr["building"]["height"](if: number(t["height"]) >= 150)(area.a);
   nwr["building"]["building:levels"](if: number(t["building:levels"]) >= 45)(area.a);); out center tags;
Method: count strokes to ground within a radius of each thing. Then move every stroke 3 to 8 km in a random direction and count
again, 200 times. The ratio of the two counts is "times chance". The range comes from resampling storm days 2,000 times.
Only strokes within 40 km of the middle of Singapore are used, so that a moved stroke comes from where the network sees."""
import csv, json, math, re, sys
import numpy as np
RNG = np.random.default_rng(1)
SHIFTS, BOOT = 200, 2000


def utm48(lat, lon):
    """Latitude and longitude to kilometres on a flat map (UTM zone 48). Distances are right to about 0.1 % across Singapore."""
    a, f, k0 = 6378.137, 1 / 298.257223563, 0.9996
    e2 = f * (2 - f); ep2 = e2 / (1 - e2)
    la, dl = np.radians(lat), np.radians(np.asarray(lon) - 105.0)
    N = a / np.sqrt(1 - e2 * np.sin(la) ** 2); T = np.tan(la) ** 2; C = ep2 * np.cos(la) ** 2; A = dl * np.cos(la)
    M = a * ((1 - e2 / 4 - 3 * e2 ** 2 / 64 - 5 * e2 ** 3 / 256) * la - (3 * e2 / 8 + 3 * e2 ** 2 / 32 + 45 * e2 ** 3 / 1024) * np.sin(2 * la)
             + (15 * e2 ** 2 / 256 + 45 * e2 ** 3 / 1024) * np.sin(4 * la) - 35 * e2 ** 3 / 3072 * np.sin(6 * la))
    x = k0 * N * (A + (1 - T + C) * A ** 3 / 6 + (5 - 18 * T + T ** 2 + 72 * C - 58 * ep2) * A ** 5 / 120)
    y = k0 * (M + N * np.tan(la) * (A ** 2 / 2 + (5 - T + 9 * C + 4 * C ** 2) * A ** 4 / 24 + (61 - 58 * T + T ** 2 + 600 * C - 330 * ep2) * A ** 6 / 720))
    return x, y


def metres(s):
    m = re.match(r'\s*([0-9]+(?:[.,][0-9]+)?)\s*m?\s*$', s or '')
    return float(m.group(1).replace(',', '.')) if m else None


def place(e):
    return (e.get('lat') or e['center']['lat']), (e.get('lon') or e['center']['lon'])


def sites(P, d=0.3):
    """Things closer than d km to each other count as one site, at the first one's place."""
    out = []
    for x, y in P:
        if all(math.hypot(x - a, y - b) > d for a, b in out):
            out.append((x, y))
    return np.array(out).reshape(-1, 2)


def near(fx, fy, order, S, r):
    """True for each stroke within r km of any site. order sorts the strokees by fy."""
    hit = np.zeros(len(fx), bool)
    ys = fy[order]
    for x, y in S:
        i = order[np.searchsorted(ys, y - r):np.searchsorted(ys, y + r)]
        hit[i[(fx[i] - x) ** 2 + (fy[i] - y) ** 2 < r * r]] = True
    return hit


def test(name, fx, fy, day, S, r):
    """Times chance, with a 95 % range."""
    days, di = np.unique(day, return_inverse=True)
    obs = np.bincount(di[near(fx, fy, np.argsort(fy), S, r)], minlength=len(days)).astype(float)
    exp = np.zeros(len(days))
    for _ in range(SHIFTS):
        d, th = RNG.uniform(3, 8, len(fx)), RNG.uniform(0, 2 * math.pi, len(fx))
        sx, sy = fx + d * np.cos(th), fy + d * np.sin(th)
        exp += np.bincount(di[near(sx, sy, np.argsort(sy), S, r)], minlength=len(days))
    exp /= SHIFTS
    w = RNG.multinomial(len(days), np.full(len(days), 1 / len(days)), BOOT)
    ratio = (w @ obs) / np.maximum(w @ exp, 1e-9)
    lo, hi = np.percentile(ratio, [2.5, 97.5])
    print(f'| {name} | {len(S)} | {int(obs.sum())} | {exp.sum():.1f} | {obs.sum() / exp.sum():.2f} | {lo:.2f}-{hi:.2f} |', flush=True)


if __name__ == '__main__':
    T, LA, LO = [], [], []
    for p in sys.argv[2:]:
        for r in csv.DictReader(open(p)):
            if r['kind'] == 'ground':
                T.append(r['time_utc']); LA.append(float(r['lat'])); LO.append(float(r['lon']))
    day = np.array([t[:10] for t in T])
    fx, fy = utm48(np.array(LA), np.array(LO))
    cx, cy = utm48(1.35, 103.82)
    m = np.hypot(fx - cx, fy - cy) <= 40
    fx, fy, day = fx[m], fy[m], day[m]
    G = {'buildings of 150 m or 45 floors and more': [], 'masts, towers and chimneys of 100 m or more': [],
         'masts, towers and chimneys of 50 to 99 m': [], 'masts and towers, height not given': [], 'chimneys, height not given': []}
    for e in json.load(open(sys.argv[1]))['elements']:
        t = e['tags']; h = metres(t.get('height')); p = utm48(*place(e))
        if 'building' in t and not t.get('man_made'):
            G['buildings of 150 m or 45 floors and more'].append(p)
        elif t.get('tower:type') in ('observation', 'bell_tower', 'minaret', 'watchtower', 'cooling', 'climbing', 'diving'):
            continue                                   # lookouts, bell towers and the like: mostly low
        elif h and h >= 100:
            G['masts, towers and chimneys of 100 m or more'].append(p)
        elif h and h >= 50:
            G['masts, towers and chimneys of 50 to 99 m'].append(p)
        elif not h:
            G['chimneys, height not given' if t.get('man_made') == 'chimney' else 'masts and towers, height not given'].append(p)
    G = {k: sites(v) for k, v in G.items()}
    print('ground strokes within 40 km', len(fx), '| storm days:', len(set(day)), '|', {k: len(v) for k, v in G.items()})
    print('| Near | Sites | Strokes | By chance | Times chance | Range |\n|---|---|---|---|---|---|')
    for k, S in G.items():
        for rr in (0.3, 0.5, 1.0):
            test(f'{k}, within {rr:g} km', fx, fy, day, S, rr)
    allm = sites(np.vstack([v for k, v in G.items() if 'height not given' not in k]))
    for rr in (0.3, 0.5, 1.0):
        test(f'all with a known height of 50 m or more, and the tall buildings, within {rr:g} km', fx, fy, day, allm, rr)
