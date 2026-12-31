"""Turn a country's daily river flows or lake levels into stations.csv and normals.csv, the files the map is drawn from.

usage: python3 rivers/make_normals.py rivers/XX days.csv [FIRST_YEAR]     (or levels/XX)     standard library only. FIRST_YEAR: the usual is worked out from this year on (default 1991)
Input columns: id,name,lat,lon,day,value (others are ignored), one row per place and day. Flow in cubic metres a second, level in centimetres above any zero that stays the same.
stations.csv: every place with at least one year of days, its average, and its highest and lowest day. If days.csv has the columns water, basin or regulated, they come along.
normals.csv: the year is cut into 36 stretches (three a month: days 1-10, 11-20, 21-end). For each: the years used, the middle value, and the lowest and highest tenth of days.
A stretch needs 8 such years, and a place needs at least 30 stretches.
If a gauge's zero point changed, give the older rows a column part above 0: only part 0 is used here."""
import array, collections, csv, os, sys
H = os.path.dirname(os.path.abspath(__file__)); D = f'{H}/../{sys.argv[1]}'; Y0 = sys.argv[3] if len(sys.argv) > 3 else '1991'; MORE = ('water', 'basin', 'regulated'); flow = sys.argv[1].startswith('rivers')
OK = {None, '', '0'}; S, M, Y, clash = {}, collections.defaultdict(lambda: array.array('d')), collections.defaultdict(set), 0
for r in csv.DictReader(open(sys.argv[2], encoding='utf-8')):
    if not r['value'] or r.get('part') not in OK: continue
    i, d, v = r['id'], r['day'], float(r['value']); s = S.get(i)
    if s is None: s = S[i] = dict(name=r['name'], lat=r['lat'], lon=r['lon'], a=d, b='', n=0, t=0., hi=(-1e9, ''), lo=(1e9, ''), **{k: r.get(k) or '' for k in MORE})
    if d <= s['b']:                       # rows of a place must come in order of days
        if d == s['b']: clash += 1; continue
        sys.exit(f'{i}: {d} comes after {s["b"]}. Sort the days of each place first')
    s['b'] = d; s['n'] += 1; s['t'] += v
    if v > s['hi'][0]: s['hi'] = v, d
    if v < s['lo'][0]: s['lo'] = v, d
    if d[:4] >= Y0: k = (i, (int(d[5:7]) - 1) * 3 + min(2, (int(d[8:]) - 1) // 10) + 1); M[k].append(v); Y[k].add(d[:4])
g = lambda v: '%.4g' % v if flow and abs(v) < 1000 else '%.0f' % v
n = 0
with open(D + '/stations.csv', 'w', newline='', encoding='utf-8') as a, open(D + '/normals.csv', 'w', newline='', encoding='utf-8') as b:
    a, b = csv.writer(a, lineterminator='\n'), csv.writer(b, lineterminator='\n'); a.writerow('id,name,lat,lon,first_day,last_day,days,average,highest,highest_day,lowest,lowest_day'.split(',') + list(MORE)); b.writerow('station,stretch,years,middle,low_tenth,high_tenth'.split(','))
    for i, s in sorted(S.items(), key=lambda q: -float(q[1]['lat'])):
        if s['n'] < 365: continue
        a.writerow([i, s['name'], '%.4f' % float(s['lat']), '%.4f' % float(s['lon']), s['a'], s['b'], s['n'], g(s['t'] / s['n']), g(s['hi'][0]), s['hi'][1], g(s['lo'][0]), s['lo'][1], *[s[k] for k in MORE]])
        K = [k for k in range(1, 37) if len(Y[(i, k)]) >= 8]
        if len(K) < 30: continue
        n += 1
        for k in K: v = sorted(M[(i, k)]); b.writerow([i, k, len(Y[(i, k)]), g(v[len(v) // 2]), g(v[len(v) // 10]), g(v[-1 - len(v) // 10])])
print(sys.argv[1], sum(s['n'] >= 365 for s in S.values()), 'places,', sum(s['n'] for s in S.values()), 'days,', n, 'with a usual year,', clash, 'days given twice (the first was kept)')
