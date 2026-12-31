"""Finland's river flow or lake level from the Finnish Environment Institute's hydrology service (CC BY 4.0, no key).
usage: python3 rivers/FI/fetch.py flow FLOW.csv [PART PARTS]     every place, m3/s, daily, from 1847
       python3 rivers/FI/fetch.py level LEVEL.csv [PART PARTS]   lakes with at least 20 years between the first and the last day, cm
       python3 rivers/FI/fetch.py height HEIGHT.csv [PART PARTS] water level at every place that is not on a lake, cm, from 1868
       python3 rivers/FI/fetch.py brook BROOK.csv [PART PARTS]   small brooks, litres a second from each square kilometre of land, from 1931
Standard library only; 2 requests at a time. One row per place and day: id,day,value,flag (the service's own mark, see quality.md).
Also writes OUT.csv.places.json: names, positions, lakes, river basins and owners. PART PARTS: fetch only every PARTSth place, to split the work.
Run it again after a stop, and it carries on with the places that are missing."""
import csv, datetime, http.client, importlib.util, json, os, sys, threading, time, urllib.parse
from concurrent.futures import ThreadPoolExecutor
_s = importlib.util.spec_from_file_location('lakes', os.path.dirname(os.path.abspath(__file__)) + '/../../lakes/FI/fetch.py'); L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)
KIND = {'flow': (2, 'Virtaama'), 'level': (1, 'Vedenkorkeus'), 'height': (1, 'Vedenkorkeus'), 'brook': (3, 'Valuma')}; T = threading.local(); HOST, PATH = L.B.split('//')[1].split('/', 1)


def ask(table, **q):
    """One page of at most 500 rows. Now and then a connection hangs: give up after 10 seconds and open a new one"""
    u = f'/{PATH}{table}?' + urllib.parse.urlencode({'$' + k: v for k, v in q.items()})
    for k in range(9):
        try:
            if getattr(T, 'c', None) is None: T.c = http.client.HTTPSConnection(HOST, timeout=10)
            T.c.request('GET', u, headers={'Accept': 'application/json'}); r = T.c.getresponse(); b = r.read()
            if r.status != 200: raise RuntimeError(f'HTTP {r.status}')
            return json.loads(b)['value']
        except Exception as e:
            err = e; T.c = None; time.sleep(min(20, .5 * 2 ** k))
    raise RuntimeError(f'{u}: {err}')


def place(a):
    kind, p = a; mark = 'lippu_id' if kind == 'brook' else 'Lippu_id'; t, i = KIND[kind][1], p['Paikka_Id']; f = f'Paikka_Id eq {i}'; R = []
    if kind == 'level':
        x, y = (ask(t, filter=f, orderby='Aika' + o, top=1, select='Aika') for o in ('', ' desc')); day = lambda v: datetime.date.fromisoformat(v[0]['Aika'][:10])
        if not x or (day(y) - day(x)).days < 7300: return i, None
    while True:
        V = ask(t, filter=f, orderby='Aika', select='Aika,Arvo,' + mark, skip=len(R)); R += [(i, r['Aika'][:10], r['Arvo'], r[mark] or '') for r in V]
        if len(V) < 500: return i, R


if __name__ == '__main__':
    kind, out = sys.argv[1:3]; k, m = map(int, sys.argv[3:5]) if len(sys.argv) > 4 else (0, 1); have = []
    P = [p for p in L.get('Paikka', filter=f'Suure_Id eq {KIND[kind][0]}', orderby='Paikka_Id') if kind in ('flow', 'brook') or bool(p['JarviNimi']) == (kind == 'level')][k::m]
    if os.path.exists(out):               # keep the finished places; the last one may have been cut short
        old = [r for r in open(out, encoding='utf-8').read().split('\n')[1:-1]]; last = old[-1].split(',')[0] if old else ''; old = [r for r in old if r.split(',')[0] != last and r.count(',') == 3]; have = list(dict.fromkeys(int(r.split(',')[0]) for r in old))
        open(out, 'w', encoding='utf-8').write('id,day,value,flag\n' + ''.join(r + '\n' for r in old))
    else: open(out, 'w', encoding='utf-8').write('id,day,value,flag\n')
    after = max(have, default=0); used, n = set(have), 0
    with open(out, 'a', newline='', encoding='utf-8') as o, ThreadPoolExecutor(2) as X:
        w = csv.writer(o, lineterminator='\n')
        for i, R in X.map(place, [(kind, p) for p in P if p['Paikka_Id'] > after]):
            if R: w.writerows(R); o.flush(); n += len(R); used.add(i)
    json.dump([p for p in P if p['Paikka_Id'] in used], open(out + '.places.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(P), 'places,', len(used), 'used,', n, 'days fetched now')
