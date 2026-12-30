"""Estonia's sea in a usual August: squares.csv and sample.csv.
usage: python3 sea/EE/make_squares.py PROFILES.csv DAYS.csv   standard library only.
Each place's level comes from the same fit as test.py (places with 3 or more Augusts), so a place measured
only in warm years is not made to look warm. sample.csv: 985 profile values spread over the period plus the
15 coastal stations on 2026-08-01."""
import collections, csv, math, os, statistics, sys
from test import HERE, fit, load
if __name__ == '__main__':
    obs, coast = load(sys.argv[1], sys.argv[2]); f = fit(obs + coast, 8, minplace=3)
    xy = collections.defaultdict(list)
    for x in f['q']: xy[x['place']].append((x['lat'], x['lon']))
    sq = collections.defaultdict(list)
    for place, level in f['P'].items():
        lat = statistics.mean(v[0] for v in xy[place]); lon = statistics.mean(v[1] for v in xy[place])
        sq[(math.floor(lat * 10) / 10, math.floor(lon * 10) / 10)].append(level)
    with open(os.path.join(HERE, 'squares.csv'), 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n'); w.writerow(['lat_south', 'lon_west', 'places', 'august_c'])
        for (lat, lon), vals in sorted(sq.items()):
            w.writerow([f'{lat:.1f}', f'{lon:.1f}', len(vals), round(statistics.mean(vals), 1)])
    prof = sorted(csv.DictReader(open(sys.argv[1], encoding='utf-8')), key=lambda r: r['time'])
    idx = [round(i * (len(prof) - 1) / 984) for i in range(985)]
    days = [r for r in csv.DictReader(open(sys.argv[2], encoding='utf-8')) if r['day'] == '2026-08-01']
    with open(os.path.join(HERE, 'sample.csv'), 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(['place', 'name', 'lat', 'lon', 'time', 'depth_m', 'temp_c', 'source'])
        for i in idx:
            r = prof[i]
            w.writerow([r['station_id'], '', r['latitude'], r['longitude'], r['time'], r['depth'], r['temp'],
                        r.get('source') or 'profile'])
        for r in sorted(days, key=lambda c: c['name']):
            w.writerow([r['id'], r['name'], r['lat'], r['lon'], r['day'], '', r['mean_c'],
                        'Keskkonnaagentuur coastal station, mean of the day'])
    print(len(f['P']), 'places,', len(sq), 'squares,', len(idx) + len(days), 'sample rows')
