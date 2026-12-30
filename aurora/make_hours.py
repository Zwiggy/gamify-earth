"""Turn a country's field values into hours.csv, the file the aurora map is drawn from.

usage: python3 aurora/make_hours.py XX field.csv [more.csv ...]
Input columns: time_utc,lat,lon,north_nt, one value every 10 minutes. Needs aurora/XX/stations.csv. Standard library only.

For each station and hour: the swing, highest minus lowest of the hour's six values. An hour with fewer than five values is
left out. So is a swing of 100 nT or more that is over five times the swing at both of the two nearest stations with data:
a real storm is felt hundreds of kilometres away, a car or a repair is not. "active" is a swing of 100 nT or more, "strong" 300 nT or more. Output: station,month,hour_utc,hours,active,strong"""
import csv, math, os, sys
H = os.path.dirname(os.path.abspath(__file__))


def stations(cc):
    return {(round(float(r['lat']), 2), round(float(r['lon']), 2)): r['id'] for r in csv.DictReader(open(f'{H}/{cc}/stations.csv', encoding='utf-8'))}


def swings(cc, files):
    """{(station, 'YYYY-MM-DDTHH'): swing in nT}"""
    S, V = stations(cc), {}
    for f in files:
        for r in csv.DictReader(open(f)):
            s = S.get((round(float(r['lat']), 2), round(float(r['lon']), 2)))
            if s:
                V.setdefault((s, r['time_utc'][:13]), {})[r['time_utc']] = float(r['north_nt'])
    W = {k: max(v.values()) - min(v.values()) for k, v in V.items() if len(v) >= 5}
    P = {i: p for p, i in S.items()}
    near = {i: sorted((j for j in P if j != i), key=lambda j: math.hypot(P[i][0] - P[j][0], (P[i][1] - P[j][1]) * math.cos(math.radians(P[i][0])))) for i in P}
    faults = {}
    for (s, h), d in W.items():
        n = [W[j, h] for j in near[s] if (j, h) in W][:2]
        if d >= 100 and n and d > 5 * max(n):
            faults[s, h] = d
    for k in faults:
        del W[k]
    print(len(faults), 'station hours left out as faults:', {s: sum(k[0] == s for k in faults) for s in P})
    return W


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cc, T = sys.argv[1], {}
    for (s, h), d in swings(cc, sys.argv[2:]).items():
        t = T.setdefault((s, int(h[5:7]), int(h[11:13])), [0, 0, 0])
        t[0] += 1; t[1] += d >= 100; t[2] += d >= 300
    with open(f'{H}/{cc}/hours.csv', 'w', newline='') as o:
        w = csv.writer(o); w.writerow(['station', 'month', 'hour_utc', 'hours', 'active', 'strong'])
        w.writerows([*k, *v] for k, v in sorted(T.items()))
    print(cc, sum(v[0] for v in T.values()), 'station hours')
