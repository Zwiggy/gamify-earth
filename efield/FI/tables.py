"""Makes stations.csv, normals.csv, hours.csv, storm.csv, sample.csv and result.json here.
usage: tables.py FOLDER ground-all.npy OUT          OUT is the folder where the tests left their answers"""
import csv, json, pathlib, sys
import numpy as np, pandas as pd
from common import LAT, LON, carnegie, minutes, quiet, strokes
H = pathlib.Path(__file__).parent; s = minutes(sys.argv[1]); q = quiet(s).dropna(); O = pathlib.Path(sys.argv[3])


def save(name, head, L):
    with open(H / name, 'w', newline='') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(L)


days = s.dropna().index.normalize().unique()
save('stations.csv', ['id', 'name', 'lat', 'lon', 'height_m', 'first_day', 'last_day', 'days', 'minutes', 'quiet_hours', 'usual', 'lowest', 'highest'],
     [['SOD', 'Sodankylä', LAT, LON, 3, days[0].date(), days[-1].date(), len(days), int(s.count()), len(q), round(float(q.median()), 1), round(float(s.min())), round(float(s.max()))]])
save('normals.csv', ['station', 'month', 'years', 'middle', 'low_tenth', 'high_tenth'], [['SOD', m, g.index.year.nunique(), *(round(float(x), 1) for x in g.quantile([.5, .1, .9]))] for m, g in q.groupby(q.index.month)])
R = json.load(open(O / 'rhythm.json'))
save('hours.csv', ['station', 'hour_utc', 'polar_night', 'ships_winter', 'whole_year', 'ships_year'], [['SOD', h, R['main']['curve'][h], R['main']['ships'][h], R['year_all']['curve'][h], R['year_all']['ships'][h]] for h in range(24)])
# the storm day: most strokes within 10 km, among the days measured almost whole
a = int(s.index[0].timestamp()); T, D = strokes(sys.argv[2], a, a + 60 * len(s)); near = pd.Series(1, index=pd.to_datetime(T[D < 10], unit='s')); n = near.groupby(near.index.normalize()).sum().sort_values(ascending=False)
day = next(d for d in n.index if s[str(d.date())].count() > 1400); x = s[str(day.date())]; g = x.resample('5min'); hit = near[str(day.date())].resample('5min').sum().reindex(g.min().index, fill_value=0)
save('storm.csv', ['station', 'time_utc', 'lowest', 'highest', 'strokes_10km'], [['SOD', t.strftime('%Y-%m-%dT%H:%M'), round(float(lo)), round(float(hi)), int(k)] for t, lo, hi, k in zip(g.min().index, g.min(), g.max(), hit) if lo == lo])
save('sample.csv', ['time_utc', 'volts_per_metre'], [[t.strftime('%Y-%m-%dT%H:%M'), round(float(v), 1)] for t, v in x.iloc[::2].dropna().items()])
json.dump({k: json.load(open(O / f'{k}.json')) for k in ('rhythm', 'world', 'world-check', 'storms')}, open(H / 'result.json', 'w'), indent=1)
print(open(H / 'stations.csv').read(), open(H / 'normals.csv').read(), 'storm day', day.date(), int(n[day]), 'strokes', round(x.min()), round(x.max()), 'quiet hours', len(q), 'of', int((s.resample('h').count() >= 50).sum()))
hot = (s.abs() > 500); print('minutes over 500 V/m by month', hot.groupby(s.index.month).mean().mul(100).round(2).to_dict())
