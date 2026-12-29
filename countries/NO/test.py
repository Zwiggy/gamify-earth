"""Norway: is the ground near tall things struck more often than chance? Needs numpy.
usage: python3 test.py FIRST_YEAR MAX_ERROR_KM tall.json turbines.json strokes.csv.gz [more.csv.gz ...]
Counting, shifting and resampling are Denmark's (countries/DK/test.py, by martinwelen); only the choice of things is new.
The two json files are answers from OpenStreetMap's Overpass API to the questions in that file, with "NO" in place of "DK"
and turbines asked for by country: nwr["power"="generator"]["generator:source"="wind"](area.a).
Norwegian masts stand on hills, and hills may be struck more anyway. So the ring from 300 m to 1 km around each mast is counted too:
an effect of the hill should show there, an effect of the mast should not."""
import csv, gzip, importlib.util, json, os, sys
import numpy as np
spec = importlib.util.spec_from_file_location('dk', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../DK/test.py'))
dk = importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)
flat = lambda la, lo: dk.utm32(la, np.asarray(lo) - 6)   # the same flat map, centred on 15 E instead of 9 E
whole = dk.near


def ring(fx, fy, order, S, r):
    return whole(fx, fy, order, S, r) & ~whole(fx, fy, order, S, .3)


def test(name, fx, fy, day, S, r, shape=whole):
    if len(S):
        dk.near = shape
        dk.test(name, fx, fy, day, S, r)
        dk.near = whole


if __name__ == '__main__':
    first, worst = int(sys.argv[1]), float(sys.argv[2])
    T, LA, LO = [], [], []
    for p in sys.argv[5:]:
        for r in csv.DictReader(gzip.open(p, 'rt')):
            if r['kind'] == 'ground' and int(r['time_utc'][:4]) >= first and float(r['error_km']) <= worst:
                T.append(r['time_utc'][:10]); LA.append(float(r['lat'])); LO.append(float(r['lon']))
    day = np.array(T); fx, fy = flat(np.array(LA), np.array(LO))
    H = {150: [], 100: [], 50: []}
    for e in json.load(open(sys.argv[3]))['elements']:
        h = dk.metres(e['tags'].get('height'))
        if h and h >= 50:
            H[150 if h >= 150 else 100 if h >= 100 else 50].append(flat(*dk.place(e)))
    def far(P, Q):
        return np.array([p for p in P if np.hypot(*(np.asarray(Q) - p).T).min() > 2]).reshape(-1, 2)
    big = dk.sites(H[150]); mid = far(dk.sites(H[100]), big); low = far(dk.sites(H[50]), np.vstack([big, mid]))
    wind = far([flat(*dk.place(e)) for e in json.load(open(sys.argv[4]))['elements']], np.vstack([big, mid]))
    print('ground strokes', len(fx), '| storm days', len(set(T)))
    print('| Near | Sites | Strokes | By chance | Times chance | Range |\n|---|---|---|---|---|---|')
    for name, S in (('150 m or more', big), ('100 to 150 m', mid), ('50 to 100 m', low), ('wind turbines', wind)):
        test(name + ', within 300 m', fx, fy, day, S, .3)
        if S is not wind:   # turbines stand too close together for a clean ring
            test(name + ', ring 300 m to 1 km', fx, fy, day, S, 1, ring)
