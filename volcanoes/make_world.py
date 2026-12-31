"""World picture: significant eruptions from NOAA's National Centers for Environmental Information (public domain, no key), one row per volcano. usage: python3 volcanoes/make_world.py     writes volcanoes/world.csv
"Significant": it killed someone, did about a million dollars of damage, was large (6 or more on the 0-8 scale), or caused a tsunami or a large earthquake. So a quiet country here can still have many volcanoes."""
import csv, json, os, urllib.request
U = 'https://www.ngdc.noaa.gov/hazel/hazard-service/api/v1/volcanoes?page='; R, k = [], 1
while True:
    d = json.loads(urllib.request.urlopen(U + str(k), timeout=60).read()); R += d['items']; k += 1
    if k > d['totalPages']: break
V = {}
for r in R:
    if r.get('latitude') is None: continue
    V.setdefault((r['name'], r['country']), []).append(r)
with open(os.path.dirname(os.path.abspath(__file__)) + '/world.csv', 'w', newline='', encoding='utf-8') as o:
    w = csv.writer(o, lineterminator='\n'); w.writerow('name,country,lat,lon,eruptions,first_year,last_year,largest,deaths'.split(','))
    for (n, c), L in sorted(V.items(), key=lambda q: -len(q[1])): w.writerow([n, c, L[0]['latitude'], L[0]['longitude'], len(L), min(r['year'] for r in L), max(r['year'] for r in L), max((r['vei'] for r in L if r.get('vei') is not None), default=''), sum(r.get('deathsTotal') or r.get('deaths') or 0 for r in L) or ''])
print(len(R), 'eruptions at', len(V), 'volcanoes')
