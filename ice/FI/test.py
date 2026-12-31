"""Does the ice leave Finland's lakes earlier than before? Follows plan.md. usage: python3 ice/FI/test.py ICE.csv     needs numpy, pandas, matplotlib. Writes result.json, years.csv and iceout.png"""
import importlib.util, json, os, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('snowtest', HERE + '/../../snow/FI/test.py'); W = importlib.util.module_from_spec(_s); sys.modules['snowtest'] = W; _s.loader.exec_module(W)


def off(q, far=200):
    """How far each date is from what at least 4 places within 200 km say that year. 0 if there are too few"""
    q = q.reset_index(drop=True); dev = (q.t - q.groupby('place').t.transform('median')).values; r = np.zeros(len(q))
    for _, i in q.groupby('y').indices.items():
        la, lo = q.lat.values[i], q.lon.values[i]; D = np.hypot((la[:, None] - la) * 111.2, (lo[:, None] - lo) * 50); np.fill_diagonal(D, 1e9)
        for a, row in zip(i, D):
            z = dev[i[row <= far]]
            if len(z) >= 4: r[a] = dev[a] - np.median(z)
    return q, r


def dates(d, kind):
    """The last ice-out from March to July, or the last freezing from October to March, as days from 1 January. y: the year the winter ends in"""
    q = d[d.kind == kind].copy(); m = q.t.dt.month; q = q[m.between(3, 7) if kind == 'out' else (m >= 10) | (m <= 3)]; m = q.t.dt.month; q['y'] = q.t.dt.year + (m >= 10)
    q['t'] = (q.t - pd.to_datetime(q.y.astype(str) + '-01-01')).dt.days; q = q[q.y <= d.t.max().year]   # not the winter still going on: only the first lakes have frozen
    q = q.sort_values('t').drop_duplicates(['place', 'y'], keep='last'); q, r = off(q); bad = np.abs(r) >= 25 if kind == 'out' else r <= -45; return q[~bad], q[bad]


def thick(d):
    """The reading nearest 30 March, without lone jumps of 25 cm and without zeros"""
    q = d[d.kind == 'cm'].sort_values(['place', 't']).reset_index(drop=True); g = q.groupby('place'); a, b = q.value - g.value.shift(), q.value - g.value.shift(-1); k = (g.t.diff().dt.days <= 20) & (-g.t.diff(-1).dt.days <= 20) & (((a >= 25) & (b >= 25)) | ((a <= -25) & (b <= -25)))
    bad = q[k]; q = q[~k & (q.value > 0)].copy(); q['y'] = q.t.dt.year; q['o'] = (q.t - pd.to_datetime(q.y.astype(str) + '-03-30')).dt.days.abs(); q = q[q.o <= 7].sort_values('o').drop_duplicates(['place', 'y']); return q[['place', 'y', 'lat', 'value']].rename(columns={'value': 't'}), bad


def load(path): d = pd.read_csv(path).rename(columns={'id': 'place'}); d['t'] = pd.to_datetime(d.day); return d


if __name__ == '__main__':
    d = load(sys.argv[1]); o, ob = dates(d, 'out'); f, fb = dates(d, 'frozen'); c, cb = thick(d); lake = o.water.notna()
    R = {'ice-out dates': len(o), 'freezing dates': len(f), 'thickness readings': int((d.kind == 'cm').sum()), 'end of March thickness': len(c), 'places': int(d.place.nunique()), 'first': d.day.min(), 'last': d.day.max(), 'left out': {'ice-out': len(ob), 'freezing': len(fb), 'thickness jumps': len(cb)}}
    j = o.merge(f[['place', 'y', 't']], on=['place', 'y'], suffixes=('', '_f')); j['t'] = j.t - j.t_f; M = 'ice-out, day of the year'
    Y = {M: W.years(o, 10, 8), 'freezing, day (0 is 1 January)': W.years(f, 10, 8), 'thickness at the end of March, cm': W.years(c, 10, 8), 'days between freezing and ice-out': W.years(j, 10, 8), M + ', lakes south of 64 degrees': W.years(o[lake & (o.lat < 64)], 10, 5), M + ', lakes north of 64 degrees': W.years(o[lake & (o.lat >= 64)], 10, 5)}
    W.run(Y, M, (-.5, -1), R); t = d[(d.name.str.contains('Tornio') & (d.kind == 'out') & (d.t.dt.year < 1800))].place.iloc[0]; t = o[o.place == t].set_index('y').t.sort_index().astype(float); R['Tornio river alone'] = W.job((5, t, 1, float(t.mean()), 1000)); print('Tornio', R['Tornio river alone'])
    B = {f'{a}-{a + 49}': round(float(t[(t.index >= a) & (t.index < a + 50)].mean()), 1) for a in range(1750, 2050, 50)}; R['Tornio river, average day in each 50 years'] = B; print(B)
    out, fro = o[(o.y >= 1961)], set(zip(f.place, f.y)); R['since 1961: ice-outs with no freezing date that winter, percent'] = round(100 * float(np.mean([k not in fro for k in zip(out.place, out.y)])), 1); print('no freezing date', R['since 1961: ice-outs with no freezing date that winter, percent'])
    s, _, mean = Y[M]; R['yearly ice-out, days from the average year'] = {str(a): round(float(b), 1) for a, b in s.items()}; R['yearly Tornio'] = {str(a): int(b) for a, b in t.items()}
    u = o.merge(o.groupby('place').t.agg(['min', 'size']).reset_index(), on='place'); u = u[(u.y == u.y.max()) & (u['size'] >= 30)]; R['latest spring'] = {'year': int(u.y.max()), 'places with at least 30 years': len(u), 'earliest or equal earliest ever': int((u.t <= u['min']).sum())}; print(R['latest spring'])
    t.astype(int).rename_axis('year').rename('iceout_day').reset_index().assign(place='Tornio river')[['place', 'year', 'iceout_day']].to_csv(HERE + '/longest.csv', index=False, lineterminator='\n')
    json.dump(R, open(HERE + '/result.json', 'w'), indent=1); s.round(1).rename_axis('year').rename('iceout_days').to_csv(HERE + '/years.csv', lineterminator='\n'); W.draw(s, HERE + '/iceout.png', "The day the ice left Finland's lakes and rivers, compared with the average year", 'Days later (up) or earlier (down)', '#b9dcff', '#f2a33a')
