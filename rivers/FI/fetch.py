"""Finland's river flow or lake level from the Finnish Environment Institute's hydrology service (CC BY 4.0, no key).
usage: python3 rivers/FI/fetch.py flow FLOW.csv [PART PARTS]     every place, m3/s, daily, from 1847
       python3 rivers/FI/fetch.py level LEVEL.csv [PART PARTS]   lakes with at least 20 years between the first and the last day, cm
Standard library only; 3 requests at a time. One row per place and day: id,day,value,flag (the service's own mark, see quality.md).
Also writes OUT.csv.places.json: names, positions, lakes, river basins and owners. PART PARTS: fetch only every PARTSth place, to split the work."""
import csv, datetime, importlib.util, json, os, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
_s = importlib.util.spec_from_file_location('lakes', os.path.dirname(os.path.abspath(__file__)) + '/../../lakes/FI/fetch.py'); L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)
KIND = {'flow': (2, 'Virtaama'), 'level': (1, 'Vedenkorkeus')}


def end(table, i, o):
    """The first or the last day of a place"""
    u = L.B + table + '?' + urllib.parse.urlencode({'$filter': f'Paikka_Id eq {i}', '$orderby': 'Aika' + o, '$top': 1, '$select': 'Aika'})
    for k in range(6):
        try: v = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={'Accept': 'application/json'}), timeout=60).read())['value']; return v and v[0]['Aika'][:10]
        except Exception as e: err = e; time.sleep(2 * 2 ** k)
    raise RuntimeError(f'{u}: {err}')


def place(a):
    kind, p = a; t, i = KIND[kind][1], p['Paikka_Id']
    if kind == 'level':
        x, y = end(t, i, ''), end(t, i, ' desc')
        if not x or (datetime.date.fromisoformat(y) - datetime.date.fromisoformat(x)).days < 7300: return i, None
    return i, [(i, r['Aika'][:10], r['Arvo'], r['Lippu_id'] or '') for r in L.get(t, filter=f'Paikka_Id eq {i}', orderby='Aika', select='Aika,Arvo,Lippu_id')]


if __name__ == '__main__':
    kind, out = sys.argv[1:3]; k, m = map(int, sys.argv[3:5]) if len(sys.argv) > 4 else (0, 1)
    P = [p for p in L.get('Paikka', filter=f'Suure_Id eq {KIND[kind][0]}', orderby='Paikka_Id') if kind == 'flow' or p['JarviNimi']][k::m]; n = 0; used = set()
    with open(out, 'w', newline='', encoding='utf-8') as o, ThreadPoolExecutor(3) as X:
        w = csv.writer(o, lineterminator='\n'); w.writerow('id,day,value,flag'.split(','))
        for i, R in X.map(place, [(kind, p) for p in P]):
            if R: w.writerows(R); n += len(R); used.add(i)
    json.dump([p for p in P if p['Paikka_Id'] in used], open(out + '.places.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(P), 'places,', len(used), 'used,', n, 'days')
