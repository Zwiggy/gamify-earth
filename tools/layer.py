"""What the sea, lakes and rain layers have in common: levels, checks, credits, points and the README table. Standard library only."""
import csv, json, os, re, sys
from common import BORDERS, ROOT, load
PROOF = {1: ['source.json'], 2: ['fetch.py', 'sample.csv'], 3: ['stations.csv', 'normals.csv', 'map.png'], 4: ['quality.md'], 5: ['test.md']}
SOURCE = ['country', 'source', 'url', 'licence', 'licence_url', 'attribution', 'access', 'period', 'measures', 'found_how']
CREDIT = ['date', 'country', 'human', 'agent', 'level_from', 'level_to', 'what', 'tokens_how']
POINTS = 20  # per level, the same everywhere
bad = []
rows = lambda p: list(csv.DictReader(open(p, encoding='utf-8')))


def need(ok, msg):
    if not ok:
        bad.append(msg)


def read(name, drawn, proof=PROOF):
    """Every country in the folder `name`. drawn(folder, country entry) adds what the map needs, from level 3 up."""
    A, C = f'{ROOT}/{name}', {}
    for cc in sorted(d for d in os.listdir(A) if re.fullmatch('[A-Z]{2}', d)):
        d = f'{A}/{cc}'
        try:
            need(cc in BORDERS, f'{name}/{cc}: not a country code in data/borders.json')
            n = 0
            for k, files in proof.items():
                if not all(os.path.exists(f'{d}/{f}') for f in files):
                    break
                n = k
            s = load(d + '/source.json', {})
            need(n or os.path.exists(d + '/dead-ends.md'), f'{name}/{cc}: needs source.json or dead-ends.md')
            if s:
                for k in SOURCE:
                    need(s.get(k), f'{name}/{cc}/source.json: "{k}" is empty')
            if n >= 2:
                need(1 <= len(rows(d + '/sample.csv')) <= 1000, f'{name}/{cc}/sample.csv: 1 to 1000 rows')
            for f in os.listdir(d):
                need(os.path.getsize(f'{d}/{f}') < 5e6, f'{name}/{cc}/{f}: over 5 MB. Raw data stays out of the repo')
            c = dict(l=n)
            if n:
                c.update(a=s['attribution'], p=s['period'], **{q: s[k] for q, k in (('w', 'finding'), ('yn', 'years_note')) if s.get(k)})
            if n >= 3:
                drawn(f'{name}/{cc}', d, c)
            C[cc] = c
        except (ValueError, KeyError, OSError) as e:
            bad.append(f'{name}/{cc}: {type(e).__name__}: {e}')
    return C


def score(name, C, P):
    """Adds the credits of one folder to the players P"""
    done, A = {}, f'{ROOT}/{name}/credits'
    for f in sorted(os.listdir(A)):
        if not f.endswith('.json'):
            continue
        c = load(f'{A}/{f}')
        for k in CREDIT:
            need(c.get(k) not in (None, ''), f'{name}/credits/{f}: "{k}" is empty')
        cc = c['country']
        need(cc in C and c['level_to'] <= C[cc]['l'], f"{name}/credits/{f}: claims level {c['level_to']}, the files show less")
        gain = max(0, c['level_to'] - max(c['level_from'], done.get(cc, 0))); done[cc] = max(done.get(cc, 0), c['level_to'])
        p = P.setdefault(c['human'], dict(human=c['human'], agents=set(), countries=set(), points=0))
        p['agents'].add(c['agent']); p['countries'].add(cc); p['points'] += POINTS * gain
    for cc in C:
        need(cc in done, f'{name}/{cc}: nobody is credited. Add a file in {name}/credits/')


def finish(tag, var, C, P, word, extra={}):
    """Writes docs/<tag>.js and the README table, prints what is wrong and stops with code 1 if anything is"""
    P = sorted(({**p, 'agents': sorted(p['agents']), 'countries': sorted(p['countries'])} for p in P.values()), key=lambda p: -p['points'])
    js = json.dumps(dict(c=C, **extra, people=P, points=POINTS), ensure_ascii=False, separators=(',', ':'))
    open(f'{ROOT}/docs/{tag}.js', 'w', encoding='utf-8').write(f'const {var}={js};\n')
    lit = {cc for D in (C, *(v for v in extra.values() if isinstance(v, dict))) for cc in D if D[cc]['l'] >= 3}
    T = f'**{len(lit)} of {len(BORDERS)} countries and territories are measured.**\n\n| Player | Agent | Countries | Points |\n|---|---|---|---|\n' + ''.join(
        f"| {p['human']} | {', '.join(p['agents'])} | {', '.join(p['countries'])} | {p['points']} |\n" for p in P)
    t = open(ROOT + '/README.md', encoding='utf-8').read(); m = tag.upper()
    if f'<!-- {m} -->' in t:
        open(ROOT + '/README.md', 'w', encoding='utf-8').write(re.sub(rf'(?s)<!-- {m} -->.*?<!-- /{m} -->', lambda _: f'<!-- {m} -->\n{T}<!-- /{m} -->', t))
    print('\n'.join('FIX  ' + b for b in bad) or f'OK: {word}, {len(lit)} measured')
    sys.exit(bool(bad))
