"""Finland's daily sea temperatures from the Finnish Meteorological Institute (CC BY 4.0, no key): tide stations on the coast and buoys at sea.
usage: python3 sea/FI/fetch.py RAW.csv [FIRST_YEAR]     standard library only; at most 4 requests at a time, as the service asks for care"""
import csv, datetime as D, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
U = 'https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id=fmi::observations::%s::daily::multipointcoverage&starttime=%sT00:00:00Z&endtime=%sT00:00:00Z'


def get(job):
    kind, a, b = job
    for k in range(6):
        try: t = urllib.request.urlopen(U % (kind, a, b), timeout=90).read().decode(); break
        except Exception as e:
            if k == 5: raise RuntimeError(f'{job}: {e}')
            time.sleep(3 * 2 ** k)
    if '<gmlcov:positions>' not in t: return []
    pos = [r.split() for r in re.search(r'<gmlcov:positions>(.*?)</gmlcov:positions>', t, re.S)[1].strip().split('\n')]; val = [r.split() for r in re.search(r'TupleList>(.*?)</gml:doubleOrNilReasonTupleList', t, re.S)[1].strip().split('\n')]
    names = re.findall(r'<swe:field name="([^"]+)"', t); assert len(pos) == len(val), job
    where = {}                                                                    # position -> id and name
    for m in re.finditer(r'<target:Location .*?</target:Location>', t, re.S):
        i = re.search(r'fmisid">(\d+)<', m[0]) or re.search(r'<gml:identifier[^>]*>(\d+)<', m[0]); n = re.search(r'<gml:name codeSpace="[^"]*locationcode/name">([^<]+)<', m[0]); where[re.search(r'gml:id="([^"]+)"', m[0])[1]] = (i[1], n[1] if n else '')
    pts = {}
    for m in re.finditer(r'<gml:Point gml:id="([^"]+)".*?<gml:name>([^<]*)</gml:name>\s*<gml:pos>\s*([\d.-]+)\s+([\d.-]+)', t, re.S): pts[(float(m[3]), float(m[4]))] = m[2]
    by = {n: i for i, n in where.values()}; out = []
    for p, v in zip(pos, val):
        r = dict(zip(names, v)); n = pts.get((float(p[0]), float(p[1])), ''); g = lambda q: '' if r.get(q, 'NaN') == 'NaN' else r[q]
        if g('TW_P1D_AVG') or g('TW_P1D_MIN'): out.append([kind, by.get(n, ''), n, p[0], p[1], D.datetime.fromtimestamp(int(p[2]), D.timezone.utc).strftime('%Y-%m-%d'), g('TW_P1D_AVG'), g('TW_P1D_MIN'), g('TW_P1D_MAX')])
    return out


if __name__ == '__main__':
    a = D.date(int(sys.argv[2]) if len(sys.argv) > 2 else 2004, 1, 2); end = D.date.today() - D.timedelta(1); J = []
    while a <= end: b = min(a + D.timedelta(30), end); J += [('mareograph', a, b), ('wave', a, b)]; a = b + D.timedelta(1)
    with ThreadPoolExecutor(4) as X: R = sorted({tuple(r) for q in X.map(get, J) for r in q})
    with open(sys.argv[1], 'w', newline='', encoding='utf-8') as o: w = csv.writer(o, lineterminator='\n'); w.writerow('kind,id,name,lat,lon,day,mean_c,lowest_c,highest_c'.split(',')); w.writerows(R)
    print(len(J), 'requests,', len(R), 'station days')
