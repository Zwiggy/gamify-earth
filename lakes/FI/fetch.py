"""Finland's lake and river surface temperatures from the Finnish Environment Institute's hydrology service (CC BY 4.0, no key).
usage: python3 lakes/FI/fetch.py RAW.csv     standard library only; 4 requests at a time
One row per place and day: a person or a sensor reads the water by the shore, by custom at 8 in the morning. Water id "river" or "lake" comes from the service's own lake number."""
import csv, json, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
B = 'https://rajapinnat.ymparisto.fi/api/Hydrologiarajapinta/1.1/odata/'


def get(table, **q):
    """Every row of a query, following the service's page links"""
    u = B + table + '?' + urllib.parse.urlencode({'$' + k: v for k, v in q.items()}); out = []
    while u:
        for k in range(6):
            try: d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={'Accept': 'application/json'}), timeout=120).read()); break
            except Exception as e:
                if k == 5: raise RuntimeError(f'{u}: {e}')
                time.sleep(2 * 2 ** k)
        out += d['value']; u = d.get('odata.nextLink')
    return out


def dms(s):
    """The service writes 61 degrees 5 minutes 30 seconds as 610530"""
    s = s.strip().zfill(6); return round(int(s[:-4]) + int(s[-4:-2]) / 60 + float(s[-2:]) / 3600, 4)


if __name__ == '__main__':
    P = get('Paikka', filter='Suure_Id eq 11'); json.dump(P, open(sys.argv[1] + '.places.json', 'w'), ensure_ascii=False)
    with ThreadPoolExecutor(4) as X: R = list(X.map(lambda p: get('LampoPintavesi', filter=f"Paikka_Id eq {p['Paikka_Id']}", orderby='Aika'), P))
    n = 0
    with open(sys.argv[1], 'w', newline='', encoding='utf-8') as o:
        w = csv.writer(o, lineterminator='\n'); w.writerow('id,name,lat,lon,day,mean_c,water,basin'.split(','))
        for p, L in zip(P, R):
            for r in L: w.writerow([p['Paikka_Id'], p['Nimi'], dms(p['KoordLat']), dms(p['KoordLong']), r['Aika'][:10], r['Arvo'], p['JarviNimi'] or '', p['PaaVesalNimi']]); n += 1
    print(len(P), 'places,', n, 'readings')
