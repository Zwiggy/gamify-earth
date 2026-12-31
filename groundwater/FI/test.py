"""Does the groundwater in Finland stand higher or lower than before? Follows plan.md. usage: python3 groundwater/FI/test.py CLEAN.csv     needs numpy, pandas, matplotlib
Writes result.json, years.csv and years.png. The yearly figure and the shuffles are the snow's and the sea's own, from snow/FI/test.py and sea/FI/test.py."""
import importlib.util, json, os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('snowtest', HERE + '/../../snow/FI/test.py'); W = importlib.util.module_from_spec(_s); sys.modules['snowtest'] = W; _s.loader.exec_module(W)
SEEN, WIDE = 20, 8


def linked(q):
    """Only the largest group of wells that share years: two groups with no common year cannot be compared"""
    g = {}
    def top(a):
        while g.setdefault(a, a) != a: a = g[a]
        return a
    for p, y in zip(q.place, q.y): g[top(('p', p))] = top(('y', y))
    r = pd.Series([top(('p', p)) for p in q.place], index=q.index); return q[r == r.value_counts().index[0]]


def stations(w):
    """Wells (station, place, y, t) into one figure for each station and year"""
    L = []
    for s, q in w.groupby('station'):
        q = q[q.groupby('place').y.transform('nunique') >= 5]
        if not len(q): continue
        q = linked(q); Y, _, _ = W.years(q[['place', 'y', 't']], 5, 1); L.append(pd.DataFrame(dict(place=s, y=Y.index, t=Y.values)))
    return pd.concat(L, ignore_index=True)


def figures(M):
    M = M.assign(place=M.well + '/' + M.part.astype(str)); M['d'] = M.cm - M.groupby(['place', 'month']).cm.transform('mean'); G = M.groupby(['station', 'place', 'year']); a = G.agg(t=('d', 'mean'), n=('d', 'size'), hi=('cm', 'max'), lo=('cm', 'min')).reset_index().rename(columns={'year': 'y'}); a = a[a.n >= 10]; O = {'year': a, 'swing': a.assign(t=a.hi - a.lo)}
    for k, m in (('winter', (1, 2, 3)), ('late summer', (7, 8, 9))): b = M[M.month.isin(m)].groupby(['station', 'place', 'year']).d.agg(['mean', 'size']).reset_index().rename(columns={'year': 'y', 'mean': 't'}); O[k] = b[b['size'] >= 2]
    return {k: stations(v[['station', 'place', 'y', 't']]) for k, v in O.items()}


if __name__ == '__main__':
    M = pd.read_csv(sys.argv[1], dtype={'station': str, 'well': str}); S = pd.read_csv(HERE + '/stations.csv', dtype={'id': str}).set_index('id'); F = figures(M); Y0 = F['year']; swing = M.assign(place=M.well + '/' + M.part.astype(str)).groupby(['station', 'place', 'year']).cm.agg(['max', 'min', 'size']); swing = swing[swing['size'] >= 10]; usual = float((swing['max'] - swing['min']).groupby('station').median().median())
    def Q(q, k=None, wide=WIDE): v = F[q]; return W.years(v if k is None else v[v.place.isin(k)], SEEN, wide)
    long = Y0.groupby('place').y.agg(lambda y: ((y >= 1980) & (y <= 2025)).sum()); long = long.index[long >= 42]
    main = 'level of the whole year, cm'; Y = {main: Q('year'), 'winter, cm': Q('winter'), 'late summer, cm': Q('late summer'), 'yearly swing, cm': Q('swing'), main + ', stations measured the whole time since 1980': Q('year', long, 5), main + ', small bodies': Q('year', S.index[S.body == 'small'], 5), main + ', medium and large bodies': Q('year', S.index[S.body.isin(['medium', 'large'])], 5), main + ', south of 64 degrees': Q('year', S.index[S.lat < 64], 5), main + ', north of 64 degrees': Q('year', S.index[S.lat >= 64], 5)}
    R = {'stations': int(M.station.nunique()), 'wells': int(M.well.nunique()), 'usual yearly swing of a station, cm': round(usual, 1)}; s = Y[main][0]; print(R, len(long), 'long', flush=True); W.run(Y, main, (-2, -4), R); w = Y['winter, cm'][0]
    R['yearly ' + main] = {str(a): round(float(b), 1) for a, b in s.items()}; json.dump(R, open(HERE + '/result.json', 'w'), indent=1); s.round(1).rename_axis('year').rename('value').to_csv(HERE + '/years.csv', lineterminator='\n')
    W.draw(s, HERE + '/years.png', "How high Finland's groundwater stood each year, against the average year", 'Centimetres', '#6fb7ff', '#f2a33a')
