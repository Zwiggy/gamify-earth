"""Snow and ice: check every contribution in snow/ and ice/, and rebuild docs/snow.js and the score in README.md.
Standard library only. usage: python3 tools/snow.py          (exit code 1 if something needs fixing)"""
import os
from layer import finish, need, read, rows, score


def usual(name, d, cols, top):
    """The usual, lowest and highest tenth in 36 stretches of the year, in whole cm. 0 stands for [0, 0, 0]"""
    N = {}
    for r in rows(d + '/normals.csv'):
        k, (m, lo, hi) = int(r['stretch']), (float(r[c]) for c in cols)
        need(1 <= k <= 36 and 0 <= lo <= hi <= top and 0 <= m <= top, f'{name}/normals.csv: impossible row {r}')
        N.setdefault(r['station'], [None] * 36)[k - 1] = [round(m), round(lo), round(hi)] if m or hi else 0
    return N


def base(r): return dict(i=r['id'], n=r['name'], y=float(r['lat']), x=float(r['lon']), f=r['first_day'][:4], l=r['last_day'][:4])


def snow(name, d, c):
    N, S = usual(name, d, ('depth_cm', 'low_tenth_cm', 'high_tenth_cm'), 1500), rows(d + '/stations.csv')
    need(all(0 <= float(r['deepest_cm']) < 1500 for r in S), f'{name}/stations.csv: more snow than has ever been measured')
    c['n'] = len(S); c['st'] = [dict(base(r), r=[int(r['deepest_cm']), r['deepest_day']], m=N[r['id']]) for r in S if r['id'] in N]
    if S: t = max(S, key=lambda r: float(r['deepest_cm'])); c['top'] = [t['name'], int(t['deepest_cm']), t['deepest_day']]
    if os.path.exists(d + '/squares.csv'):      # optional: usual depth in the middle of March, squares of 0.1 degree of latitude by 0.2 of longitude
        c['sq'] = [v for r in rows(d + '/squares.csv') for v in (round(10 * float(r['lon_west'])), round(10 * float(r['lat_south'])), int(r['march_cm']))]
    if os.path.exists(d + '/years.csv'): c['yr'] = [[int(r['year']), float(r['march_cm'])] for r in rows(d + '/years.csv')]


def ice(name, d, c):
    N, S = usual(name, d, ('ice_cm', 'thin_tenth_cm', 'thick_tenth_cm'), 600), rows(d + '/stations.csv'); c['n'] = len(S); c['st'] = []
    for r in S:
        s = base(r)
        for k, q in (('z', 'usual_freezing'), ('o', 'usual_iceout'), ('e', 'earliest_iceout'), ('a', 'latest_iceout')):
            if r[q]: s[k] = r[q]
        if s.get('e'): s['k'] = int(r['iceout_years'])
        if r['thickest_cm']: need(0 < float(r['thickest_cm']) < 600, f'{name}/stations.csv: impossible ice {r}'); s['t'] = [int(r['thickest_cm']), r['thickest_day']]
        if r['id'] in N: s['m'] = N[r['id']]
        c['st'].append(s)
    if os.path.exists(d + '/years.csv'): c['yr'] = [[int(r['year']), float(r['iceout_days'])] for r in rows(d + '/years.csv')]
    if os.path.exists(d + '/longest.csv'): L = rows(d + '/longest.csv'); c['lg'] = [L[0]['place'], [[int(r['year']), int(r['iceout_day'])] for r in L]]      # optional: the oldest record, day of the year (1 January is 0)


P = {}
C, I = read('snow', snow), read('ice', ice)
score('snow', C, P)
score('ice', I, P)
finish('snow', 'SNOW', C, P, 'snow and ice', dict(ice=I))
