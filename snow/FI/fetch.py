"""Finland's snow walks (water in the snow, mm) from the Finnish Environment Institute's hydrology service (CC BY 4.0, no key).
usage: python3 snow/FI/fetch.py WALKS.csv     standard library only
The daily snow depths come with the rain: run rain/FI/fetch.py DAYS.csv, column snow_cm (-1 means no snow, 0 means less than half a centimetre or patches)."""
import csv, importlib.util, os, sys
from concurrent.futures import ThreadPoolExecutor
_s = importlib.util.spec_from_file_location('lakes', os.path.dirname(os.path.abspath(__file__)) + '/../../lakes/FI/fetch.py'); L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)

if __name__ == '__main__':
    with ThreadPoolExecutor(2) as X: P, R = X.map(lambda a: L.get(a[0], **a[1]), [('Paikka', dict(filter='Suure_Id eq 8')), ('LumiPiste', dict(orderby='Paikka_Id,Aika'))])
    at = {p['Paikka_Id']: p for p in P}
    with open(sys.argv[1], 'w', newline='', encoding='utf-8') as o:
        w = csv.writer(o, lineterminator='\n'); w.writerow('id,name,lat,lon,day,water_mm'.split(','))
        for r in R: p = at[r['Paikka_Id']]; w.writerow([p['Paikka_Id'], L.tidy(p['Nimi']), L.dms(p['KoordLat']), L.dms(p['KoordLong']), r['Aika'][:10], r['Arvo']])
    print(len(P), 'places,', len(R), 'walks')
