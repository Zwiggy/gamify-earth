"""Finland's daily rain and snowfall, melted, from the Finnish Meteorological Institute (CC BY 4.0, no key), from 1844.
usage: python3 rain/FI/fetch.py RAW.csv [FIRST_YEAR]     standard library only; at most 4 requests at a time, as the service asks for care
A day runs from 8 in the morning to 8 the next (06 UTC). The service writes -1 for a dry day and 0 for a trace too small to measure (under 0.1 mm)."""
import csv, datetime as D, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
U = 'https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id=fmi::observations::weather::daily::multipointcoverage&bbox=19,59,32,71&parameters=rrday,tday,snow&starttime=%sT00:00:00Z&endtime=%sT00:00:00Z'


def get(job):
    for k in range(7):
        try: t = urllib.request.urlopen(U % job, timeout=120).read().decode(); break
        except Exception as e:
            if k == 6: raise RuntimeError(f'{job}: {e}')
            time.sleep(3 * 2 ** k)
    if '<gmlcov:positions>' not in t: return [], 0
    cut = lambda a, b: [r.split() for r in t[t.index('>', t.index(a)) + 1:t.index(b)].strip().split('\n')]
    pos, val = cut('<gmlcov:positions>', '</gmlcov:positions>'), cut('doubleOrNilReasonTupleList>', '</gml:doubleOrNilReasonTupleList>'); assert len(pos) == len(val), job
    pts, same = {}, 0
    for m in re.finditer(r'<gml:Point gml:id="point-(\d+)".*?<gml:name>([^<]*)</gml:name>\s*<gml:pos>\s*([\d.-]+)\s+([\d.-]+)', t, re.S):
        k = (float(m[3]), float(m[4])); same += k in pts and pts[k][0] != m[1]; pts[k] = (m[1], m[2])
    out = []
    for p, v in zip(pos, val):
        v = ['' if q == 'NaN' else q for q in v]
        if any(v): out.append((*pts[(float(p[0]), float(p[1]))], p[0], p[1], D.datetime.fromtimestamp(int(p[2]), D.timezone.utc).strftime('%Y-%m-%d'), *v))
    return out, same


if __name__ == '__main__':
    y0 = int(sys.argv[2]) if len(sys.argv) > 2 else 1844; end = D.date.today() - D.timedelta(1); a = D.date(y0, 1, 1); J = []
    while a <= end: b = min(a + D.timedelta(364 if a.year < 1900 else 91 if a.year < 1959 else 30), end); J.append((a, b)); a = b + D.timedelta(1)
    with open(sys.argv[1], 'w', newline='', encoding='utf-8') as o, ThreadPoolExecutor(4) as X:
        w = csv.writer(o, lineterminator='\n'); w.writerow('id,name,lat,lon,day,rain_mm,mean_c,snow_cm'.split(',')); n = s = 0
        for L, k in X.map(get, J): w.writerows(sorted(L, key=lambda r: (r[0], r[4]))); n += len(L); s += k
    print(len(J), 'requests,', n, 'station days,', s, 'pairs of stations at the same coordinates')
