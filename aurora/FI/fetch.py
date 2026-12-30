"""Finland: the magnetic field at the Finnish Meteorological Institute's stations. Open data, no key, CC BY 4.0.

usage: python3 fetch.py 2024-05-10 2024-05-12 field.csv        (first day, day after the last, UTC)

Aurora comes with electric currents about 100 km up, and a magnetometer on the ground feels them, through cloud and by day.
It does not see light. Columns: time_utc,lat,lon,north_nt (the north part of the field, X, nanotesla), one value every
10 minutes, each the average of one minute. The service also has every minute; that is ten times the data.
It asks for a week at a time, compressed, and never for more than two weeks at once. Standard library only."""
import csv, datetime as D, gzip, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
URL = ('https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id=fmi::observations::magnetometer::simple'
       '&parameters=MAGNX_PT1M_AVG&timestep=%d&starttime=%sZ&endtime=%sZ')
ROW = re.compile(r'<gml:pos>([\d.]+) ([\d.]+)\s*</gml:pos>.*?<BsWfs:Time>([^<]+)Z</BsWfs:Time>.*?ParameterValue>([^<]+)<', re.S)


def get(a, b, step=10, tries=4):
    """Rows from a up to, not including, b."""
    u = URL % (step, a.isoformat(), (b - D.timedelta(minutes=step)).isoformat())
    for k in range(tries):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers={'Accept-Encoding': 'gzip', 'User-Agent': 'gamify-earth'}), timeout=120)
            s = r.read()
            s = (gzip.decompress(s) if r.headers.get('Content-Encoding') == 'gzip' else s).decode()
            return [(t, la, lo, v) for la, lo, t, v in ROW.findall(s) if v != 'NaN']
        except Exception as e:
            if k == tries - 1:
                raise
            time.sleep(5 * 2 ** k)


def weeks(a, b):
    while a < b:
        yield a, min(b, a + D.timedelta(days=7))
        a += D.timedelta(days=7)


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    a, b = (D.datetime.fromisoformat(x) for x in sys.argv[1:3])
    with open(sys.argv[3], 'w', newline='') as o, ThreadPoolExecutor(2) as pool:
        w = csv.writer(o); w.writerow(['time_utc', 'lat', 'lon', 'north_nt']); n = 0
        for rows in pool.map(lambda p: get(*p), weeks(a, b)):
            w.writerows(sorted(rows)); n += len(rows)
    print(n, 'values')
