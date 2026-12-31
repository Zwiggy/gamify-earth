"""Iceland's volcanoes, eruptions, alerts and earthquakes from the Icelandic Meteorological Office (api.vedur.is, CC BY 4.0, no key).
usage: python3 volcanoes/IS/fetch.py volcanoes DIR             volcanoes.json, eruptions.json, vona.json (aviation notices), vals.json (alert levels)
       python3 volcanoes/IS/fetch.py quakes DIR [FROM TO]      one csv a month, 1991 to now (about 1.3 million quakes, some minutes)
Standard library only, 3 requests at a time. Months already in DIR are not fetched again, except the current one.
The quakes come from the older system "sil", because the newer one, "seiscomp", begins only in 2015."""
import datetime as D, json, os, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
B = 'https://api.vedur.is/'


def get(path, **q):
    u = B + path + ('?' + urllib.parse.urlencode(q) if q else '')
    for k in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'gamify-earth'}), timeout=90).read()
        except Exception as e: err = e; time.sleep(2 ** k)
    raise RuntimeError(f'{u}: {err}')


def month(a):
    d, y, m = a; f = f'{d}/quakes-{y}-{m:02d}.csv'; now = D.datetime.now(D.timezone.utc)
    if os.path.exists(f) and (y, m) != (now.year, now.month): return 0
    e = D.datetime(y + m // 12, m % 12 + 1, 1) if (y, m) != (now.year, now.month) else now; t = lambda x: x.strftime('%Y-%m-%dT%H:%M:%S')
    b = get('quakes/events', start_time=t(D.datetime(y, m, 7 if (y, m) == (1991, 1) else 1)), end_time=t(e), format='csv', system='sil'); open(f + '.part', 'wb').write(b); os.replace(f + '.part', f); return b.count(b'\n')


if __name__ == '__main__':
    what, d = sys.argv[1:3]; os.makedirs(d, exist_ok=True)
    if what == 'volcanoes':
        for n, p in (('volcanoes', 'volcanoes/volcanoes'), ('eruptions', 'epos/volcano/general-information/list-of-eruptions'), ('vona', 'volcanoes/vona'), ('vals', 'volcanoes/vals')): b = get(p); json.loads(b); open(f'{d}/{n}.json', 'wb').write(b); print(n, len(b), 'bytes')
    else:
        now = D.date.today(); a, b = (int(v) for v in sys.argv[3:5]) if len(sys.argv) > 4 else (1991, now.year)
        with ThreadPoolExecutor(3) as X: print(sum(X.map(month, [(d, y, m) for y in range(a, b + 1) for m in range(1, 13) if (y, m) <= (now.year, now.month)])), 'rows')
