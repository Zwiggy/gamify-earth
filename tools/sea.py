"""The sea temperature layer: check every contribution in sea/ and rebuild docs/sea.js and the sea score in README.md.
Standard library only. usage: python3 tools/sea.py          (exit code 1 if something needs fixing)"""
import csv, json, os, re, sys
from common import BORDERS, LEVELS, ROOT, load
A = ROOT + '/sea'
PROOF = {1: ['source.json'], 2: ['fetch.py', 'sample.csv'], 3: ['stations.csv', 'normals.csv', 'map.png'], 4: ['quality.md'], 5: ['test.md']}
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


rows = lambda p: list(csv.DictReader(open(p, encoding='utf-8')))
C, P = {}, {}
for cc in sorted(d for d in os.listdir(A) if re.fullmatch('[A-Z]{2}', d)):
    try:
        need(cc in BORDERS, f'sea/{cc}: not a country code in data/borders.json')
        n, s = level(cc), load(f'{A}/{cc}/source.json', {})
        need(n or os.path.exists(f'{A}/{cc}/dead-ends.md'), f'sea/{cc}: needs source.json or dead-ends.md')
        if s:
            for k in SOURCE:
                need(s.get(k), f'sea/{cc}/source.json: "{k}" is empty')
        c = dict(l=n)
        if n:
            c.update(a=s['attribution'], p=s['period'], **({'w': s['finding']} if s.get('finding') else {}))
        if n >= 3:
            S = {r['id']: dict(i=r['id'], n=r['name'], y=float(r['lat']), x=float(r['lon']), f=r['first_day'][:4], l=r['last_day'][:4], m=[None] * 36) for r in rows(f'{A}/{cc}/stations.csv')}
            for r in rows(f'{A}/{cc}/normals.csv'):
                k, m, lo, hi = int(r['stretch']), float(r['mean_c']), float(r['cold_tenth_c']), float(r['warm_tenth_c'])
                need(1 <= k <= 36 and -2 <= lo <= hi <= 40 and -2 <= m <= 40, f'sea/{cc}/normals.csv: impossible row {r}')
                S[r['station']]['m'][k - 1] = [m, lo, hi]
            c['st'] = sorted(S.values(), key=lambda v: -v['y'])
            if os.path.exists(f'{A}/{cc}/squares.csv'):      # optional: a usual August in squares of 0.1 degree
                c['sq'] = [v for r in rows(f'{A}/{cc}/squares.csv') for v in (round(10 * float(r['lon_west'])), round(10 * float(r['lat_south'])), float(r['august_c']))]
            if os.path.exists(f'{A}/{cc}/years.csv'):        # optional: each August against the average one
                c['yr'] = [[int(r['year']), float(r['august_c'])] for r in rows(f'{A}/{cc}/years.csv')]
        C[cc] = c
    except (ValueError, KeyError, OSError) as e:
        bad.append(f'sea/{cc}: {type(e).__name__}: {e}')
done = {}
for f in sorted(os.listdir(A + '/credits')):
    if f.endswith('.json'):
        c = load(f'{A}/credits/{f}')
        for k in CREDIT:
            need(c.get(k) not in (None, ''), f'sea/credits/{f}: "{k}" is empty')
        cc = c['country']
        need(cc in C and c['level_to'] <= C[cc]['l'], f"sea/credits/{f}: claims level {c['level_to']}, the files show less")
        gain = max(0, c['level_to'] - max(c['level_from'], done.get(cc, 0))); done[cc] = max(done.get(cc, 0), c['level_to'])
        p = P.setdefault(c['human'], dict(human=c['human'], agents=set(), countries=set(), points=0))
        p['agents'].add(c['agent']); p['countries'].add(cc); p['points'] += POINTS * gain
for cc in C:
    need(cc in done, f'sea/{cc}: nobody is credited. Add a file in sea/credits/')
P = sorted(({**p, 'agents': sorted(p['agents']), 'countries': sorted(p['countries'])} for p in P.values()), key=lambda p: -p['points'])
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
open(ROOT + '/docs/sea.js', 'w', encoding='utf-8').write(f'const SEA={js(dict(c=C, people=P, points=POINTS))};\n')
lit = [cc for cc in C if C[cc]['l'] >= 3]
T = f'**{len(lit)} of {len(BORDERS)} countries and territories are measured.**\n\n| Player | Agent | Countries | Points |\n|---|---|---|---|\n' + ''.join(
    f"| {p['human']} | {', '.join(p['agents'])} | {', '.join(p['countries'])} | {p['points']} |\n" for p in P)
t = open(ROOT + '/README.md', encoding='utf-8').read()
if '<!-- SEA -->' in t:
    open(ROOT + '/README.md', 'w', encoding='utf-8').write(re.sub(r'(?s)<!-- SEA -->.*?<!-- /SEA -->', lambda _: f'<!-- SEA -->\n{T}<!-- /SEA -->', t))
print('\n'.join('FIX  ' + b for b in bad) or f'OK: sea, {len(lit)} measured')
sys.exit(bool(bad))
