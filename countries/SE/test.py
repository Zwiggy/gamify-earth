"""Sweden: is the ground near tall things struck more often than chance? Needs numpy.
usage: python3 test.py FIRST_YEAR MAX_ERROR_KM tall.json turbines.json strokes.csv.gz [more.csv.gz ...]
Counting, shifting and resampling are Denmark's (countries/DK/test.py, by martinwelen); the ring is Norway's (countries/NO/test.py).
The two json files are answers from OpenStreetMap's Overpass API to the questions in those files, with "SE" as the country.
ONLY="300 m" in the environment runs just the rows whose name holds that text, so the parts can run side by side.
Left out: five bridge towers whose height tag cannot be right (404 and 492 are probably feet, Älvsborgsbron's 331 is a mast's)."""
import csv, gzip, importlib.util, json, os, sys
import numpy as np
spec = importlib.util.spec_from_file_location('no', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../NO/test.py'))
no = importlib.util.module_from_spec(spec); spec.loader.exec_module(no)
dk, flat, test, ring = no.dk, no.flat, no.test, no.ring


def wrong(t, h):
    return h > 300 and t.get('man_made') != 'mast'


if __name__ == '__main__':
    first, worst = int(sys.argv[1]), float(sys.argv[2])
    T, LA, LO = [], [], []
    for p in sys.argv[5:]:
        for r in csv.DictReader(gzip.open(p, 'rt')):
            if r['kind'] == 'ground' and int(r['time_utc'][:4]) >= first and float(r['error_km']) <= worst:
                T.append(r['time_utc'][:10]); LA.append(float(r['lat'])); LO.append(float(r['lon']))
    day = np.array(T); fx, fy = flat(np.array(LA), np.array(LO))
    H = {300: [], 150: [], 100: [], 50: []}
    for e in json.load(open(sys.argv[3]))['elements']:
        h = dk.metres(e['tags'].get('height'))
        if h and h >= 50 and not wrong(e['tags'], h):
            H[max(k for k in H if h >= k)].append(flat(*dk.place(e)))
    taller, S = np.empty((0, 2)), {}
    for k in H:
        s = dk.sites(H[k])
        S[k] = np.array([p for p in s if not len(taller) or np.hypot(*(taller - p).T).min() > 2]).reshape(-1, 2)
        if k > 50:
            taller = np.vstack([taller, S[k]])
    wind = np.array([p for p in (flat(*dk.place(e)) for e in json.load(open(sys.argv[4]))['elements']) if np.hypot(*(taller - p).T).min() > 2])
    print('ground strokes', len(fx), '| storm days', len(set(T)))
    print('| Near | Sites | Strokes | By chance | Times chance | Range |\n|---|---|---|---|---|---|')
    for name, s in (('300 m or more', S[300]), ('150 to 300 m', S[150]), ('100 to 150 m', S[100]), ('50 to 100 m', S[50]), ('wind turbines', wind)):
        if os.environ.get('ONLY', '') not in name:
            continue
        test(name + ', within 300 m', fx, fy, day, s, .3)
        if s is not wind:
            test(name + ', ring 300 m to 1 km', fx, fy, day, s, 1, ring)
