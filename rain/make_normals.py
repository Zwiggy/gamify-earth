"""Turn a country's daily rain into stations.csv and normals.csv, the files the rain map is drawn from.

usage: python3 rain/make_normals.py XX days.csv [FIRST_YEAR]       standard library only. FIRST_YEAR: the usual is worked out from this year on (default 1991)
Input columns: id,name,lat,lon,day,rain_mm (others are ignored), one row per station and day; snow counts as melted water. A dry day is 0 or less; a missing day is empty.
stations.csv: every station with at least one year of days, and its wettest day ever. normals.csv: for each station and month, the years used, the usual amount,
the usual number of days with 1 mm or more, and the driest and wettest such month. A month counts if at most 2 days are missing; at least 8 such years are needed."""
import calendar, collections, csv, os, sys
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1]; Y0 = sys.argv[3] if len(sys.argv) > 3 else '1991'
S, M = {}, collections.defaultdict(dict); seen, clash = {}, 0
for r in csv.DictReader(open(sys.argv[2], encoding='utf-8')):
    if not r['rain_mm']: continue
    i, d, v = r['id'], r['day'], max(0., float(r['rain_mm'])); k = (i, d)
    if k in seen: clash += seen[k] != v; continue
    seen[k] = v; s = S.setdefault(i, [r['name'], r['lat'], r['lon'], d, d, 0, -1., '']); s[5] += 1; s[3] = min(s[3], d)
    if d >= s[4]: s[0], s[1], s[2], s[4] = r['name'], r['lat'], r['lon'], d
    if v > s[6]: s[6], s[7] = v, d
    m = M[i].setdefault(d[:7], [0, 0., 0]); m[0] += 1; m[1] += v; m[2] += v >= 1
n = 0
with open(f'{H}/{cc}/stations.csv', 'w', newline='', encoding='utf-8') as a, open(f'{H}/{cc}/normals.csv', 'w', newline='', encoding='utf-8') as b:
    a, b = csv.writer(a, lineterminator='\n'), csv.writer(b, lineterminator='\n'); a.writerow('id,name,lat,lon,first_day,last_day,days,wettest_mm,wettest_day'.split(',')); b.writerow('station,month,years,rain_mm,wet_days,driest_mm,wettest_mm'.split(','))
    for i, s in sorted(S.items(), key=lambda q: -float(q[1][1])):
        if s[5] < 365: continue
        a.writerow([i, s[0], '%.4f' % float(s[1]), '%.4f' % float(s[2]), *s[3:6], '%.1f' % s[6], s[7]]); T = collections.defaultdict(list)
        for ym, (k, t, w) in M[i].items():
            if ym[:4] >= Y0 and k >= calendar.monthrange(int(ym[:4]), int(ym[5:]))[1] - 2: T[int(ym[5:])].append((t, w))
        if len(T) == 12 and min(map(len, T.values())) >= 8:                        # the whole year or nothing, so that a year's sum can be shown
            n += 1
            for m in sorted(T): t = [q[0] for q in T[m]]; b.writerow([i, m, len(t), '%.1f' % (sum(t) / len(t)), '%.1f' % (sum(q[1] for q in T[m]) / len(t)), '%.1f' % min(t), '%.1f' % max(t)])
print(cc, sum(s[5] >= 365 for s in S.values()), 'stations,', len(seen), 'days,', n, 'with a usual year,', clash, 'days given twice with different amounts (the first was kept)')
