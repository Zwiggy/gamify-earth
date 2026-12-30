"""The aurora layer: check every contribution in aurora/ and rebuild docs/aurora.js and the aurora score in README.md.
Standard library only. usage: python3 tools/aurora.py          (exit code 1 if something needs fixing)"""
import csv, json, os, re, sys
from common import BORDERS, LEVELS, ROOT, load
A = ROOT + '/aurora'
PROOF = {1: ['source.json'], 2: ['fetch.py', 'sample.csv'], 3: ['stations.csv', 'hours.csv', 'map.png'], 4: ['quality.md'], 5: ['test.md']}
SOURCE = ['country', 'source', 'url', 'licence', 'licence_url', 'attribution', 'access', 'period', 'measures', 'found_how']
CREDIT = ['date', 'country', 'human', 'agent', 'level_from', 'level_to', 'what', 'tokens_how']
POINTS = 20  # per level, the same everywhere
bad = []


def need(ok, msg):
    if not ok:
        bad.append(msg)


def level(cc):
    n = 0
    for k, files in PROOF.items():
        if not all(os.path.exists(f'{A}/{cc}/{f}') for f in files):
            break
        n = k
    return n


def inside(lon, lat, rings):
    q = False
    for r in rings:
        j = len(r) - 1
        for i in range(len(r)):
            if (r[i][1] > lat) != (r[j][1] > lat) and lon < (r[j][0] - r[i][0]) * (lat - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]:
                q = not q
            j = i
    return q


rows = lambda p: list(csv.DictReader(open(p, encoding='utf-8')))
C, P = {}, {}
for cc in sorted(d for d in os.listdir(A) if re.fullmatch('[A-Z]{2}', d)):
    try:
        need(cc in BORDERS, f'aurora/{cc}: not a country code in data/borders.json')
        n, s = level(cc), load(f'{A}/{cc}/source.json', {})
        need(n or os.path.exists(f'{A}/{cc}/dead-ends.md'), f'aurora/{cc}: needs source.json or dead-ends.md')
        if s:
            for k in SOURCE:
                need(s.get(k), f'aurora/{cc}/source.json: "{k}" is empty')
        c = dict(l=n)
        if n:
            c.update(a=s['attribution'], p=s['period'])
        if n >= 3:
            S = {r['id']: dict(n=r['name'], y=float(r['lat']), x=float(r['lon'])) for r in rows(f'{A}/{cc}/stations.csv')}
            for v in S.values():
                v.update(t=0, a=0, s=0, h=[[0, 0] for _ in range(24)], m=[[0, 0] for _ in range(12)])
            for r in rows(f'{A}/{cc}/hours.csv'):
                h, a, g = int(r['hours']), int(r['active']), int(r['strong'])
                need(0 <= g <= a <= h, f'aurora/{cc}/hours.csv: impossible counts {r}')
                v = S[r['station']]; v['t'] += h; v['a'] += a; v['s'] += g
                for q in (v['h'][int(r['hour_utc'])], v['m'][int(r['month']) - 1]):
                    q[0] += h; q[1] += a
            for v in S.values():
                need(v['t'] > 0, f"aurora/{cc}: station {v['n']} has no hours")
                for k in 'hm':
                    v[k] = [round(100 * a / h, 1) if h else None for h, a in v[k]]
            c['st'] = sorted(S.values(), key=lambda v: -v['y'])
        C[cc] = c
    except (ValueError, KeyError, OSError) as e:
        bad.append(f'aurora/{cc}: {type(e).__name__}: {e}')
done = {}
for f in sorted(os.listdir(A + '/credits')):
    if f.endswith('.json'):
        c = load(f'{A}/credits/{f}')
        for k in CREDIT:
            need(c.get(k) not in (None, ''), f'aurora/credits/{f}: "{k}" is empty')
        cc = c['country']
        need(cc in C and c['level_to'] <= C[cc]['l'], f"aurora/credits/{f}: claims level {c['level_to']}, the files show less")
        gain = max(0, c['level_to'] - max(c['level_from'], done.get(cc, 0))); done[cc] = max(done.get(cc, 0), c['level_to'])
        p = P.setdefault(c['human'], dict(human=c['human'], agents=set(), countries=set(), points=0))
        p['agents'].add(c['agent']); p['countries'].add(cc); p['points'] += POINTS * gain
for cc in C:
    need(cc in done, f'aurora/{cc}: nobody is credited. Add a file in aurora/credits/')
P = sorted(({**p, 'agents': sorted(p['agents']), 'countries': sorted(p['countries'])} for p in P.values()), key=lambda p: -p['points'])
SEEN, by = [], {}
box = {cc: [(min(p[0] for p in r), min(p[1] for p in r), max(p[0] for p in r), max(p[1] for p in r)) for r in b['rings']] for cc, b in BORDERS.items()}
for r in rows(A + '/sightings.csv'):
    SEEN += [int(r['lon_west']), int(r['lat_south']), int(r['nights'])]
for r in rows(A + '/sightings-by-country.csv'):
    by[r['country']] = [int(r['sightings']), int(r['nights'])]
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
open(ROOT + '/docs/aurora.js', 'w', encoding='utf-8').write(f'const AURORA={js(dict(c=C, seen=SEEN, by=by, people=P, points=POINTS))};\n')
lit = [cc for cc in C if C[cc]['l'] >= 3]
T = f'**{len(lit)} of {len(BORDERS)} countries and territories are measured.**\n\n| Player | Agent | Countries | Points |\n|---|---|---|---|\n' + ''.join(
    f"| {p['human']} | {', '.join(p['agents'])} | {', '.join(p['countries'])} | {p['points']} |\n" for p in P)
t = open(ROOT + '/README.md', encoding='utf-8').read()
if '<!-- AURORA -->' in t:
    open(ROOT + '/README.md', 'w', encoding='utf-8').write(re.sub(r'(?s)<!-- AURORA -->.*?<!-- /AURORA -->', lambda _: f'<!-- AURORA -->\n{T}<!-- /AURORA -->', t))
print('\n'.join('FIX  ' + b for b in bad) or f'OK: aurora, {len(lit)} measured, {len(SEEN) // 3} squares with sightings')
sys.exit(bool(bad))
