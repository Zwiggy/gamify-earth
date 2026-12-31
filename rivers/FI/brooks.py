"""Does the spring flood come earlier in Finland's small brooks too? Follows the last part of rivers/FI/plan.md.
usage: python3 rivers/FI/brooks.py BROOK-CLEAN.csv FLOW-CLEAN.csv     needs numpy, pandas. Writes rivers/FI/brooks/result.json and years.csv. The method is test.py's own."""
import importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('rivertest', HERE + '/test.py'); T = importlib.util.module_from_spec(_s); sys.modules['rivertest'] = T; _s.loader.exec_module(T)
ALSO_FLOW = ('Heinäjoki', 'Iso Hietajärvi')


if __name__ == '__main__':
    A, d = T.tables(sys.argv[1], T.flow); keep = A.index[~A.name.isin(ALSO_FLOW)]; B, r = T.tables(sys.argv[2], T.flow)
    M = "middle of the half-year's water in the brooks, day of the year"; b = T.pick(d, 'mid', keep); f = T.pick(r, 'mid', B.index[B.regulated == 'no']); Y = {M: T.W.years(b, T.SEEN, T.WIDE)}
    s = Y[M][0]; g = lambda S: (lambda t: (t[0][t[0].index.isin(s.index)], *t[1:]))(S); F = g(T.W.years(f, T.SEEN, T.WIDE)); c = s.index.intersection(F[0].index)
    Y['brooks, the years both have'] = s[c], *Y[M][1:]; Y['the 36 unregulated rivers, the same years'] = F[0][c], *F[1:]
    R = {'brooks': len(keep)}; T.W.run(Y, M, (-1, -2), R); R['the two sets go together, year by year (correlation)'] = round(float(s[c].corr(F[0][c])), 2); print(R['the two sets go together, year by year (correlation)'], s.index[0], s.index[-1], b[b.y == 1980].place.nunique())
    json.dump(R, open(HERE + '/brooks/result.json', 'w'), indent=1); s.round(1).rename_axis('year').rename('value').to_csv(HERE + '/brooks/years.csv', lineterminator='\n')
