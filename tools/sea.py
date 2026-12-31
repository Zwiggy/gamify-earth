"""Water temperature: check every contribution in sea/ and lakes/, and rebuild docs/sea.js and the score in README.md.
Standard library only. usage: python3 tools/sea.py          (exit code 1 if something needs fixing)"""
import os
from layer import finish, need, read, rows, score


def drawn(name, d, c):
    S = {r['id']: dict(i=r['id'], n=r['name'], y=float(r['lat']), x=float(r['lon']), f=r['first_day'][:4], l=r['last_day'][:4], m=[None] * 36) for r in rows(d + '/stations.csv')}
    for r in rows(d + '/normals.csv'):
        k, m, lo, hi = int(r['stretch']), float(r['mean_c']), float(r['cold_tenth_c']), float(r['warm_tenth_c'])
        need(1 <= k <= 36 and -2 <= lo <= hi <= 40 and -2 <= m <= 40, f'{name}/normals.csv: impossible row {r}')
        S[r['station']]['m'][k - 1] = [m, lo, hi]
    c['st'] = sorted(S.values(), key=lambda v: -v['y'])
    if os.path.exists(d + '/squares.csv'):      # optional: a usual August in squares of 0.1 degree
        c['sq'] = [v for r in rows(d + '/squares.csv') for v in (round(10 * float(r['lon_west'])), round(10 * float(r['lat_south'])), float(r['august_c']))]
    if os.path.exists(d + '/years.csv'):        # optional: each August against the average one
        c['yr'] = [[int(r['year']), float(r['august_c'])] for r in rows(d + '/years.csv')]


P = {}
C, L = read('sea', drawn), read('lakes', drawn)
score('sea', C, P)
score('lakes', L, P)
finish('sea', 'SEA', C, P, 'water temperature', dict(lakes=L))
