"""Turn a country's ice on lakes, rivers or the sea into stations.csv and normals.csv, the files the ice map is drawn from.

usage: python3 ice/make_normals.py XX ice.csv [FIRST_YEAR]       standard library only. FIRST_YEAR: the usual is worked out from this year on (default 1991)
Input columns: id,name,lat,lon,day,kind,value (others are ignored). kind: out (the day the ice was gone from sight), frozen (the day it froze for the winter), cm (thickness, in value).
stations.csv: for each place, the usual day of freezing and of ice-out (the middle one of at least 8 years, as month-day), its earliest and latest ice-out ever, and its thickest ice.
normals.csv: thickness in 36 stretches of the year (three a month), at least 8 years: the average, and the thinnest and thickest tenth. Only days with ice that could be measured."""
import collections, csv, datetime, os, sys
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1]; Y0 = int(sys.argv[3]) if len(sys.argv) > 3 else 1991; D = datetime.date; S = {}; Z = collections.defaultdict(lambda: collections.defaultdict(dict)); C = collections.defaultdict(list)
for r in csv.DictReader(open(sys.argv[2], encoding='utf-8')):
    if r['kind'] not in ('out', 'frozen', 'cm'): continue
    i, d = r['id'], D.fromisoformat(r['day']); s = S.setdefault(i, [r['name'], r['lat'], r['lon'], d, d, 0]); s[3] = min(s[3], d); s[5] += 1
    if d >= s[4]: s[0], s[1], s[2], s[4] = r['name'], r['lat'], r['lon'], d
    if r['kind'] == 'cm':
        if float(r['value']) > 0: C[i].append((float(r['value']), d))
        continue
    w = d.year + (d.month >= 8)                                                     # the year the winter ends in
    if r['kind'] == 'out' and not 3 <= d.month <= 7 or r['kind'] == 'frozen' and 4 <= d.month <= 9: continue
    Z[i][r['kind']][w] = max(Z[i][r['kind']].get(w, d), d)
last = max(s[4] for s in S.values()).year; far = lambda d, w: (d - D(w, 1, 1)).days
def usual(L): v = sorted(far(d, w) for w, d in L.items() if Y0 <= w <= last); return (D(2001, 1, 1) + datetime.timedelta(v[len(v) // 2])).strftime('%m-%d') if len(v) >= 8 else ''
with open(f'{H}/{cc}/stations.csv', 'w', newline='', encoding='utf-8') as a, open(f'{H}/{cc}/normals.csv', 'w', newline='', encoding='utf-8') as b:
    a, b = csv.writer(a, lineterminator='\n'), csv.writer(b, lineterminator='\n'); a.writerow('id,name,lat,lon,first_day,last_day,rows,usual_freezing,usual_iceout,iceout_years,earliest_iceout,latest_iceout,thickest_cm,thickest_day'.split(',')); b.writerow('station,stretch,years,ice_cm,thin_tenth_cm,thick_tenth_cm'.split(','))
    for i, s in sorted(S.items(), key=lambda q: -float(q[1][1])):
        o = Z[i]['out']; e = sorted((far(d, w), d) for w, d in o.items()); t = max(C[i], default=None); a.writerow([i, s[0], '%.4f' % float(s[1]), '%.4f' % float(s[2]), *s[3:6], usual(Z[i]['frozen']), usual(o), len(o), e[0][1] if e else '', e[-1][1] if e else '', '%.0f' % t[0] if t else '', t[1] if t else '']); T = collections.defaultdict(list)
        for v, d in C[i]:
            if d.year >= Y0: T[(d.month - 1) * 3 + min(2, (d.day - 1) // 10) + 1].append((v, d.year))
        for k in sorted(T):
            v = sorted(q[0] for q in T[k]); n = len({q[1] for q in T[k]})
            if n >= 8: b.writerow([i, k, n, '%.1f' % (sum(v) / len(v)), '%.0f' % v[len(v) // 10], '%.0f' % v[-1 - len(v) // 10]])
print(cc, len(S), 'places,', sum(map(len, C.values())), 'thicknesses,', sum(len(z['out']) for z in Z.values()), 'ice-outs')
