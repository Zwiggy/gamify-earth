"""Groundwater: check every contribution in groundwater/, and rebuild docs/groundwater.js and the score in README.md.
Standard library only. usage: python3 tools/groundwater.py          (exit code 1 if something needs fixing)"""
import os
from layer import finish, need, read, rows, score


def drawn(name, d, c):
    N, H = {}, {}
    for r in rows(d + '/normals.csv'):
        k, m, lo, hi = int(r['month']), *(float(r[q]) for q in ('middle', 'low_tenth', 'high_tenth')); need(1 <= k <= 12 and lo <= m <= hi, f'{name}/normals.csv: impossible row {r}'); N.setdefault(r['station'], [0] * 12)[k - 1] = [round(m), round(lo), round(hi)]
    if os.path.exists(d + '/history.csv'):
        for r in rows(d + '/history.csv'): H.setdefault(r['station'], []).append([int(r['year']), round(float(r['cm']))])
    S = rows(d + '/stations.csv'); K = {s['id'] for s in S}; need(len(K) == len(S), f'{name}/stations.csv: the same id twice'); need(set(N) <= K, f'{name}/normals.csv: a station that is not in stations.csv'); c['n'] = len(S); c['st'] = []
    for s in S:
        need(-90 <= float(s['lat']) <= 90 and -180 <= float(s['lon']) <= 180, f'{name}/stations.csv: impossible place {s}'); q = dict(i=s['id'], n=s['name'], y=float(s['lat']), x=float(s['lon']), w=int(s['wells']), f=s['first_day'][:4], l=s['last_day'])
        if s.get('body'): q['b'] = s['body']
        if s['id'] in N: q.update(m=N[s['id']], u=int(s['wells_used']), h=H.get(s['id'], []), t=[int(s['now_year']), int(s['now_month']), round(float(s['now_cm']))])
        c['st'].append(q)
    if os.path.exists(d + '/years.csv'): c['yr'] = [[int(r['year']), float(r['value'])] for r in rows(d + '/years.csv')]


P = {}
C = read('groundwater', drawn)
score('groundwater', C, P)
finish('groundwater', 'GROUND', C, P, 'groundwater')
