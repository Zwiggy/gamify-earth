"""Estonia: Finnish Meteorological Institute (FMI), open data, no key. Its network sees across the Gulf of Finland.
usage: python3 fetch.py 2025-05-01 2025-10-01 strokes.csv      (end date not included; data starts in 1998)
Four requests at a time at most: more gives HTTP 429. After an error it waits 20 seconds, then longer."""
import datetime as D, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
U = ('https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id='
     'fmi::observations::lightning::multipointcoverage&starttime={}Z&endtime={}Z&bbox=21.5,57.4,28.4,59.9')


def get(w):
    u = U.format(w[0].isoformat(), (w[1] - D.timedelta(seconds=1)).isoformat())
    for k in range(6):
        try:
            s = urllib.request.urlopen(u, timeout=60).read().decode()
            break
        except OSError:
            if k == 5:
                raise
            time.sleep(20 * (k + 1))
    p = re.search(r'<gmlcov:positions>(.*?)</', s, re.S)
    v = re.search(r'doubleOrNilReasonTupleList>(.*?)</', s, re.S)
    if not p:
        return []
    P = [x.split() for x in p.group(1).split('\n') if x.strip()]
    V = [x.split() for x in v.group(1).split('\n') if x.strip()]
    assert len(P) == len(V)
    # place, time | multiplicity, peak current kA, cloud indicator, error ellipse km
    return [(D.datetime.fromtimestamp(int(t), D.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), la, lo,
             'cloud' if float(z[2]) else 'ground', z[1], z[3]) for (la, lo, t), z in zip(P, V)]


if __name__ == '__main__':
    a, end = (D.datetime.fromisoformat(x) for x in sys.argv[1:3])
    W = []
    while a < end:
        b = min(a + D.timedelta(days=5), end); W.append((a, b)); a = b
    n = 0
    with ThreadPoolExecutor(4) as X, open(sys.argv[3], 'w') as o:
        o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
        for rows in X.map(get, W):
            for r in rows:
                o.write(','.join(r) + '\n'); n += 1
    print('strokes', n)
