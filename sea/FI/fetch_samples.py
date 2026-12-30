"""Temperatures of the top metre of the sea, sampled from boats and ice since the 1960s: VESLA, Finnish Environment Institute (Syke) and the ELY Centres, CC BY 4.0, no key.
usage: python3 sea/FI/fetch_samples.py SAMPLES.csv     standard library only; at most 3 requests at a time"""
import csv, json, sys, time, urllib.parse, urllib.request, datetime as D
from concurrent.futures import ThreadPoolExecutor
V = 'https://rajapinnat.ymparisto.fi/api/vesla/2.0/odata/'


def pages(table, **k):
    u = V + table + '?' + urllib.parse.urlencode({'$' + a: b for a, b in k.items()}, quote_via=urllib.parse.quote); out = []
    while u:
        for i in range(6):
            try: r = json.loads(urllib.request.urlopen(urllib.request.Request(u.replace(' ', '%20'), headers={'Accept': 'application/json'}), timeout=100).read()); break
            except Exception as e:
                if i == 5 or getattr(e, 'code', 0) == 400: raise RuntimeError(f"{table}: {e} {getattr(e, 'read', lambda: b'')().decode()[:400]}")
                time.sleep(3 * 2 ** i)
        out += r['value']; u = r.get('odata.nextLink')
    return out


def span(ab):
    """Surface samples taken from day a to before day b, at Finnish coast and open sea places."""
    p = 'VedenlNayte/Naytteenotto/'
    f = f"(Maaritys_Id eq 383 or Maaritys_Id eq 4484) and {p}Paikka/YmpTyyppi_Id ge 31 and {p}Paikka/YmpTyyppi_Id le 33 and {p}Aika ge datetime'{ab[0]}T00:00:00' and {p}Aika lt datetime'{ab[1]}T00:00:00' and VedenlNayte/SyvyysYla le 1M"
    r = pages('VedenlTulos', filter=f, expand='VedenlNayte/Naytteenotto', select='Arvo,Lippu_Id,VedenlNayte/SyvyysYla,VedenlNayte/Naytteenotto/Paikka_Id,VedenlNayte/Naytteenotto/Aika', orderby='VedenlNayte_Id,Maaritys_Id')
    return [(v['VedenlNayte']['Naytteenotto']['Paikka_Id'], v['VedenlNayte']['Naytteenotto']['Aika'][:16], v['VedenlNayte']['SyvyysYla'], v['Arvo'], v['Lippu_Id'] or '') for v in r]


if __name__ == '__main__':
    P = {p['Paikka_Id']: p for p in pages('Paikka', filter='YmpTyyppi_Id ge 31 and YmpTyyppi_Id le 33', select='Paikka_Id,Nimi,KoordErLat,KoordErLong,YmpTyyppi_Id,Ulkomailla,Syvyys', orderby='Paikka_Id')}; print(len(P), 'places', flush=True)
    y = D.date.today().year; J = [('1900-01-01', '1962-01-01')] + [(f'{a}-01-01', f'{a + 1}-01-01') for a in range(1962, y + 1)]
    with ThreadPoolExecutor(3) as X: R = sorted({r for q in X.map(span, J) for r in q})
    with open(sys.argv[1], 'w', newline='', encoding='utf-8') as o:
        w = csv.writer(o, lineterminator='\n'); w.writerow('place,name,lat,lon,kind,abroad,time,depth_m,temp_c,flag'.split(','))
        for i, t, d, v, f in R: p = P.get(i); p and w.writerow([i, p['Nimi'], p['KoordErLat'], p['KoordErLong'], p['YmpTyyppi_Id'], p['Ulkomailla'] or '', t, d, v, f])
    print(len(R), 'samples')
