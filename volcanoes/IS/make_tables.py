"""Turn the folder fetch.py filled into volcanoes.csv, eruptions.csv and sample.csv. usage: python3 volcanoes/IS/make_tables.py DIR     standard library only
Eruptions come from three places, named in the column source: "catalogue" (the Institute's Catalogue of Icelandic Volcanoes, five volcanoes, to 2015), "notice" (the first red aviation notice of each eruption on Reykjanes since 2021), and
"NOAA" (significant eruptions of the volcanoes the catalogue does not cover yet: https://www.ngdc.noaa.gov/hazel/, public domain)."""
import collections, csv, glob, json, os, sys, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1]; J = lambda n: json.load(open(f'{D}/{n}.json', encoding='utf-8')); V = {v['code']: v for v in J('volcanoes') if v['country']['iso_code'] == 'IS'}; W = csv.writer
clean = lambda s: s if s not in ('-1', '-1.0', '', None) else ''
E = [[e['id_volcano'], int(e['start_date_year']), clean(e['start_date_month']), clean(e['start_date_day']), clean(e['end_date_year']), clean(e['vei_maximum']) if 'Unconfirmed' not in e['eruption_type'] else '', e['eruption_type'], 'catalogue'] for e in J('eruptions')]
covered = {e[0] for e in E}; red = sorted((n['published_at'][:10], n['volcano_code']) for n in J('vona') if n['aviation_color']['code'] == 'RED'); last = {}
for d, c in red:
    if c == 'KRY': c = 'FAG'                               # the notices of 2021 and 2022 carry the code of Krysuvik, but both eruptions were at Fagradalsfjall
    if c not in last or last[c] < d[:8] + '00' and (int(d[:4]) - int(last[c][:4])) * 365 + (int(d[5:7]) - int(last[c][5:7])) * 30 + int(d[8:]) - int(last[c][8:]) > 14: E.append([c, int(d[:4]), str(int(d[5:7])), str(int(d[8:])), '', '', 'Lava from fissures', 'notice'])
    last[c] = d
f = D + '/noaa.json'
if not os.path.exists(f): open(f, 'wb').write(urllib.request.urlopen('https://www.ngdc.noaa.gov/hazel/hazard-service/api/v1/volcanoes?country=Iceland', timeout=60).read())
num = {int(v['si_code']): c for c, v in V.items() if v['si_code']}
for r in json.load(open(f))['items']:
    c = num.get(r.get('volcanoLocationNewNum'))
    if c and c not in covered and r['year'] < 2021 and r.get('vei') is not None: E.append([c, r['year'], r.get('month') or '', r.get('day') or '', '', r['vei'], '', 'NOAA'])
E.sort(key=lambda e: (e[1], int(e[2] or 0), int(e[3] or 0))); N = collections.Counter(e[0] for e in E if 'nconfirmed' not in e[6])
with open(H + '/eruptions.csv', 'w', newline='', encoding='utf-8') as o: w = W(o, lineterminator='\n'); w.writerow('volcano,year,month,day,end_year,size,type,source'.split(',')); w.writerows(E)
with open(H + '/volcanoes.csv', 'w', newline='', encoding='utf-8') as o:
    w = W(o, lineterminator='\n'); w.writerow('id,name,lat,lon,height,zone'.split(','))
    for c, v in sorted(V.items(), key=lambda q: -N[q[0]]): z = v['zone']; w.writerow([c, v['name'], v['geom_point']['coordinates'][1], v['geom_point']['coordinates'][0], v['height'], (z.get('name_en') if isinstance(z, dict) else z) or ''])
q = sorted(glob.glob(D + '/quakes-*.csv'))[-2]; R = list(csv.DictReader(open(q)))[-1000:]
with open(H + '/sample.csv', 'w', newline='') as o: w = csv.DictWriter(o, list(R[0]), lineterminator='\n'); w.writeheader(); w.writerows(R)
print(len(V), 'volcanoes,', len(E), 'eruptions:', collections.Counter(e[7] for e in E), 'by volcano', dict(N), '| no match:', [r['name'] for r in json.load(open(f))['items'] if r.get('volcanoLocationNewNum') not in num])
