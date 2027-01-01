"""The spring water at the longer list of unregulated rivers. Follows the last part of rivers/FI/plan.md.
usage: python3 rivers/FI/longer.py FLOW-CLEAN.csv ATTRIBUTES.csv SUNDAYS.csv      needs numpy, pandas, matplotlib. Writes longer/result.json and longer/classes.csv
ATTRIBUTES.csv: the CAMELS-FI table that holds gauge_id and regulation_level. SUNDAYS.csv: from sundays.py"""
import json, os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import test as T
CLASS = {'none': 'none', 'no': 'none', 'minor': 'minor', 'major': 'major'}

if __name__ == '__main__':
    A, d = T.tables(sys.argv[1], T.flow); c = pd.read_csv(sys.argv[2]); print(c.regulation_level.value_counts(dropna=False).to_string())
    key = c.regulation_level.astype(str).str.lower().str.split().str[0].map(CLASS); assert key.notna().all(), c.regulation_level.unique(); k = pd.Series(key.values, c.gauge_id.astype(int)); assert k.index.is_unique
    S = pd.read_csv(sys.argv[3]); weekly = set(S.id[S.weekly == 'yes']); cl = pd.Series(k.reindex(A.index).values, A.index).fillna('not known'); first = A.index[A.regulated == 'no']
    G = {'no active regulation': cl.index[cl == 'none'], 'minor': cl.index[cl == 'minor'], 'major': cl.index[cl == 'major'], 'not known': cl.index[cl == 'not known'], 'first list': first}
    G['stricter: no active regulation, never steered by the week'] = G['no active regulation'].difference(list(weekly)); G['new places only'] = G['no active regulation'].difference(first)
    print('in CAMELS-FI', len(k), 'of them in our data', int(k.index.isin(A.index).sum()), 'missing:', sorted(set(k.index) - set(A.index))); print('first list against the classes:', cl[first].value_counts().to_dict())
    print('steered by the week, by class:', {n: f'{len(set(g) & weekly)} of {len(g)}' for n, g in G.items()})
    O = os.path.dirname(os.path.abspath(__file__)) + '/longer'; os.makedirs(O, exist_ok=True); pd.DataFrame(dict(id=cl.index, name=A.name, regulation_level=cl.values, steered_by_the_week=[('yes' if i in weekly else 'no') if i in set(S.id) else '' for i in cl.index], in_first_list=['yes' if i in set(first) else '' for i in cl.index])).to_csv(O + '/classes.csv', index=False, lineterminator='\n')
    M = 'no active regulation'; Y = {n: T.W.years(T.pick(d, 'mid', G[n]), T.SEEN, 5 if n == 'minor' else T.WIDE) for n in (M, *(n for n in G if n != M))}
    R = {'places with each class': {n: len(g) for n, g in G.items()}, 'steered by the week': {n: len(set(g) & weekly) for n, g in G.items()}}; T.W.run(Y, M, (-1, -2), R); s = Y[M][0]; f = Y['first list'][0]; j = s.index.intersection(f.index)
    R['this list and the first go together, year by year (correlation)'] = round(float(s[j].corr(f[j])), 2); json.dump(R, open(O + '/result.json', 'w'), indent=1); print(json.dumps(R, indent=1))
