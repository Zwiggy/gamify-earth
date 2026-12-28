"""Denmark: is the ground near tall things struck more often than chance? Needs numpy.
usage: python3 test.py strokes.csv tall.json turbines.json
strokes.csv is what fetch.py writes. The two json files are answers from OpenStreetMap's Overpass API (overpass-api.de) to:
  tall.json      area["ISO3166-1"="DK"][admin_level=2]->.a; (nwr["man_made"~"^(mast|tower|chimney)$"]["height"](area.a);
                 nwr["man_made"="communications_tower"]["height"](area.a); nwr["bridge:support"="pylon"](area.a);); out center tags;
  turbines.json  nwr["power"="generator"]["generator:source"="wind"](54.4,7.3,58.0,15.4); out center tags;
Method: count flashes to ground within a radius of each thing. Then move every flash 3 to 8 km in a random direction and count
again, 200 times. The ratio of the two counts is "times chance". The range comes from resampling storm days 2,000 times."""
import csv, json, math, re, sys
import numpy as np
RNG = np.random.default_rng(1)
SHIFTS, BOOT = 200, 2000


def utm32(lat, lon):
    """Latitude and longitude to kilometres on a flat map (UTM zone 32). Distances are right to about 0.4 % across Denmark."""
    a, f, k0 = 6378.137, 1 / 298.257223563, 0.9996
    e2 = f * (2 - f); ep2 = e2 / (1 - e2)
    la, dl = np.radians(lat), np.radians(np.asarray(lon) - 9.0)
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
    """True for each flash within r km of any site. order sorts the flashes by fy."""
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
    for r in csv.DictReader(open(sys.argv[1])):
        if r['kind'] != 'cloud':
            T.append(r['time_utc']); LA.append(float(r['lat'])); LO.append(float(r['lon']))
    year = np.array([int(t[:4]) for t in T]); day = np.array([t[:10] for t in T])
    fx, fy = utm32(np.array(LA), np.array(LO))
    tall = {'150+': [], '100-150': [], '50-100': []}
    for e in json.load(open(sys.argv[2]))['elements']:
        h = metres(e['tags'].get('height'))
        if h and h >= 50:
            tall['150+' if h >= 150 else '100-150' if h >= 100 else '50-100'].append(utm32(*place(e)))
    big = sites(tall['150+'])
    mid = np.array([p for p in sites(tall['100-150']) if np.hypot(*(big - p).T).min() > 2])
    low = np.array([p for p in sites(tall['50-100']) if np.hypot(*(np.vstack([big, mid]) - p).T).min() > 2])
    land, sea = [], []
    for e in json.load(open(sys.argv[3]))['elements']:
        t = e['tags']
        la, lo = place(e)
        if t.get('offshore') == 'yes':
            if 'ref:DK:gsrn' in t or (la > 55.1 and lo < 12.6):   # Danish register number, or clear of the German and Swedish farms
                sea.append(utm32(la, lo))
        elif 'ref:DK:gsrn' in t:
            land.append(utm32(la, lo))
    land, sea = np.array(land), np.array(sea)
    far = lambda P: P[[np.hypot(*(np.vstack([big, mid]) - p).T).min() > 2 for p in P]]
    land, sea = far(land), far(sea)
    new, old = year >= 2022, year < 2022
    print('ground flashes', len(fx), '| 2022-2026:', int(new.sum()), '| storm days:', len(set(day)))
    print('| Near | Sites | Flashes | By chance | Times chance | Range |\n|---|---|---|---|---|---|')
    for label, m in (('2022-2026', new), ('2007-2021', old)):
        for rr in (0.3, 0.5, 1.0, 2.0):
            test(f'{label}: masts, chimneys, pylons of 150 m or more, within {rr:g} km', fx[m], fy[m], day[m], big, rr)
    for rr in (0.3, 1.0):
        test(f'2022-2026: structures of 100 to 150 m, within {rr:g} km', fx[new], fy[new], day[new], mid, rr)
        test(f'2022-2026: structures of 50 to 100 m, within {rr:g} km', fx[new], fy[new], day[new], low, rr)
        test(f'2022-2026: wind turbines on land, within {rr:g} km', fx[new], fy[new], day[new], land, rr)
        test(f'2022-2026: wind turbines at sea, within {rr:g} km', fx[new], fy[new], day[new], sea, rr)
