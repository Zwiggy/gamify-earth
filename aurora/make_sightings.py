"""People's aurora sightings for the whole world, from Aurorasaurus (CC0): sightings.csv and sightings-by-country.csv.

usage: python3 aurora/make_sightings.py web_observations_2014-08-01_to_2025-08-02_cleaned.csv
File: https://zenodo.org/records/16783265 (8 MB). Standard library only.
Only reports that say "I saw aurora", and only if the sun was down there at that time: the rest have a wrong time or place. Places are rounded to whole squares of 1 degree, so nobody's home shows.
"nights" counts different nights: one great storm with 500 reports is one night. A night runs from noon to noon by the sun."""
import csv, datetime as D, math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../tools')
from common import BORDERS
B = [(cc, r, min(p[0] for p in r), min(p[1] for p in r), max(p[0] for p in r), max(p[1] for p in r)) for cc, b in BORDERS.items() for r in b['rings']]


def sun(lat, lon, t):
    """Height of the sun in degrees, good to about a degree. t is UTC."""
    r = math.pi / 180; d = (t - D.datetime(2000, 1, 1, 12)).total_seconds() / 86400; g = (357.53 + .98560028 * d) * r
    L = (280.46 + .98564736 * d + 1.915 * math.sin(g) + .02 * math.sin(2 * g)) * r; e = 23.44 * r; dec = math.asin(math.sin(e) * math.sin(L))
    H = (280.46 + 360.98564737 * d + lon) * r - math.atan2(math.cos(e) * math.sin(L), math.cos(L))
    return math.asin(math.sin(lat * r) * math.sin(dec) + math.cos(lat * r) * math.cos(dec) * math.cos(H)) / r


def country(lon, lat):
    hits = {}
    for cc, r, x0, y0, x1, y1 in B:
        if x0 <= lon <= x1 and y0 <= lat <= y1:
            j = len(r) - 1
            for i in range(len(r)):
                if (r[i][1] > lat) != (r[j][1] > lat) and lon < (r[j][0] - r[i][0]) * (lat - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]:
                    hits[cc] = not hits.get(cc, False)
                j = i
    return next((c for c, v in hits.items() if v), None)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    cells, land, n, away, day = {}, {}, 0, 0, 0
    for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')):
        if r['see_aurora'] != 'True':
            continue
        lat, lon = float(r['st_y']), float(r['st_x'])
        if not (-90 < lat < 90 and -180 <= lon < 180):
            away += 1; continue
        t = D.datetime.fromisoformat(r['time_start'][:19])
        if sun(lat, lon, t) > 0:
            day += 1; continue
        n += 1
        night = (t + D.timedelta(hours=lon / 15 - 12)).date()
        c = cells.setdefault((int(lat // 1), int(lon // 1)), [0, set()]); c[0] += 1; c[1].add(night)
        k = country(lon, lat)
        if k:
            c = land.setdefault(k, [0, set()]); c[0] += 1; c[1].add(night)
    for name, head, d in (('sightings.csv', ['lat_south', 'lon_west'], cells), ('sightings-by-country.csv', ['country'], land)):
        with open(f'{H}/{name}', 'w', newline='') as o:
            w = csv.writer(o); w.writerow(head + ['sightings', 'nights'])
            w.writerows([*(k if isinstance(k, tuple) else (k,)), c[0], len(c[1])] for k, c in sorted(d.items()))
    print(n, 'sightings,', away, 'without a usable place,', day, 'with the sun up,', len(cells), 'squares,', len(land), 'countries')
