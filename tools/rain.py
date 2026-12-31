"""Rain: check every contribution in rain/ and rebuild docs/rain.js and the score in README.md.
Standard library only. usage: python3 tools/rain.py          (exit code 1 if something needs fixing)"""
import os
from layer import finish, need, read, rows, score


def drawn(name, d, c):
    N = {}
    for r in rows(d + '/normals.csv'):
        m, mm, w, lo, hi = int(r['month']), float(r['rain_mm']), float(r['wet_days']), float(r['driest_mm']), float(r['wettest_mm'])
        need(1 <= m <= 12 and 0 <= lo <= mm + .06 and mm <= hi + .06 and hi < 15000 and 0 <= w <= 31, f'{name}/normals.csv: impossible row {r}')
        N.setdefault(r['station'], [None] * 12)[m - 1] = [mm, w, lo, hi]
    S = rows(d + '/stations.csv')
    need(all(0 <= float(r['wettest_mm']) < 1900 for r in S), f'{name}/stations.csv: more rain in a day than has ever been measured')
    c['n'] = len(S)
    c['st'] = [dict(i=r['id'], n=r['name'], y=float(r['lat']), x=float(r['lon']), f=r['first_day'][:4], l=r['last_day'][:4], r=[float(r['wettest_mm']), r['wettest_day']], m=N[r['id']]) for r in S if r['id'] in N]
    if S:                                       # the wettest day of all, for the card
        t = max(S, key=lambda r: float(r['wettest_mm'])); c['top'] = [t['name'], float(t['wettest_mm']), t['wettest_day']]
    if os.path.exists(d + '/squares.csv'):      # optional: a usual year in squares of 0.1 degree of latitude by 0.2 of longitude
        c['sq'] = [v for r in rows(d + '/squares.csv') for v in (round(10 * float(r['lon_west'])), round(10 * float(r['lat_south'])), int(r['year_mm']))]
    if os.path.exists(d + '/years.csv'):        # optional: each summer against the average one, in percent
        c['yr'] = [[int(r['year']), float(r['summer_percent'])] for r in rows(d + '/years.csv')]


P = {}
C = read('rain', drawn)
score('rain', C, P)
finish('rain', 'RAIN', C, P, 'rain')
