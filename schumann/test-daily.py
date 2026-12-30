"""Day by day: is the hum louder on days with more lightning than usual for that month? Follows plan-daily.md. Usage: test-daily.py hum.csv lightning-daily.csv [y1|n1]
y1 or n1 checks the test with made-up hums: y follows the lightning, n does not."""
import sys, numpy as np, pandas as pd
from scipy.stats import rankdata
H = pd.read_csv(sys.argv[1]); L = pd.read_csv(sys.argv[2]).set_index('day'); fake = sys.argv[3] if len(sys.argv) > 3 else ''; g = np.random.default_rng(7)
H['rel'] = H.first_note / H.groupby(['coil', 'hour_utc']).first_note.transform('median'); P = H.pivot_table(index='day', columns=['coil', 'hour_utc'], values='rel').dropna(); print(len(P), 'whole days of', H.day.nunique())
Y = np.log(pd.DataFrame({'ns': P[0].mean(axis=1), 'ew': P[1].mean(axis=1), 'both': P.mean(axis=1)})); X = np.log(L.loc[P.index].astype(float)); X['heard'] = np.log(L.heard_ns + L.heard_ew).loc[P.index]
if fake: r = np.random.default_rng(int(fake[1:])); Y['both'] = (X.world if fake[0] == 'y' else 0) + r.normal(0, .08, len(Y))


def test(name, y, x, n=10000, show=True):
    k = y.notna() & x.notna(); y, x = y[k], x[k]; m = pd.Series(y.index.str[:7], y.index); k = m.map(m.value_counts()) >= 2; y, x, m = y[k], x[k], m[k]
    a = (y - y.groupby(m).transform('mean')).values; b = (x - x.groupby(m).transform('mean')).values; ra, rb = rankdata(a), rankdata(b); ra = (ra-ra.mean())/ra.std(); rb = (rb-rb.mean())/rb.std(); r = (ra*rb).mean(); c = m.factorize()[0]
    s = np.array([(ra[np.lexsort((g.random(len(c)), c))]*rb[np.argsort(c, kind='stable')]).mean() for _ in range(n)]); p = (1 + (s >= r).sum())/(n+1)
    if show: print(f'{name:58s} {len(a):3d} days  {r:+.2f}  chance does as well {100*p:.2f} %')
    return a, b, r, p


if __name__ == '__main__':
    test('TEST 1 both coils ~ lightning of the whole world', Y.both, X.world)
    if not fake:
        test('TEST 2 both coils ~ lightning as they should hear it', Y.both, X.heard); test('TEST 2 north-south coil ~ lightning as it should hear it', Y.ns, X.heard_ns); test('TEST 2 east-west coil ~ lightning as it should hear it', Y.ew, X.heard_ew)
        test('should fail: lightning of the same date a year later', Y.both, X.world_year_later); test('should fail: lightning of the same date a year earlier', Y.both, X.world_year_earlier)
