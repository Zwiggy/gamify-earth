"""Finland's flows or lake levels, joined and cleaned. usage: python3 rivers/FI/clean.py flow|level|height|brook OUT.csv RAW.csv [RAW2.csv ...]     needs pandas
Out go values the service marks as possibly wrong (4) or worked out by a model (101-107, 110, 117), lone days that cannot be right (see lone),
and filled-in values (mark 1) for more than 30 days in a row: over long gaps the service draws a straight line.
Levels: a jump of over 3 m from one reading to the next is a new zero point. Such a stretch is kept apart (column part: 0 is the newest), or left out if it has under 60 days.
The column regulated: rivers, "no" for the 36 places Lintunen and others (2024) chose as unregulated, else empty. Lakes: the year or "yes" if the lake is in regulated.csv, "no" if it is not. Empty if the place has another name than its lake: often a river or a power station. Heights (levels off the lakes) and brooks: always empty.
Heights leave out places by the sea (SEA). Most are on rivers. Where the place carries a lake's name (LAKE), the column water holds it."""
import importlib.util, json, os, re, sys
import pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('lakes', H + '/../../lakes/FI/fetch.py'); L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)
SEA, LAKE = re.compile('meren', re.I), lambda n: bool(re.search(r'(järvi|(?<!ylä)(?<!ala)vesi|selkä|lampi)$', n, re.I)) and not re.search('joki|Artjärvi|Kuorevesi', n)      # Artjärvi and Kuorevesi are parishes
OUT = {4, *range(101, 108), 110, 117}
# doi.org/10.1016/j.ejrh.2024.101749, table 1. Where the service has split a place in two, both parts
FREE = {1412, 1318, 3576, 1347, 1235, 1413, 1409, 1316, 1204, 1406, 1111, 1389, 1427, 1400, 896, 1202, 1203, 1230, 1335, 1336, 1425, 1391, 1393, 1396, 1317, 1410, 1426, 1374, 1377, 1378, 1390, 1397, 1197, 1198, 1315, 1200, 1120, 1076, 1348, 1349, 1341, 1411}


def side(n): m = re.search(r',\s*(ylä|ala|y)(vesi)?\s*$', n, re.I) or re.search(r'\s(ylä|ala)vesi\s*$', n, re.I); return '' if not m else ' (downstream side)' if m[1].lower() == 'ala' else ' (upstream side)'      # of a dam or rapids
def tidy(n): return re.sub(r'\s*-\s*luusua', ' (lake outlet)', L.tidy(n.replace('Ylävesi', 'ylä').replace('Alavesi', 'ala')))


def lone(d, kind, free):
    """One day far off both the day before and the day after. In regulated rivers the water really can stop for a day, so rivers only where nothing steers them"""
    g = d.groupby('id').value; a, b, v = g.shift(), g.shift(-1), d.value; t = pd.to_datetime(d.day); near = (t.diff().dt.days == 1) & (t.diff(-1).dt.days == -1); u = d.id.isin(free)
    if kind in ('flow', 'brook'): return near & u & ((v > 5 * a) & (v > 5 * b) & (v - a > 3) | (v < a / 3) & (v < b / 3) & (a - v > 3))
    k = 100 - 75 * u; return near & (((v - a >= k) & (v - b >= k)) | ((a - v >= k) & (b - v >= k)))


def stretches(d): return ((d.value.diff().abs() > 300) | (d.id != d.id.shift())).cumsum()
def same(p): w = lambda s: re.split(r'[ ,-]', (s or '').lower().strip())[0][:6]; return bool(w(p['JarviNimi'])) and w(p['JarviNimi']) in p['Nimi'].lower()


def read(kind, files):
    P = [p for f in files for p in json.load(open(f + '.places.json', encoding='utf-8'))]
    d = pd.concat([pd.read_csv(f) for f in files]).drop_duplicates(['id', 'day']).sort_values(['id', 'day']); n = len(d); m = d.flag.isin(OUT); k = {'rows': n, 'marked': int(m.sum())}; d = d[~m & d.value.notna()]
    f = d.flag == 1; q = ((f != f.shift()) | (d.id != d.id.shift())).cumsum(); x = f & (q.map(q.value_counts()) > 30); k['filled in for over 30 days'] = int(x.sum()); d = d[~x]
    G = pd.read_csv(H + '/../../levels/FI/regulated.csv').groupby('lake_id').from_year.min(); r = lambda j: 'no' if j not in G.index else str(int(G[j])) if G[j] == G[j] else 'yes'
    A = pd.DataFrame([dict(id=p['Paikka_Id'], name=re.sub(r',?\s+(ylä|ala)(vesi)?$', '', tidy(p['Nimi']), flags=re.I) + side(p['Nimi']) if kind == 'height' else tidy(p['Nimi']), lat=L.dms(p['KoordLat']), lon=L.dms(p['KoordLong']), water=re.sub(r'\s*\(.*?\)\s*(x\d+)?|\s*x\d+$', '', p['JarviNimi'] or '').strip(), basin=p['PaaVesalNimi'].strip(), number=p['JarviNro'] or '', regulated=('no' if p['Paikka_Id'] in FREE else '') if kind == 'flow' else '' if kind in ('height', 'brook') or r(p['Jarvi_Id']) == 'no' and not same(p) else r(p['Jarvi_Id'])) for p in P]).drop_duplicates('id'); d['part'] = 0
    if kind == 'height': A = A[~A.name.str.contains(SEA)].copy(); A['water'] = [n.split(', ')[-1] if LAKE(n) else '' for n in A.name]; d = d[d.id.isin(A.id)]
    if kind in ('level', 'height'): q = stretches(d); short = q.map(q.value_counts()) < 60; k['short stretches'] = int(short.sum()); d = d[~short].copy(); q = stretches(d); d['part'] = q.groupby(d.id).transform('max') - q; k['places with a new zero'] = int(d[d.part > 0].id.nunique())
    x = lone(d, kind, A.id[A.regulated == 'no']); k['lone days'] = int(x.sum()); return d[~x], A, k


if __name__ == '__main__':
    d, A, k = read(sys.argv[1], sys.argv[3:]); print(k, len(d), 'days left,', d.id.nunique(), 'places'); d = d.merge(A, on='id'); d[['id', 'name', 'lat', 'lon', 'day', 'value', 'water', 'basin', 'number', 'regulated', 'part']].to_csv(sys.argv[2], index=False)
