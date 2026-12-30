"""Estonia's coastal sea temperatures from Keskkonnaagentuur (Environment Agency), CC BY 4.0, no key.
usage: python3 sea/EE/fetch.py DAYS.csv [FIRST_YEAR]   standard library only; at most 4 requests at a time.
Hourly WT avg at the 15 coastal stations (jaam_taisnimi like *ranniku*), averaged to one row per station and day:
id,name,lat,lon,day,mean_c,hours. The series starts 2012-01-01."""
import csv, json, sys, time, urllib.request, collections
from concurrent.futures import ThreadPoolExecutor
BASE = 'https://keskkonnaandmed.envir.ee/f_hydroseire?'
def month(job):
    y, m = job; y2, m2 = (y + 1, 1) if m == 12 else (y, m + 1)
    q = (f'select=jaam_kood,jaam_nimi,jaam_laiuskraad,jaam_pikkuskraad,timeline_ts_utc,vaartus'
         f'&aegrida_nimi=eq.WT%20avg&jaam_taisnimi=like.*ranniku*'
         f'&timeline_ts_utc=gte.{y}-{m:02d}-01T00:00:00&timeline_ts_utc=lt.{y2}-{m2:02d}-01T00:00:00&order=timeline_ts_utc.asc')
    for k in range(4):
        try:
            req = urllib.request.Request(BASE + q, headers={'User-Agent': 'gamify-earth fetch'})
            with urllib.request.urlopen(req, timeout=180) as r: return json.load(r)
        except Exception as e:
            if k == 3: raise RuntimeError(f'{y}-{m}: {e}')
            time.sleep(5 * (k + 1))
if __name__ == '__main__':
    import datetime as D
    first = int(sys.argv[2]) if len(sys.argv) > 2 else 2012
    today = D.date.today(); jobs = [(y, m) for y in range(first, today.year + 1) for m in range(1, 13) if (y, m) <= (today.year, today.month)]
    agg = collections.defaultdict(list); meta = {}
    with ThreadPoolExecutor(4) as X:
        for d in X.map(month, jobs):
            for x in d:
                if x['vaartus'] is None: continue
                meta[x['jaam_kood']] = (x['jaam_nimi'], x['jaam_laiuskraad'], x['jaam_pikkuskraad'])
                agg[(x['jaam_kood'], x['timeline_ts_utc'][:10])].append(float(x['vaartus']))
    with open(sys.argv[1], 'w', newline='', encoding='utf-8') as o:
        w = csv.writer(o, lineterminator='\n'); w.writerow('id,name,lat,lon,day,mean_c,hours'.split(','))
        for (code, day), vals in sorted(agg.items()):
            name, lat, lon = meta[code]; w.writerow([code, name, lat, lon, day, round(sum(vals) / len(vals), 3), len(vals)])
    print(len(jobs), 'requests,', len(meta), 'stations,', len(agg), 'station days')
