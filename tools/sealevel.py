"""Sea level: check every contribution in sealevel/, and rebuild docs/sealevel.js and the score in README.md.
Standard library only. usage: python3 tools/sealevel.py          (exit code 1 if something needs fixing)"""
import os
from layer import finish, need, read, rows, score


def drawn(name, d, c):
    N, H, A = {}, {}, rows(d + '/stations.csv'); K = {s['id'] for s in A}; need(len(K) == len(A), f'{name}/stations.csv: the same id twice'); num = lambda v: float(v) if v else None
    for r in rows(d + '/normals.csv'):
        k, m, lo, hi = int(r['month']), *(round(float(r[q])) for q in ('middle', 'low_tenth', 'high_tenth')); need(1 <= k <= 12 and lo <= m <= hi, f'{name}/normals.csv: impossible row {r}'); N.setdefault(r['station'], [None] * 12)[k - 1] = [m, lo, hi]
    if os.path.exists(d + '/history.csv'):
        for r in rows(d + '/history.csv'): H.setdefault(r['station'], []).append([int(r['year']), round(float(r['cm']))])
    need(set(N) <= K and set(H) <= K, f'{name}: a station that is not in stations.csv'); c['st'] = []
    for s in A:
        need(-90 <= float(s['lat']) <= 90 and -180 <= float(s['lon']) <= 180, f'{name}/stations.csv: impossible place {s}'); need(-1500 < float(s['lowest']) < float(s['highest']) < 2000, f'{name}/stations.csv: is this in centimetres? {s}')
        q = dict(i=s['id'], n=s['name'], y=float(s['lat']), x=float(s['lon']), f=s['first_hour'][:4], l=s['last_hour'][:10], u=round(float(s['usual'])), t=[round(float(s['highest'])), s['highest_time'][:10], round(float(s['lowest'])), s['lowest_time'][:10]])
        for k, v in (('r', num(s.get('rate_mm'))), ('r3', num(s.get('rate_30_mm'))), ('g', num(s.get('ground_mm')))):
            if v is not None: q[k] = v
        if None not in N.get(s['id'], [None]): q['m'] = N[s['id']]
        if s['id'] in H: q['h'] = H[s['id']]
        c['st'].append(q)


P = {}
C = read('sealevel', drawn)
score('sealevel', C, P)
finish('sealevel', 'SEALEVEL', C, P, 'sea level')
