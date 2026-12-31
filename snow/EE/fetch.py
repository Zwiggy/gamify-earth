"""Estonia's daily snow depth from the Keskkonnaagentuur (Estonian Environment Agency) open
climate data, CC BY 4.0, no key. Element DSND, lumikatte paksus: snow depth in centimetres
at 06:00 UTC, one row per station and day. Station places come from the same service.
usage: python3 snow/EE/fetch.py DAYS.csv     standard library only
Writes id,name,lat,lon,day,snow_cm. A missing depth is empty, never zero. Exact duplicate
rows from the service are kept here and dealt with in clean.py, so the fetch stays faithful."""
import csv, json, sys, time, urllib.request

BASE = 'https://keskkonnaandmed.envir.ee/'
PAGE = 20000


def get(path):
    for attempt in range(4):
        try:
            req = urllib.request.Request(BASE + path, headers={'Accept': 'application/json'})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)
        except Exception:
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))


def main():
    meta = get('f_kliima_jaam_vaatlus?element_kood=eq.DSND&limit=10000')
    place = {}
    for r in meta:  # a station can have several observation periods; the place is the same
        place[r['jaam_kood']] = (r['jaam_nimi'], r['laiuskraad'], r['pikkuskraad'])
    rows, offset = [], 0
    while True:
        page = get('f_kliima_paev?element_kood=eq.DSND'
                   '&select=jaam_kood,jaam_nimi,aasta,kuu,paev,vaartus'
                   f'&order=aasta.asc,kuu.asc,paev.asc,jaam_kood.asc&limit={PAGE}&offset={offset}')
        rows += page
        print(offset + len(page), 'rows', flush=True)
        if len(page) < PAGE:
            break
        offset += PAGE
    with open(sys.argv[1], 'w', newline='', encoding='utf-8') as o:
        w = csv.writer(o, lineterminator='\n')
        w.writerow('id,name,lat,lon,day,snow_cm'.split(','))
        for r in rows:
            name, lat, lon = place.get(r['jaam_kood'], (r['jaam_nimi'], '', ''))
            w.writerow([r['jaam_kood'], name, lat, lon,
                        f"{r['aasta']:04d}-{r['kuu']:02d}-{r['paev']:02d}",
                        '' if r['vaartus'] is None else f"{r['vaartus']:.0f}"])
    print(len(rows), 'rows,', len({r['jaam_kood'] for r in rows}), 'stations,',
          min(r['aasta'] for r in rows), 'to', max(r['aasta'] for r in rows))


if __name__ == '__main__':
    main()
