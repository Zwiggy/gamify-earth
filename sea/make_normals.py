"""Turn a country's daily sea temperatures into stations.csv and normals.csv, the files the sea map is drawn from.

usage: python3 sea/make_normals.py XX days.csv      or lakes/XX for lakes and rivers.        standard library only
Input columns: id,name,lat,lon,day,mean_c (others are ignored), one row per station and day. Values under -1 or over 32 C are left out.
normals.csv: the year is cut into 36 stretches (three a month: days 1-10, 11-20, 21-end). For each station and stretch: the number of days,
the average, and the coldest and warmest tenth of days. Only stretches with days from at least 3 years. A moved buoy gets its last place."""
import csv, collections, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); cc = sys.argv[1] if '/' in sys.argv[1] else 'sea/' + sys.argv[1]; S = collections.defaultdict(list); out = 0
for r in csv.DictReader(open(sys.argv[2], encoding='utf-8')):
    if not r['mean_c'] or not r['id']: continue
    v = float(r['mean_c'])
    if -1 <= v <= 32: S[r['id']].append((r['day'], v, r['name'], r['lat'], r['lon']))
    else: out += 1
with open(f'{H}/{cc}/stations.csv', 'w', newline='', encoding='utf-8') as a, open(f'{H}/{cc}/normals.csv', 'w', newline='', encoding='utf-8') as b:
    a, b = csv.writer(a, lineterminator='\n'), csv.writer(b, lineterminator='\n'); a.writerow('id,name,lat,lon,first_day,last_day,days'.split(',')); b.writerow('station,stretch,days,mean_c,cold_tenth_c,warm_tenth_c'.split(','))
    for i, L in sorted(S.items(), key=lambda q: -float(q[1][-1][3])):
        L.sort(); a.writerow([i, L[-1][2], *('%.4f' % float(q) for q in L[-1][3:5]), L[0][0], L[-1][0], len(L)]); T = collections.defaultdict(list)
        for d, v, *_ in L: T[(int(d[5:7]) - 1) * 3 + min(2, (int(d[8:]) - 1) // 10)].append((v, d[:4]))
        for k in sorted(T):
            v = sorted(q[0] for q in T[k])
            if len({q[1] for q in T[k]}) >= 3: b.writerow([i, k + 1, len(v), '%.1f' % (sum(v) / len(v)), v[len(v) // 10], v[-1 - len(v) // 10]])
print(cc, len(S), 'stations,', sum(map(len, S.values())), 'days,', out, 'left out')
