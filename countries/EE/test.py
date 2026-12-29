"""Estonia: is the ground near tall things struck more often than chance? Needs numpy.
usage: python3 test.py tall.json turbines.json strokes.csv [more.csv ...]
The csv files are what fetch.py writes. The two json files are answers from OpenStreetMap's Overpass API (overpass-api.de) to:
  tall.json      area["ISO3166-1"="EE"][admin_level=2]->.a; (nwr["man_made"~"^(mast|tower|chimney)$"]["height"](area.a);
                 nwr["man_made"="communications_tower"]["height"](area.a); nwr["bridge:support"="pylon"](area.a);); out center tags;
  turbines.json  area["ISO3166-1"="EE"][admin_level=2]->.a; nwr["power"="generator"]["generator:source"="wind"](area.a); out center tags;
Method: count strokes to ground within a radius of each thing. Then move every stroke 3 to 8 km in a random direction and count
again, 200 times. The ratio of the two counts is "times chance". The range comes from resampling storm days 2,000 times."""
import csv, json, math, re, sys
import numpy as np
RNG = np.random.default_rng(1)
SHIFTS, BOOT = 200, 2000


def utm35(lat, lon):
    """Latitude and longitude to kilometres on a flat map (UTM zone 35). Distances are right to about 0.3 % across Estonia."""
    a, f, k0 = 6378.137, 1 / 298.257223563, 0.9996
    e2 = f * (2 - f); ep2 = e2 / (1 - e2)
    la, dl = np.radians(lat), np.radians(np.asarray(lon) - 27.0)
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



# Tallinn TV tower, 314 m. OpenStreetMap has it (way 26918147) but its height tag, 11 m, describes the base building.
EXTRA_150 = [(59.4712122, 24.8874391)]

if __name__ == '__main__':
    T, LA, LO, ER = [], [], [], []
    for p in sys.argv[3:]:
        for r in csv.DictReader(open(p)):
            if r['kind'] != 'cloud':
                T.append(r['time_utc']); LA.append(float(r['lat'])); LO.append(float(r['lon'])); ER.append(float(r['error_km']))
    year = np.array([int(t[:4]) for t in T]); day = np.array([t[:10] for t in T]); err = np.array(ER)
    fx, fy = utm35(np.array(LA), np.array(LO))
    tall = {'150+': [utm35(*p) for p in EXTRA_150], '100-150': [], '50-100': []}
    for e in json.load(open(sys.argv[1]))['elements']:
        h = metres(e['tags'].get('height'))
        if h and h >= 50 and e['id'] != 26918147:
            tall['150+' if h >= 150 else '100-150' if h >= 100 else '50-100'].append(utm35(*place(e)))
    big = sites(tall['150+'])
    mid = np.array([p for p in sites(tall['100-150']) if np.hypot(*(big - p).T).min() > 2])
    low = np.array([p for p in sites(tall['50-100']) if np.hypot(*(np.vstack([big, mid]) - p).T).min() > 2])
    wind = np.array([utm35(*place(e)) for e in json.load(open(sys.argv[2]))['elements']])
    wind = wind[[np.hypot(*(np.vstack([big, mid]) - p).T).min() > 2 for p in wind]]
    good = (year >= 2014) & (err <= 0.5)
    print('ground strokes', len(fx), '| 2014 on, stated error 0.5 km or less:', int(good.sum()), '| storm days:', len(set(day[good])))
    print('| Near | Sites | Strokes | By chance | Times chance | Range |\n|---|---|---|---|---|---|')
    sets = (('2014-2026, error 0.5 km or less', good), ('2014-2026, error 0.2 km or less', (year >= 2014) & (err <= 0.2)),
            ('2014-2026, all', year >= 2014), ('2005-2013, all', (year >= 2005) & (year < 2014)))
    for label, m in sets:
        for rr in (0.3, 0.5, 1.0, 2.0):
            test(f'{label}: masts, towers, chimneys of 150 m or more, within {rr:g} km', fx[m], fy[m], day[m], big, rr)
    for rr in (0.3, 1.0):
        for name, S in (('structures of 100 to 150 m', mid), ('structures of 50 to 100 m', low), ('wind turbines', wind)):
            test(f'2014-2026, error 0.5 km or less: {name}, within {rr:g} km', fx[good], fy[good], day[good], S, rr)
