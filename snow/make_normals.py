"""Turn a country's daily snow depths into stations.csv and normals.csv, the files the snow map is drawn from.

usage: python3 snow/make_normals.py XX days.csv [FIRST_YEAR]       standard library only. FIRST_YEAR: the usual is worked out from this year on (default 1991)
Input columns: id,name,lat,lon,day,snow_cm (others are ignored), one row per station and day. No snow is 0 or less; a missing day is empty.
stations.csv: every station with at least one year of days, and its deepest day ever. normals.csv: the year is cut into 36 stretches (three a month: days 1-10, 11-20, 21-end).
For each: the years used, the average depth, and the shallowest and deepest tenth of days. A stretch needs 8 such years, and a station needs at least the 21 stretches from November to May."""
import collections, csv, os, sys
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1]; Y0 = sys.argv[3] if len(sys.argv) > 3 else '1991'
S, M, seen, clash = {}, collections.defaultdict(lambda: collections.defaultdict(list)), {}, 0; WINTER = {*range(1, 16), *range(31, 37)}
for r in csv.DictReader(open(sys.argv[2], encoding='utf-8')):
    if not r['snow_cm']: continue
    i, d, v = r['id'], r['day'], max(0., float(r['snow_cm'])); k = (i, d)
    if k in seen: clash += seen[k] != v; continue
    seen[k] = v; s = S.setdefault(i, [r['name'], r['lat'], r['lon'], d, d, 0, -1., '']); s[5] += 1; s[3] = min(s[3], d)
    if d >= s[4]: s[0], s[1], s[2], s[4] = r['name'], r['lat'], r['lon'], d
    if v > s[6]: s[6], s[7] = v, d
    if d[:4] >= Y0: M[i][(int(d[5:7]) - 1) * 3 + min(2, (int(d[8:]) - 1) // 10) + 1].append((v, d[:4]))
n = 0
with open(f'{H}/{cc}/stations.csv', 'w', newline='', encoding='utf-8') as a, open(f'{H}/{cc}/normals.csv', 'w', newline='', encoding='utf-8') as b:
    a, b = csv.writer(a, lineterminator='\n'), csv.writer(b, lineterminator='\n'); a.writerow('id,name,lat,lon,first_day,last_day,days,deepest_cm,deepest_day'.split(',')); b.writerow('station,stretch,years,depth_cm,low_tenth_cm,high_tenth_cm'.split(','))
    for i, s in sorted(S.items(), key=lambda q: -float(q[1][1])):
        if s[5] < 365: continue
        a.writerow([i, s[0], '%.4f' % float(s[1]), '%.4f' % float(s[2]), *s[3:6], '%.0f' % s[6], s[7]]); T = {k: L for k, L in M[i].items() if len({y for _, y in L}) >= 8}
        if not WINTER <= set(T): continue
        n += 1
        for k in sorted(T): v = sorted(q[0] for q in T[k]); b.writerow([i, k, len({y for _, y in T[k]}), '%.1f' % (sum(v) / len(v)), '%.0f' % v[len(v) // 10], '%.0f' % v[-1 - len(v) // 10]])
print(cc, sum(s[5] >= 365 for s in S.values()), 'stations,', len(seen), 'days,', n, 'with a usual winter,', clash, 'days given twice with different depths (the first was kept)')
