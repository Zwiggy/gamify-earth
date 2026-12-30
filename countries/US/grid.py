"""United States: grid.csv for the map and states.json, the figures and outlines of the states. Needs numpy, matplotlib (and netCDF4 for Hawaii).
usage: python3 grid.py alaska-strokes.csv FLASHMAP_FILE      after fetch.py --all, reduce.py, and fetch.py 2013-01-01 2027-01-01 alaska-strokes.csv
Three sources, one unit: flashes to the ground over 23 years.
 - Lower 48: NLDN flashes 2003-2025, as they are.
 - Alaska: strokes 2013-2026 joined into flashes (within 1 second and 10 km of the first stroke), times 23/14 years.
 - Hawaii: FLASHMAP strokes 2019-2025, times 0.322 (NLDN flashes per FLASHMAP stroke over the lower 48 in the same years; 0.31 to 0.33 in
   every year), times 23/7 years, spread evenly over the 0.1 degree cells in each 0.25 degree cell."""
import csv, glob, json, os, sys
import numpy as np
from matplotlib.path import Path
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, HERE + '/../../tools']
from common import BORDERS
from fetch import DATA, have
YEARS, AK_YEARS, HI_YEARS, PER_STROKE = 23, 14, 7, .322
KM = 111.19


def rings(g):
    return [np.array(p[0])[:, :2] for p in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']])]


def cover(R, X, Y):
    P, m = np.c_[X.ravel(), Y.ravel()], np.zeros(X.size, bool)
    for r in R:
        q = np.where((P[:, 0] >= r[:, 0].min()) & (P[:, 0] <= r[:, 0].max()) & (P[:, 1] >= r[:, 1].min()) & (P[:, 1] <= r[:, 1].max()) & ~m)[0]
        if len(q):
            m[q] = Path(r).contains_points(P[q])
    return m.reshape(X.shape)


def alaska(path):
    """Flashes: arrays of year, month (0-11), local solar hour, lat, lon."""
    R = sorted((r['time_utc'], float(r['lat']), float(r['lon'])) for r in csv.DictReader(open(path)) if r['kind'] == 'ground')
    t = np.array([r[0][:19] for r in R], 'datetime64[s]').astype(int); la, lo = np.array([r[1:] for r in R]).T
    near, keep = [], np.zeros(len(R), bool)
    for i in range(len(R)):
        near = [k for k in near if t[i] - t[k] <= 1]
        if not any(np.hypot(la[i] - la[k], (lo[i] - lo[k]) * np.cos(np.radians(la[i]))) * KM <= 10 for k in near):
            keep[i] = True; near.append(i)
    d = t[keep].astype('datetime64[s]')
    return (d.astype('datetime64[Y]').astype(int) + 1970, d.astype('datetime64[M]').astype(int) % 12,
            np.floor((t[keep] / 3600 + lo[keep] / 15) % 24).astype(int), la[keep], lo[keep])


def main(strokes, flashmap):
    G = {}                                                                    # one block of cells per part: south, west, flashes by month and hour
    Z = [np.load(p) for p in sorted(glob.glob(DATA + '/nldn-20*.npz'))]
    assert len(Z) == YEARS
    s, w = (np.round(Z[0][k] - .05, 1) for k in ('lat', 'lon'))
    G['48'] = dict(s=s, w=w, month=sum(z['month'].astype(float) for z in Z), hour=sum(z['hod'].astype(float) for z in Z),
                   year={2003 + i: z['month'].sum(0) for i, z in enumerate(Z)}, k=1, y=YEARS, ok=Z[0]['area'] > 0)
    y, m, h, la, lo = alaska(strokes)
    s, w = np.round(np.arange(510, 720) / 10, 1), np.round(np.arange(-1800, -1290) / 10, 1)
    b = [np.append(s, 72.), np.append(w, -129.)]
    H = lambda q: np.histogram2d(la[q], lo[q], b)[0]
    G['AK'] = dict(s=s, w=w, month=np.array([H(m == k) for k in range(12)]), hour=np.array([H(h == k) for k in range(24)]),
                   year={k: H(y == k) for k in range(2013, 2027)}, k=YEARS / AK_YEARS, y=AK_YEARS, ok=np.ones((len(s), len(w)), bool))
    import fetch as own
    del sys.modules['fetch']; sys.path.insert(0, HERE + '/../NL/world')
    import fetch as world                                                     # countries/NL/world/fetch.py
    sys.modules['fetch'] = own
    fs, fw, days, n = world.read(flashmap, box=(-161., 18.5, -154., 22.5))
    s, w = np.round(np.arange(185, 225) / 10, 1), np.round(np.arange(-1610, -1540) / 10, 1)
    i, j = np.floor((s + .05 - fs[0]) * 4).astype(int), np.floor((w + .05 - fw[0]) * 4).astype(int)
    part = (.1 / .25) ** 2 * PER_STROKE
    mo, yr = np.array([d.month - 1 for d in days]), np.array([d.year for d in days])
    G['HI'] = dict(s=s, w=w, month=np.array([n[mo == k].sum(0)[np.ix_(i, j)] * part for k in range(12)]), hour=None,
                   year={k: n[yr == k].sum(0)[np.ix_(i, j)] * part for k in range(2019, 2026)}, k=YEARS / HI_YEARS, y=HI_YEARS, ok=np.ones((len(s), len(w)), bool))

    us, total = [np.array(r) for r in BORDERS['US']['rings']], 0
    with open(HERE + '/grid.csv', 'w') as o:
        o.write('lat_south,lon_west,strokes\n')
        for g in G.values():
            X, Y = np.meshgrid(g['w'] + .05, g['s'] + .05)
            g['X'], g['Y'], g['area'] = X, Y, (KM * .1) ** 2 * np.cos(np.radians(Y))
            v = np.rint(g['month'].sum(0) * g['k']).astype(int)
            for a, b in np.argwhere(cover(us, X, Y) & (v > 0)):
                o.write(f"{g['s'][a]:.1f},{g['w'][b]:.1f},{v[a, b]}\n"); total += v[a, b]
    print('flashes on the map', total)

    lakes = [r for f in json.load(open(have('lakes.geojson'), encoding='utf-8'))['features'] for r in rings(f['geometry']) if r[:, 0].max() > -170 and r[:, 0].min() < -66 and r[:, 1].max() > 24]
    town = [(p['latitude'], p['longitude'], p['name'].replace('Barlett', 'Bartlett'), p['adm1name']) for p in (f['properties'] for f in json.load(open(have('cities.geojson'), encoding='utf-8'))['features']) if p['adm0_a3'] == 'USA']
    ta, to = np.array([t[:2] for t in town]).T
    out, half = {}, {}
    for f in json.load(open(have('states.geojson'), encoding='utf-8'))['features']:
        p = f['properties']
        if p['iso_a2'] != 'US':
            continue
        cc, R = p['postal'], rings(f['geometry'])
        g = G.get(cc, G['48']); X, Y = g['X'], g['Y']
        land = cover(R, X, Y) & g['ok']
        ix = np.argwhere(land)
        dry = land & ~cover([r for r in lakes if r[:, 0].max() > X[land].min() and r[:, 0].min() < X[land].max() and r[:, 1].max() > Y[land].min() and r[:, 1].min() < Y[land].max()], X, Y)
        a, t = g['area'], g['month'].sum(0)
        e = dict(n=p['name'], d=round(float(t[dry].sum() / a[dry].sum() / g['y']), 3), t=int(round(float(t[dry].sum()))), y=g['y'], c=int(dry.sum()),
                 m=[round(100 * float(q[dry].sum() / t[dry].sum()), 1) for q in g['month']])
        if g['hour'] is not None:
            e['h'] = int(np.argmax([q[dry].sum() for q in g['hour']]))
        v = {k: float(q[dry].sum() / a[dry].sum()) for k, q in g['year'].items()}
        e['hi'], e['lo'] = max(v, key=v.get), min(v, key=v.get)
        if g is G['48']:
            half[cc] = [np.mean([q for k, q in v.items() if c(k)]) for c in (lambda k: k % 2, lambda k: k % 2 == 0, lambda k: k < 2014, lambda k: k >= 2014)]
        # the busiest area: 3 by 3 cells, about 30 km, mostly on this state's land
        best = None
        if cc != 'HI' and dry.sum() >= 9:
            for i, j in np.argwhere(dry):
                q = np.s_[max(0, i - 1):i + 2, max(0, j - 1):j + 2]; k = dry[q]
                if k.sum() >= 6:
                    u = t[q][k].sum() / a[q][k].sum() / g['y']
                    if best is None or u > best[0]:
                        best = u, Y[i, j], X[i, j]
        if best:
            u, la0, lo0 = best
            km = np.hypot((ta - la0) * KM, (to - lo0) * KM * np.cos(np.radians(la0))); k = int(np.argmin(km))
            way = ['north', 'north-east', 'east', 'south-east', 'south', 'south-west', 'west', 'north-west'][int(round(np.degrees(np.arctan2((lo0 - to[k]) * np.cos(np.radians(la0)), la0 - ta[k])) / 45)) % 8]
            where = f'around {town[k][2]}' if km[k] < 15 else f'about {round(km[k] / 5) * 5} km {way} of {town[k][2]}'
            e['q'] = [round(float(u), 2), round(float(la0), 2), round(float(lo0), 2), where + ('' if town[k][3] == p['name'] or town[k][2] == 'Washington,  D.C.' else ', ' + town[k][3])]
        e['r'] = [[[round(float(x), 2), round(float(y), 2)] for x, y in r] for r in R if len(r) > 3]
        out[cc] = e
    for k, cc in enumerate(sorted((c for c in out if c != 'DC'), key=lambda c: -out[c]['d'])):
        out[cc]['k'] = k + 1
    json.dump(out, open(HERE + '/states.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    for cc in sorted(out, key=lambda c: -out[c]['d']):
        e = out[cc]; print(e.get('k', '-'), cc, e['n'], e['d'], e['t'], 'cells', e['c'], 'month', int(np.argmax(e['m'])) + 1, 'hour', e.get('h'), e['hi'], e['lo'], e.get('q'))
    q = np.array([half[c] for c in half if c != 'DC']); rank = lambda v: np.argsort(np.argsort(v))
    print('rank of the 48 states: odd against even years r %.3f; 2003-2013 against 2014-2025 r %.3f, level x%.2f' % (
        np.corrcoef(rank(q[:, 0]), rank(q[:, 1]))[0, 1], np.corrcoef(rank(q[:, 2]), rank(q[:, 3]))[0, 1], q[:, 3].mean() / q[:, 2].mean()))


if __name__ == '__main__':
    main(*sys.argv[1:])
