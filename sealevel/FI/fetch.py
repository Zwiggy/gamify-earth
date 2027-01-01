"""The height of the sea at Finland's 14 tide gauges, every hour from 1971, from the Finnish Meteorological Institute's open data (CC BY 4.0, no key).
usage: python3 sealevel/FI/fetch.py FOLDER [FIRST_YEAR LAST_YEAR]
Standard library only, at most 4 requests at a time and 500 in five minutes (the institute allows 1,000). One file a year, FOLDER/YEAR.csv: id,name,lat,lon,time (UTC),cm above the height system N2000. Finished years are kept. The service gives at most 7 days at a time."""
import csv, datetime as dt, io, os, re, sys, threading, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
B = 'https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id=fmi::observations::mareograph::multipointcoverage&parameters=WLEVN2K_PT1S_INSTANT&timestep=60'
LOCK, NEXT = threading.Lock(), [0.]


def turn():
    with LOCK: t = NEXT[0] = max(time.time(), NEXT[0] + .6)
    time.sleep(max(0, t - time.time()))


def part(a):
    u = f'{B}&starttime={a[0]:%Y-%m-%dT%H:%M:%SZ}&endtime={a[1]:%Y-%m-%dT%H:%M:%SZ}'
    for k in range(6):
        turn()
        try: t = urllib.request.urlopen(u, timeout=60).read().decode(); break
        except OSError as e:
            err = e
            if getattr(e, 'code', 0) == 400: raise
            time.sleep(60 if getattr(e, 'code', 0) == 429 else 2 ** k)
    else: raise RuntimeError(f'{u}: {err}')
    if '<gmlcov:positions' not in t: return []
    cut = lambda q: [l.split() for l in re.search(rf'<{q}[^>]*>([\s\S]*?)</{q}>', t)[1].strip().split('\n')]
    N = {m[2].strip(): (m[1], n) for m in re.finditer(r'<gml:Point gml:id="point-(\d+)"[\s\S]*?<gml:pos>([^<]*)</gml:pos>', t) for n in [re.search(r'<gml:name>([^<]*)', m[0])[1]]}
    N = {tuple(f'{float(x):.4f}' for x in k.split()): v for k, v in N.items()}; R = []
    for p, v in zip(cut('gmlcov:positions'), cut('gml:doubleOrNilReasonTupleList'), strict=True):
        if v[0] == 'NaN': continue
        k = tuple(f'{float(x):.4f}' for x in p[:2]); i, n = N[k]; R.append((i, n, *k, f'{dt.datetime.fromtimestamp(int(p[2]), dt.timezone.utc):%Y-%m-%dT%H:%M}', round(float(v[0]) / 10, 1)))
    return R


if __name__ == '__main__':
    D = sys.argv[1]; now = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None); a, b = map(int, sys.argv[2:4]) if len(sys.argv) > 3 else (1971, now.year); os.makedirs(D, exist_ok=True)
    with ThreadPoolExecutor(4) as X:
        for y in range(a, b + 1):
            f = f'{D}/{y}.csv'
            if os.path.exists(f) and y < now.year: continue
            s = [dt.datetime(y, 1, 1) + dt.timedelta(days=7 * i) for i in range(53)]; e = dt.datetime(y, 12, 31, 23); J = [(q, min(q + dt.timedelta(days=7, hours=-1), e, now)) for q in s if q <= min(e, now)]
            R = [r for q in X.map(part, J) for r in q]; o = io.StringIO(); w = csv.writer(o, lineterminator='\n'); w.writerow('id name lat lon time cm'.split()); w.writerows(R); open(f, 'w', encoding='utf-8').write(o.getvalue()); print(y, len(R), len({r[0] for r in R}), flush=True)
