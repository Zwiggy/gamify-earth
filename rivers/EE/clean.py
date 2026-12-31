"""Clean Estonia's daily flow/level for the map and test, following plan.md.
usage: python3 rivers/EE/clean.py flow|level DAYS.csv CLEAN.csv   needs pandas
Out: exact duplicate days (first kept, clashes counted), negative flow, lone impossible
days at unregulated places. Level: a jump over 300 cm starts a new part (older parts
above 0 are excluded by make_normals), parts under 60 days and lone days 25 cm off both
neighbours are left out. Filled-in straight lines are counted and reported, not removed
unless plan.md is amended: the checked daily service carries no fill flag.
Prints every count it removes, for quality.md."""
import sys
import numpy as np, pandas as pd

kind, src, out = sys.argv[1:4]
d = pd.read_csv(src, dtype={'regulated': str, 'flag': str})
print('in', len(d), 'rows,', d.id.nunique(), 'places,', d.day.min(), 'to', d.day.max())
dup = d.duplicated(['id', 'day'], keep='first')
clash = d[d.duplicated(['id', 'day'], keep=False)].groupby(['id', 'day']).value.nunique()
print('duplicate days', int(dup.sum()), 'of which clashing values', int((clash > 1).sum()))
d = d[~dup].sort_values(['id', 'day']).reset_index(drop=True)
if kind == 'flow':
    neg = (d.value < 0) & (d.name != 'Rannu-Jõesuu')  # reverse flow into Võrtsjärv is real
    print('negative flow days out (Rannu-Jõesuu reverse flow kept:',
          int(((d.value < 0) & (d.name == 'Rannu-Jõesuu')).sum()), ')', int(neg.sum()))
    d = d[~neg]
d['part'] = 0
# filled-in straight lines: runs of equal daily steps, over 30 days, moving at all
filled = 0
for _, g in d.groupby('id'):
    step = g.value.diff().round(6)
    run = (step != step.shift()).cumsum()
    for _, r in step.groupby(run):
        if len(r) > 30 and r.iloc[0] != 0:
            filled += len(r)
print('days in perfectly straight runs over 30 days (audit only)', filled)
keep = pd.Series(True, index=d.index)
for sid, g in d.groupby('id'):
    v = g.value.values.astype(float); idx = g.index.values
    if kind == 'level':
        part = np.zeros(len(g), dtype=int); p = 0
        for i in range(1, len(g)):
            if abs(v[i] - v[i - 1]) > 300:
                p += 1
            part[i] = p
        # newest part is 0, older parts count up; short parts out
        d.loc[idx, 'part'] = p - part
        sizes = pd.Series(part).value_counts()
        short = [q for q, n in sizes.items() if n < 60]
        bad = np.isin(part, short)
        if bad.any():
            print('level place', sid, 'zero-change parts', p + 1, 'short-part days out', int(bad.sum()))
        keep.loc[idx[bad]] = False
        lone = np.zeros(len(g), dtype=bool)
        lone[1:-1] = (np.abs(v[1:-1] - v[:-2]) >= 25) & (np.abs(v[1:-1] - v[2:]) >= 25)
        print('level place', sid, 'lone days out', int(lone.sum())) if lone.any() else None
        keep.loc[idx[lone]] = False
    elif g.regulated.iloc[0] == 'no':
        lone = np.zeros(len(g), dtype=bool)
        a, b, c = v[:-2], v[1:-1], v[2:]
        lone[1:-1] = (((b < a / 3) & (b < c / 3)) | ((b > 5 * a) & (b > 5 * c))) & \
                     (np.abs(b - a) >= 3) & (np.abs(b - c) >= 3)
        if lone.any():
            print('flow place', sid, g.name.iloc[0], 'lone days out', int(lone.sum()),
                  list(g.day.values[lone][:10]))
        keep.loc[idx[lone]] = False
d = d[keep]
print('out', len(d), 'rows,', d.id.nunique(), 'places; unchecked-flag rows',
      int((d.flag == 'UNCHECKED').sum()))
d.to_csv(out, index=False, lineterminator='\n')
