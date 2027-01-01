"""Main test: the world's clock in the polar night. usage: test-rhythm.py FOLDER weather.csv OUT.json"""
import json, sys
import numpy as np, pandas as pd
from common import carnegie, minutes, quiet
q = quiet(minutes(sys.argv[1])); W = pd.read_csv(sys.argv[2], parse_dates=['time'], index_col='time').tz_localize(None); R = np.random.default_rng(1)
fair = W[(W.ws_10min.between(1, 8)) & (W.n_man <= 3) & (W.r_1h.fillna(0) <= 0)].index


def days(h, least):
    d = h.groupby(h.index.normalize()); keep = d.transform('size') >= least; h = h[keep]; h = h / h.groupby(h.index.normalize()).transform('median')
    return h.to_frame('v').assign(d=h.index.normalize(), h=h.index.hour).pivot(index='d', columns='h', values='v').reindex(columns=range(24))


def run(M, k, n=10000):
    if len(M) < 10: return dict(days=len(M))
    C = carnegie(k); V = M.to_numpy(); S = np.where(np.isnan(V), 0, V); N = (~np.isnan(V)).astype(float); b = np.unique((M.index - pd.Timestamp('2017-01-01')).days // 3, return_inverse=True)[1]
    r = lambda c: float(np.corrcoef(c, C)[0, 1]); m = S.sum(0) / N.sum(0); obs = r(m); nb = b.max() + 1
    BS = np.zeros((nb, 24)); BN = np.zeros((nb, 24)); np.add.at(BS, b, S); np.add.at(BN, b, N); ix = np.arange(24); hit = 0; peak = []; rb = []
    first = lambda c: (-np.angle(np.fft.fft(c)[1]) * 12 / np.pi) % 24 + .5
    for _ in range(n):
        j = (ix + R.integers(0, 24, (nb, 1))) % 24; a = np.arange(nb)[:, None]; hit += r(BS[a, j].sum(0) / BN[a, j].sum(0)) >= obs
        p = R.integers(0, nb, nb); c = BS[p].sum(0) / np.where(BN[p].sum(0) > 0, BN[p].sum(0), np.nan); peak.append(first(c)); rb.append(r(c))
    f = first(m); off = (np.array(peak) - f + 12) % 24 - 12
    return dict(days=len(M), blocks=int(nb), r=round(obs, 3), r95=[round(float(x), 2) for x in np.nanpercentile(rb, [2.5, 97.5])], chance=(hit + 1) / (n + 1), highest_hour=int(np.argmax(m)), lowest_hour=int(np.argmin(m)),
                daily_wave_peak=round(f % 24, 1), daily_wave_peak95=[round(float((f + x) % 24), 1) for x in np.nanpercentile(off, [2.5, 97.5])], ships_wave_peak=round(first(C) % 24, 1), swing_pct=round(float(100 * (m.max() - m.min()) / m.mean()), 1), ships_swing_pct=round(float(100 * (C.max() - C.min())), 1), curve=[round(float(x), 4) for x in m], ships=[round(float(x), 4) for x in C])


dark = lambda i: (i.month * 100 + i.day >= 1124) | (i.month * 100 + i.day <= 118)
A = days(q, 18); F = days(q[q.index.isin(fair)], 12); out = dict(main=run(A[dark(A.index)], 'DJF'), main_fair_weather=run(F[dark(F.index)], 'DJF'))
for k, m in dict(DJF=(12, 1, 2), MAM=(3, 4, 5), JJA=(6, 7, 8), SON=(9, 10, 11)).items(): out[k] = run(A[A.index.month.isin(m)], k, 2000); out[k + '_fair_weather'] = run(F[F.index.month.isin(m)], k, 2000)
out['year_all'] = run(A, 'year', 2000)
for y in (2017, 2018, 2019): out[f'main_{y}'] = run(A[dark(A.index) & (A.index >= f'{y}-11-01') & (A.index < f'{y + 1}-03-01')], 'DJF', 2000)
json.dump(out, open(sys.argv[3], 'w'), indent=1)
for k, v in out.items(): print(k, {a: b for a, b in v.items() if a not in ('curve', 'ships')})
print([round(x, 3) for x in out['main']['curve']])
