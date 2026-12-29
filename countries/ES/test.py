"""Spain, Andalusia: is the ground near wind turbines and masts struck more often than chance? Needs numpy.
usage: python3 test.py tall.json turbines.json strokes.csv [more.csv ...]
The csv files are what fetch.py writes. The two json files are answers from OpenStreetMap's Overpass API (overpass-api.de) to:
  tall.json      area["ISO3166-2"="ES-AN"][admin_level=4]->.a;
                 (nwr["man_made"~"^(mast|tower|chimney|communications_tower)$"]["height"](if: number(t["height"]) >= 50)(area.a);
                  nwr["man_made"~"^(mast|tower|communications_tower)$"]["tower:type"="communication"][!"height"](area.a);); out center tags;
  turbines.json  area["ISO3166-2"="ES-AN"][admin_level=4]->.a; nwr["power"="generator"]["generator:source"="wind"](area.a); out center tags;
Method: count flashes to ground within a radius of each thing. Then move every flash 3 to 8 km in a random direction and count
again, 200 times. The ratio of the two counts is "times chance". The range comes from resampling storm days 2,000 times."""
import csv, json, math, re, sys
import numpy as np
RNG = np.random.default_rng(1)
SHIFTS, BOOT = 200, 2000


def utm30(lat, lon):
    """Latitude and longitude to kilometres on a flat map (UTM zone 30). Distances are right to about 0.1 % across Andalusia."""
    a, f, k0 = 6378.137, 1 / 298.257223563, 0.9996
    e2 = f * (2 - f); ep2 = e2 / (1 - e2)
    la, dl = np.radians(lat), np.radians(np.asarray(lon) + 3.0)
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
    T, LA, LO, ERR = [], [], [], []
    for p in sys.argv[3:]:
        for r in csv.DictReader(open(p)):
            if r['kind'] == 'ground':
                T.append(r['time_utc']); LA.append(float(r['lat'])); LO.append(float(r['lon'])); ERR.append(float(r['error_km'] or 'nan'))
    year = np.array([int(t[:4]) for t in T]); day = np.array([t[:10] for t in T]); err = np.array(ERR)
    fx, fy = utm30(np.array(LA), np.array(LO))
    tall, comm = [], []
    for e in json.load(open(sys.argv[1]))['elements']:
        h = metres(e['tags'].get('height'))
        if h and 100 <= h <= 400:                  # one tower is tagged 679 m; nothing in Spain is that tall
            tall.append(utm30(*place(e)))
        elif not h and e['tags'].get('tower:type') == 'communication':
            comm.append(utm30(*place(e)))
    tall, comm = sites(tall), sites(comm)
    wind = sites([utm30(*place(e)) for e in json.load(open(sys.argv[2]))['elements']])
    farm = sites(wind, 2.0)                        # turbines within 2 km of each other count as one wind farm
    comm = np.array([p for p in comm if np.hypot(*(wind - p).T).min() > 2])
    print('ground flashes', len(fx), '| storm days:', len(set(day)), '| turbines', len(wind), 'in', len(farm), 'farms | towers', len(comm), '| tall', len(tall))
    print('| Near | Sites | Flashes | By chance | Times chance | Range |\n|---|---|---|---|---|---|')
    good = (year >= 2018) & (err <= 1.0)
    for label, m in (('2018-2026', year >= 2018), ('2018-2026, error axis 1 km or less', good), ('2000-2017', year < 2018)):
        for rr in (0.3, 0.5, 1.0):
            test(f'{label}: wind turbines, within {rr:g} km', fx[m], fy[m], day[m], wind, rr)
    for label, m in (('2018-2026', year >= 2018), ('2000-2017', year < 2018)):
        test(f'{label}: wind farms, within 3 km of the centre', fx[m], fy[m], day[m], farm, 3.0)
        for rr in (0.3, 1.0):
            test(f'{label}: communication towers, height not given, within {rr:g} km', fx[m], fy[m], day[m], comm, rr)
            test(f'{label}: structures of 100 m or more, within {rr:g} km', fx[m], fy[m], day[m], tall, rr)
    winter = np.array([t[5:7] in ('11', '12', '01', '02', '03') for t in T])
    m = year >= 2018
    test('2018-2026, November to March: wind turbines, within 0.3 km', fx[m & winter], fy[m & winter], day[m & winter], wind, 0.3)
    test('2018-2026, April to October: wind turbines, within 0.3 km', fx[m & ~winter], fy[m & ~winter], day[m & ~winter], wind, 0.3)
