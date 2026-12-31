"""Temperatures of the top metre of Finland's lakes, sampled by hand from boats and through ice: VESLA, Finnish Environment Institute (Syke) and the ELY Centres, CC BY 4.0, no key.
usage: python3 lakes/FI/fetch_samples.py SAMPLES.csv     standard library only; at most 3 requests at a time. Shares its download code with sea/FI/fetch_samples.py"""
import csv, datetime as D, os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../sea/FI'))
from fetch_samples import pages
KIND = 'YmpTyyppi_Id ge 10 and YmpTyyppi_Id le 11'                                  # 10 lake, 11 pond (under one hectare)


def span(ab):
    p = 'VedenlNayte/Naytteenotto/'
    f = f"(Maaritys_Id eq 383 or Maaritys_Id eq 4484) and {p}Paikka/YmpTyyppi_Id ge 10 and {p}Paikka/YmpTyyppi_Id le 11 and {p}Aika ge datetime'{ab[0]}T00:00:00' and {p}Aika lt datetime'{ab[1]}T00:00:00' and VedenlNayte/SyvyysYla le 1M"
    r = pages('VedenlTulos', filter=f, expand='VedenlNayte/Naytteenotto', select='Arvo,Lippu_Id,VedenlNayte/SyvyysYla,VedenlNayte/Naytteenotto/Paikka_Id,VedenlNayte/Naytteenotto/Aika', orderby='VedenlNayte_Id,Maaritys_Id'); print(ab[0][:7], len(r), flush=True)
    return [(v['VedenlNayte']['Naytteenotto']['Paikka_Id'], v['VedenlNayte']['Naytteenotto']['Aika'][:16], v['VedenlNayte']['SyvyysYla'], v['Arvo'], v['Lippu_Id'] or '') for v in r]


if __name__ == '__main__':
    P = {p['Paikka_Id']: p for p in pages('Paikka', filter=KIND, select='Paikka_Id,Nimi,KoordErLat,KoordErLong,YmpTyyppi_Id,Ulkomailla,Syvyys', orderby='Paikka_Id')}; print(len(P), 'places', flush=True)
    y = D.date.today().year; J = [('1900-01-01', '1962-01-01')] + [(f'{a}-{m:02d}-01', f'{a}-{m + 6:02d}-01' if m < 7 else f'{a + 1}-01-01') for a in range(1962, y + 1) for m in (1, 7)]
    with ThreadPoolExecutor(3) as X: R = sorted({r for q in X.map(span, J) for r in q})
    with open(sys.argv[1], 'w', newline='', encoding='utf-8') as o:
        w = csv.writer(o, lineterminator='\n'); w.writerow('place,name,lat,lon,kind,abroad,time,depth_m,temp_c,flag'.split(','))
        for i, t, d, v, f in R: p = P.get(i); p and w.writerow([i, p['Nimi'], p['KoordErLat'], p['KoordErLong'], p['YmpTyyppi_Id'], p['Ulkomailla'] or '', t, d, v, f])
    print(len(R), 'samples')
