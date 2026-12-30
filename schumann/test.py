"""Does the Earth's hum follow the world's lightning? Follows plan.md. Usage: test.py hum.csv lightning.csv [y1|n1]
y1 or n1 checks the test itself with made-up hums: y follows the lightning, n only shares the seasons."""
import sys, numpy as np, pandas as pd
from scipy.stats import rankdata
H = pd.read_csv(sys.argv[1]); L = pd.read_csv(sys.argv[2]).set_index('month'); fake = sys.argv[3] if len(sys.argv) > 3 else ''
H['month'] = H.day.str[:7]; n = H.groupby('month').day.nunique(); keep = n[n >= 3].index
M = H[H.month.isin(keep)].groupby(['month', 'coil', 'hour_utc']).first_note.median().groupby(['month', 'coil']).mean().unstack(); M.columns = ['ns', 'ew']; M['both'] = M.ns + M.ew
D = np.log(M.join(L, how='inner')); m = np.array([int(k[5:]) for k in D.index]); t = np.array([int(k[:4])*12 + int(k[5:]) for k in D.index], float); t = (t - t.mean())/12
if fake:
    r = np.random.default_rng(int(fake[1:])); D['both'] = np.cos((m-7)/6*np.pi)*.3 + (D.world if fake[0] == 'y' else 0) + r.normal(0, .04, len(D))
season = np.column_stack([m == k for k in range(1, 13)] + [t]).astype(float)


def clean(y): return y - season @ np.linalg.lstsq(season, y, rcond=None)[0]
def rho(a, b): return np.corrcoef(rankdata(a), rankdata(b))[0, 1]


def say(name, a, b):
    p, q = clean(np.array(a)), clean(np.array(b)); r = rho(p, q); c = np.mean([rho(p, np.roll(q, k)) >= r for k in range(1, len(p))])
    print(f'{name:58s} as they are {rho(a, b):+.2f} | seasons and trend out {r:+.2f}, chance does as well {c*100:.0f} %')


print(len(D), 'months,', D.index[0], 'to', D.index[-1], '| left out, under 3 days:', ', '.join(sorted(set(L.index) - set(D.index))) or 'none')
say('TEST 1 both coils ~ lightning of the whole world', D.both, D.world)
if not fake:
    say('TEST 2 north-south coil ~ lightning as it should hear it', D.ns, D.heard_ns)
    say('TEST 2 east-west coil ~ lightning as it should hear it', D.ew, D.heard_ew)
    say('TEST 2 both coils ~ lightning as they should hear it', D.both, np.log(np.exp(D.heard_ns) + np.exp(D.heard_ew)))
    for k in ('americas', 'africa_europe', 'asia_oceania'): say('  only a look: both coils ~ ' + k, D.both, D[k])
    y = np.exp(D).groupby(m).mean(); print('\nEach calendar month, as a share of the average'); print((y/y.mean())[['both', 'ns', 'ew', 'world', 'heard_ns', 'heard_ew']].round(2).to_string())
    y = np.exp(D[['both', 'world']].apply(clean)); y = y.groupby([k[:4] for k in D.index]).std(); print('\nSpread left when seasons and trend are out'); print(y.round(3).to_string())
