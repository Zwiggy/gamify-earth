"""Finland's groundwater levels from Pisara, the open service of the Finnish Environment Institute (CC BY 4.0, no key).
usage: python3 groundwater/FI/fetch.py FOLDER     about 100 MB in 10 minutes. Standard library only; 2 requests at a time
Writes FOLDER/stations.json, positions.json, wells.json and levels/WELL.csv (time, level in metres above sea level, height system, mark).
Run it again after a stop, and it carries on with the wells that are missing. For newer readings, use a new folder."""
import csv, json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
API = 'https://api.ymparisto.fi/pisara/avoin/'; S = API + 'app/1/groundwater/search/'


def ask(u, body=None):
    for k in range(4):
        try:
            q = urllib.request.Request(u, data=json.dumps(body).encode() if body is not None else None, headers={'Content-Type': 'application/json', 'User-Agent': 'gamify-earth'})
            return json.load(urllib.request.urlopen(q, timeout=90))
        except Exception as e: err = e; time.sleep(3 * (k + 1))
    raise err


def keep(f, make):
    if not os.path.exists(f): v = make(); json.dump(v, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
    return json.load(open(f, encoding='utf-8'))


def table(d): return d['payload'][0]['values']


def wells(st):
    W = {}
    for i in range(0, len(st), 16):      # one answer holds at most 5,000 wells
        for w in table(ask(S + 'groundwatersitesform', {'seurantaAsema': [s['id'] for s in st[i:i + 16]], 'selectedColumns': ['sitePovetId', 'siteName', 'siteType', 'levelMax', 'countAbbrW', 'municipal'], 'loadAll': False, 'useLinqSearch': False})): W[w['id']] = w
    return W


def one(D, i):
    f = f'{D}/levels/{i}.csv'
    if os.path.exists(f): return 0
    v = table(ask(f'{S}groundwatersite/{i}/waterlevel'))
    with open(f + '.part', 'w', newline='', encoding='utf-8') as h: w = csv.writer(h, lineterminator='\n'); w.writerow(['time', 'level', 'datum', 'flag']); w.writerows([x['date'], x['waterlevel'], x['korkeustaso'], x['flag']] for x in v)
    os.replace(f + '.part', f); time.sleep(.1); return len(v)


if __name__ == '__main__':
    D = sys.argv[1]; os.makedirs(D + '/levels', exist_ok=True)
    st = [s for s in table(keep(D + '/stations.json', lambda: ask(S + 'monitoringstationsform', {}))) if s['korkeusCount']]
    keep(D + '/positions.json', lambda: ask(API + 'ogc/v1/collections/groundwater/monitoringstations/items', {'ids': ','.join(s['code'] for s in st)}))
    todo = [i for i, w in keep(D + '/wells.json', lambda: wells(st)).items() if w['countAbbrW']]; n = 0
    with ThreadPoolExecutor(2) as X:
        for f in as_completed([X.submit(one, D, i) for i in todo]): n += f.result()
    print(len(st), 'stations,', len(todo), 'wells,', n, 'readings fetched now')
