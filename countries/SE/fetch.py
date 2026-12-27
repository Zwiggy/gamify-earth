"""Sweden: SMHI, open data, no key.
usage: python3 fetch.py 2025-05-01 2025-10-01 strokes.csv      (end date not included; data starts in 2012)
One file per day. SMHI asks people not to download the same data again and again: keep what you fetch."""
import csv, datetime as D, io, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
U = 'https://opendata-download-lightning.smhi.se/api/version/latest/year/{0.year}/month/{0.month}/day/{0.day}/data.csv'


def get(d):
    for k in range(4):
        try:
            s = urllib.request.urlopen(U.format(d), timeout=60).read().decode()
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return d, None
            if k == 3:
                raise
        except OSError:
            if k == 3:
                raise
        time.sleep(3 * (k + 1))
    return d, [(f"{int(r['year'])}-{int(r['month']):02}-{int(r['day']):02}T{int(r['hours']):02}:{int(r['minutes']):02}:{int(r['seconds']):02}Z",
                r['lat'], r['lon'], 'cloud' if r['cloudIndicator'] == '1' else 'ground', r['peakCurrent'], r['semiMajorAxis'])
               for r in csv.DictReader(io.StringIO(s), delimiter=';')]


if __name__ == '__main__':
    a, end = (D.date.fromisoformat(x) for x in sys.argv[1:3])
    days = [a + D.timedelta(days=i) for i in range((end - a).days)]
    n, none = 0, []
    with ThreadPoolExecutor(3) as X, open(sys.argv[3], 'w') as o:
        o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
        for d, rows in X.map(get, days):
            if rows is None:
                none.append(str(d)); continue
            for r in rows:
                o.write(','.join(r) + '\n'); n += 1
    print('strokes', n, '| days with no file:', len(none), none[:10])
