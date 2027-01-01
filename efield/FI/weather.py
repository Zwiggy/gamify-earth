"""Hourly weather at Sodankylä (Tähtelä, station 101932) for the same days, from the Finnish Meteorological Institute's open data (CC BY 4.0).
usage: python3 efield/FI/weather.py OUT.csv"""
import csv, datetime as D, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
WHAT = ['ws_10min', 'n_man', 'r_1h', 'vis', 't2m', 'snow_aws']
URL = ('https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id=fmi::observations::weather::simple'
       '&fmisid=101932&starttime={}T00:00:00Z&endtime={}T23:00:00Z&timestep=60&parameters=' + ','.join(WHAT))


def week(a):
    for n in range(5):
        try:
            with urllib.request.urlopen(URL.format(a, a + D.timedelta(6)), timeout=60) as r:
                x = r.read().decode()
            return re.findall(r'<BsWfs:Time>([^<]+)</BsWfs:Time>\s*<BsWfs:ParameterName>([^<]+)</BsWfs:ParameterName>\s*<BsWfs:ParameterValue>([^<]+)<', x)
        except OSError:
            time.sleep(3 * (n + 1))
    raise SystemExit(f'no answer for the week of {a}')


first, last = D.date(2017, 6, 1), D.date(2021, 5, 31)
T = {}
with ThreadPoolExecutor(4) as p:
    for L in p.map(week, [first + D.timedelta(i) for i in range(0, (last - first).days + 1, 7)]):
        for t, k, v in L: T.setdefault(t, {})[k] = v
with open(sys.argv[1], 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['time', *WHAT]); w.writerows([t, *(T[t].get(k, '') for k in WHAT)] for t in sorted(T))
print(len(T), 'hours')
