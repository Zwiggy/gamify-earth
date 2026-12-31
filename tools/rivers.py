"""Rivers and lake levels: check every contribution in rivers/ and levels/, and rebuild docs/rivers.js and the score in README.md.
Standard library only. usage: python3 tools/rivers.py          (exit code 1 if something needs fixing)"""
import os
from layer import finish, need, read, rows, score


def num(v): v = float(v); return int(v) if v == int(v) else v


def drawn(name, d, c):
    c['st'] = []; c['n'] = 0
    places(name, d, c)
    for sub, mark in (('brooks', 'b'), ('rivers', 'r')):      # optional: small brooks in rivers/XX/brooks, river heights in levels/XX/rivers
        if os.path.exists(f'{d}/{sub}/stations.csv'): places(f'{name}/{sub}', f'{d}/{sub}', c, mark)
    if os.path.exists(d + '/years.csv'): c['yr'] = [[int(r['year']), float(r['value'])] for r in rows(d + '/years.csv')]      # optional: each year against the average one


def places(name, d, c, mark=''):
    flow, N, S = name.startswith('rivers'), {}, rows(d + '/stations.csv')
    for r in rows(d + '/normals.csv'):
        k, m, lo, hi = int(r['stretch']), float(r['middle']), float(r['low_tenth']), float(r['high_tenth'])
        need(1 <= k <= 36 and lo <= m <= hi, f'{name}/normals.csv: impossible row {r}')
        N.setdefault(r['station'], [0] * 36)[k - 1] = [num(m), num(lo), num(hi)]
    if flow: need(all(float(r['highest']) < 400000 for r in S), f'{name}/stations.csv: more water than any river has carried')
    c['n'] += len(S)
    for r in S:                                 # the map shows the places with a usual year; the rest are in stations.csv
        if r['id'] not in N: continue
        s = dict(i=r['id'], n=r['name'], y=float(r['lat']), x=float(r['lon']), f=r['first_day'][:4], l=r['last_day'][:4], a=num(r['average']), h=[num(r['highest']), r['highest_day']], o=[num(r['lowest']), r['lowest_day']], m=N[r['id']])
        for k, q in (('w', 'water'), ('b', 'basin'), ('g', 'regulated')):
            if r.get(q): s[k] = r[q]
        if mark and not (mark == 'r' and r.get('water')): s['t'] = mark      # a height with a lake's name is drawn as a lake
        c['st'].append(s)


P = {}
C, L = read('rivers', drawn), read('levels', drawn)
score('rivers', C, P)
score('levels', L, P)
finish('rivers', 'RIVERS', C, P, 'rivers and lake levels', dict(levels=L))
