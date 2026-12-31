"""Finland's lake ice from the Finnish Environment Institute's hydrology service (CC BY 4.0, no key).
usage: python3 ice/FI/fetch.py ICE.csv     standard library only
One row per place, day and kind: out (the ice is gone from sight, code b4), frozen (everything in sight frozen for the winter, x7),
cm (thickness from a drilled hole), snow (snow on the ice, cm), weak (ice in sight, too weak to walk on and measure; written down since 2018)."""
import csv, importlib.util, os, sys
from concurrent.futures import ThreadPoolExecutor
_s = importlib.util.spec_from_file_location('lakes', os.path.dirname(os.path.abspath(__file__)) + '/../../lakes/FI/fetch.py'); L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)
KIND = {28: 'out', 30: 'frozen', 41: 'cm', 37: 'snow', 43: 'weak'}

if __name__ == '__main__':
    with ThreadPoolExecutor(3) as X: P, D, T = X.map(lambda a: L.get(a[0], **a[1]), [('Paikka', dict(filter='Suure_Id eq 9 or Suure_Id eq 10')), ('JaatJaanlahto', dict(orderby='Paikka_Id,Arvo')), ('Jaanpaksuus', dict(orderby='Paikka_Id,Aika'))])
    at = {p['Paikka_Id']: p for p in P}; n = 0
    with open(sys.argv[1], 'w', newline='', encoding='utf-8') as o:
        w = csv.writer(o, lineterminator='\n'); w.writerow('id,name,lat,lon,water,day,kind,value'.split(','))
        for r in [(x['Paikka_Id'], x['Arvo'], x['Lippu_id'], '') for x in D] + [(x['Paikka_Id'], x['Aika'], x['Lippu_Id'], x['Arvo']) for x in T]:
            if r[2] in KIND: p = at[r[0]]; w.writerow([r[0], L.tidy(p['Nimi']), L.dms(p['KoordLat']), L.dms(p['KoordLong']), p['JarviNimi'] or '', r[1][:10], KIND[r[2]], r[3]]); n += 1
    print(len(P), 'places,', len(D), 'dates and', len(T), 'thickness rows read,', n, 'written')
