"""Finland's radiation readings, two kinds. No key. Standard library only.
usage: python3 radiation/FI/fetch.py official FOLDER        hourly dose rates of the Radiation and Nuclear Safety Authority's stations since 2010 (CC BY 4.0), one file a week. Can be stopped and started again. About an hour
       python3 radiation/FI/fetch.py volunteers OUT.csv     Safecast's readings in a box around Finland (CC0). Downloads 1.9 GB and keeps only the box
At most 4 requests at a time to the Finnish Meteorological Institute, which passes the official readings on."""
import csv, datetime as D, gzip, io, os, re, sys, tarfile, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
U = 'https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id=stuk::observations::external-radiation::multipointcoverage&timestep=60&starttime=%sT00:00:00Z&endtime=%sT23:00:00Z'


def week(job):
    a, f = job; b = a + D.timedelta(6)
    if os.path.exists(f): return 0
    for k in range(6):
        try:
            q = urllib.request.Request(U % (a, b), headers={'Accept-Encoding': 'gzip'}); r = urllib.request.urlopen(q, timeout=180); t = r.read(); t = (gzip.decompress(t) if r.headers.get('Content-Encoding') == 'gzip' else t).decode(); break
        except Exception as e:
            if k == 5: print('FAILED', a, e, flush=True); return 0
            time.sleep(3 * 2 ** k)
    out = []
    if '<gmlcov:positions>' in t:
        cut = lambda p, q: [r.split() for r in t[t.index('>', t.index(p)) + 1:t.index(q)].strip().split('\n')]
        pos, val = cut('<gmlcov:positions>', '</gmlcov:positions>'), cut('doubleOrNilReasonTupleList>', '</gml:doubleOrNilReasonTupleList>'); assert len(pos) == len(val), a
        at = {}
        for m in re.finditer(r'<gml:Point gml:id="point-(\d+)".*?<gml:name>([^<]*)</gml:name>\s*<gml:pos>\s*([\d.-]+)\s+([\d.-]+)', t, re.S): at.setdefault((float(m[3]), float(m[4])), (m[1], m[2]))
        out = [(*at[(float(p[0]), float(p[1]))], p[0], p[1], p[2], v[0]) for p, v in zip(pos, val) if v[0] != 'NaN']
    with gzip.open(f + '.part', 'wt', newline='', encoding='utf-8') as o: w = csv.writer(o, lineterminator='\n'); w.writerow('id,name,lat,lon,unix,usv_h'.split(',')); w.writerows(out)
    os.replace(f + '.part', f); return len(out)


if __name__ == '__main__':
    kind, to = sys.argv[1:3]
    if kind == 'official':
        os.makedirs(to, exist_ok=True); a, J = D.date(2010, 1, 1), []
        while a + D.timedelta(6) < D.date.today(): J.append((a, f'{to}/{a}.csv.gz')); a += D.timedelta(7)
        with ThreadPoolExecutor(4) as X: n = sum(X.map(week, J))
        print(len(J), 'weeks,', sum(os.path.exists(f) for _, f in J), 'on disk,', n, 'new readings')
    else:
        with urllib.request.urlopen('https://api.safecast.org/system/mclean.tar.gz') as r, tarfile.open(fileobj=r, mode='r|gz') as z, open(to, 'w', newline='', encoding='utf-8') as o:
            w = csv.writer(o, lineterminator='\n')
            for m in z:
                for i, q in enumerate(csv.reader(io.TextIOWrapper(z.extractfile(m), encoding='utf-8', errors='replace'))):
                    if i == 0 or (59.5 <= float(q[3]) <= 70.2 and 19 <= float(q[4]) <= 31.7): w.writerow(q)
