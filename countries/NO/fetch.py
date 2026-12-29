"""Norway: MET Norway (Meteorologisk institutt), Frost API, open data. Needs a free client ID.
usage: python3 fetch.py 2025-05-01 2025-10-01 strokes.csv      (end date not included; .csv.gz also works; data starts in 2001)
Get an ID at https://frost.met.no/auth/requestCredentials.html and put it in the environment variable FROST_CLIENT_ID,
or in the file ~/.config/frost-client-id. Never commit it. The client secret is not needed.
Asks for 5 days at a time, 2 requests at once, only inside AREA: Norway and a margin of about 20 km or more."""
import base64, datetime as D, gzip, os, sys, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
U = 'https://frost.met.no/lightning/v0.ualf?'
AREA = 'POLYGON((4 57.7,8 57.6,11.9 58.6,13.1 60.2,13.6 61.3,13 63.2,14.9 63.8,15.3 65.7,17 66.6,18.9 67.7,20.8 68,25.8 68.2,28.5 68.5,31.8 68.8,31.8 71.5,18 71.5,11.5 68.6,9.5 65,4 62.6,4 57.7))'


def key():
    k = os.environ.get('FROST_CLIENT_ID')
    if not k:
        k = open(os.path.expanduser('~/.config/frost-client-id')).read()
    return 'Basic ' + base64.b64encode((k.strip() + ':').encode()).decode()


def get(a, b, area=AREA):
    """All strokes from a up to, not including, b, as lists of UALF fields."""
    q = {'referencetime': f'{a}T00:00:00Z/{b}T00:00:00Z'}
    if area:
        q['geometry'] = area
    r = urllib.request.Request(U + urllib.parse.urlencode(q), headers={'Authorization': key()})
    for k in range(6):
        try:
            s = urllib.request.urlopen(r, timeout=180).read().decode()
            break
        except urllib.error.HTTPError as e:
            if e.code in (404, 412):   # Frost's way of saying "nothing found"
                return []
            if e.code not in (429, 500, 502, 503, 504) or k == 5:
                raise
        except OSError:
            if k == 5:
                raise
        time.sleep(5 * (k + 1))
    return [f for f in (l.split() for l in s.splitlines()) if len(f) > 21 and str(a) <= '-'.join(f[1:4]) < str(b)]


def row(f):
    """UALF: 2-8 time, 9 lat, 10 lon, 11 peak current in kA, 16 half the long axis of the error ellipse in km, 22 cloud flag."""
    return f'{f[1]}-{f[2]}-{f[3]}T{f[4]}:{f[5]}:{f[6]}Z,{f[8]},{f[9]},{"cloud" if f[21] == "1" else "ground"},{f[10]},{f[15]}\n'


if __name__ == '__main__':
    a, end = (D.date.fromisoformat(x) for x in sys.argv[1:3])
    parts = []
    while a < end:
        parts.append((a, min(a + D.timedelta(days=5), end))); a = parts[-1][1]
    n = 0
    out = sys.argv[3]
    with ThreadPoolExecutor(2) as X, (gzip.open if out.endswith('.gz') else open)(out, 'wt') as o:
        o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
        for F in X.map(lambda p: get(*p), parts):
            o.writelines(map(row, F)); n += len(F)
    print('strokes', n)
