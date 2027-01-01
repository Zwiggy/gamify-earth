"""The magnetic field in Finland: the Moon, the Sun and the seasons. The plan is in plan.md, written first.
usage: python3 magnetic/FI/test.py FOLDER KP.txt FLUX.txt IGRF14.txt   (FOLDER as written by fetch.py)
Needs numpy, pandas and scipy. Writes result.json, directions.csv, spectrum.csv and years.csv beside itself."""
import glob, json, os, sys, warnings
import numpy as np, pandas as pd
from scipy.stats import rankdata, spearmanr
warnings.simplefilter('ignore', RuntimeWarning)
HERE = os.path.dirname(os.path.abspath(__file__)); SOUTH = ['NUR', 'HAN', 'MEK', 'OUJ']; M2 = 24 / 12.4206012; rng = np.random.default_rng(1)
T0 = pd.Timestamp('2020-06-01'); STEP = 144


def igrf(path):
    """Coefficients by year, and field(lat, lon, year) -> north, east, down in nT at sea level."""
    L = [l.split() for l in open(path) if l.strip() and l[0] != '#']; yr = [float(v) for v in L[1][3:-1]]; C = {}
    for l in L[2:]: C[l[0], int(l[1]), int(l[2])] = [float(v) for v in l[3:]]
    def at(k, y):
        v = C[k]
        if y >= yr[-1]: return v[len(yr) - 1] + v[-1] * (y - yr[-1])
        i = max(j for j, q in enumerate(yr) if q <= y); f = (y - yr[i]) / (yr[i + 1] - yr[i]); return v[i] * (1 - f) + v[i + 1] * f
    def field(lat, lon, y):
        a, b, r = 6378.137, 6356.7523142, np.pi / 180; s, c = np.sin(lat * r), np.cos(lat * r)   # geodetic to geocentric
        n = a * a / np.sqrt(a * a * c * c + b * b * s * s); px, pz = n * c, n * b * b / a / a * s; R = np.hypot(px, pz); ct, st = pz / R, px / R; d = lat * r - np.arcsin(ct)
        P = np.zeros((14, 14)); D = np.zeros((14, 14)); P[0, 0] = 1
        for n in range(1, 14):
            for m in range(n + 1):
                if n == m: k = np.sqrt(1 - 1 / (2 * n)) if n > 1 else 1; P[n, n] = k * st * P[n - 1, n - 1]; D[n, n] = k * (st * D[n - 1, n - 1] + ct * P[n - 1, n - 1])
                else:
                    k = np.sqrt(n * n - m * m); j = np.sqrt((n - 1) ** 2 - m * m) if n > 1 else 0; o = (P[n - 2, m], D[n - 2, m]) if n > 1 else (0, 0)
                    P[n, m] = ((2 * n - 1) * ct * P[n - 1, m] - j * o[0]) / k; D[n, m] = ((2 * n - 1) * (ct * D[n - 1, m] - st * P[n - 1, m]) - j * o[1]) / k
        x = y_ = z = 0
        for n in range(1, 14):
            q = (6371.2 / R) ** (n + 2)
            for m in range(n + 1):
                g = at(('g', n, m), y); h = at(('h', n, m), y) if m else 0; cm, sm = np.cos(m * lon * r), np.sin(m * lon * r)
                x += q * (g * cm + h * sm) * D[n, m]; y_ += q * m * (g * sm - h * cm) * P[n, m] / st; z -= (n + 1) * q * (g * cm + h * sm) * P[n, m]
        return x * np.cos(d) + z * np.sin(d), y_, z * np.cos(d) - x * np.sin(d)
    return field


def load(folder, kp):
    """Ten-minute grids: F[part] is time x station. K is Kp on the same grid."""
    st = pd.read_csv(f'{HERE}/../../aurora/FI/stations.csv'); d = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{folder}/20*.csv.gz'))]); d = d[d.lat.notna()]
    d = d[d.time < '2027-01-01']; i = ((pd.to_datetime(d.time) - T0) / pd.Timedelta('10min')).to_numpy().round().astype(int); N = (pd.Timestamp('2027-01-01') - T0).days * STEP
    code = d.lat.round(3).map({round(a, 3): c for a, c in zip(st.lat, st.id)}); assert code.notna().all(); col = code.map({c: j for j, c in enumerate(st.id)}).to_numpy(); ok = (i >= 0) & (i < N); F = {}
    for p in 'xyz': a = np.full((N, len(st)), np.nan); a[i[ok], col[ok]] = d[p].to_numpy()[ok]; F[p] = a
    k = pd.DataFrame([l.split()[:9] for l in open(kp) if l[0] != '#']).astype(float); k['t'] = pd.to_datetime(dict(year=k[0], month=k[1], day=k[2])) + pd.to_timedelta(k[3], 'h'); k['kp'] = k[7].where(k[7] >= 0)
    s = k.set_index('t').kp; K = s.reindex(pd.date_range(T0, periods=N // 18, freq='3h')).to_numpy().repeat(18)
    return st, F, K, s


def moon(y, K):
    """y: east part, time x station. Returns the clean ten-minute changes, one series per station."""
    d = np.diff(y, axis=0, prepend=np.nan); d[np.abs(d) > 20] = np.nan; d[~(K < 4)] = np.nan
    n = len(d); ym = np.array([(T0 + pd.Timedelta(days=int(q))).year * 12 + (T0 + pd.Timedelta(days=int(q))).month for q in range(n // STEP)]).repeat(STEP)
    for m in np.unique(ym):
        w = np.where(ym == m)[0]; a = d[w].reshape(-1, STEP, d.shape[1])
        d[w] = (a - np.nanmean(a, axis=0)).reshape(-1, d.shape[1])
    return d


def wave(s, f):
    """Strength in nT of a wave of f cycles a day in the field, from its ten-minute changes."""
    w = np.where(~np.isnan(s))[0]; v = s[w] - s[w].mean(); return np.array([2 * abs(np.mean(v * np.exp(-2j * np.pi * q * w / STEP))) / (2 * np.sin(np.pi * q / STEP)) for q in np.atleast_1d(f)])


def phase(s):
    """The Moon wave as a complex number: its angle tells when it peaks."""
    w = np.where(~np.isnan(s))[0]; v = s[w] - s[w].mean(); q = 2 * np.pi * M2 / STEP; return np.conj(np.mean(v * np.exp(-1j * q * w))) * 2 / np.conj(1 - np.exp(-1j * q))


FR = M2 + np.concatenate([-np.linspace(.002, .03, 200), np.linspace(.002, .03, 200)])
def line(s):
    a, b = wave(s, M2)[0], wave(s, FR); return {'nT': round(float(a), 3), 'noise_median': round(float(np.median(b)), 3), 'noise_max': round(float(b.max()), 3), 'stronger_percent': round(100 * float(np.mean(b >= a)), 2)}


def main(folder, kpf, fluxf, igrff):
    st, F, K, kp = load(folder, kpf); R = {}; S = [list(st.id).index(s) for s in SOUTH]; n = len(K); t = np.arange(n)
    # 1 the Moon
    D = moon(F['y'][:, S], K); m = np.nanmean(D, axis=1); R['moon'] = {'south': line(m), **{s: line(D[:, j]) for j, s in enumerate(SOUTH)}, 'first_half': line(np.where(t < n // 2, m, np.nan)), 'second_half': line(np.where(t >= n // 2, m, np.nan)), 'readings': int(np.sum(~np.isnan(D)))}
    ph = lambda s: round(float((np.degrees(np.angle(phase(s))) % 360) / 360 * 12.42), 1)   # added after the first look: hours after the start when the needle is farthest east
    R['moon']['peak_hour'] = {'south': ph(m), **{s: ph(D[:, j]) for j, s in enumerate(SOUTH)}, 'first_half': ph(np.where(t < n // 2, m, np.nan)), 'second_half': ph(np.where(t >= n // 2, m, np.nan)), **{f'year_{y_}': ph(np.where((t >= (y_ - 2020) * 365 * STEP) & (t < (y_ - 2019) * 365 * STEP), m, np.nan)) for y_ in range(2020, 2026)}}
    R['moon']['stronger_noise_periods_h'] = [round(24 / float(q), 3) for q in FR[wave(m, FR) >= wave(m, M2)[0]]]
    q = np.linspace(M2 - .05, M2 + .05, 251); pd.DataFrame({'hours': np.round(24 / q, 4), 'nT': np.round(wave(m, q), 3)}).to_csv(f'{HERE}/spectrum.csv', index=False)   # for the picture; the middle row is the Moon
    f0 = []   # a made-up Moon wave at 40 empty frequencies and random phases: how often would the test see it?
    for A in (.25, .5, 1):
        hit = 0
        for q, ph in zip(rng.choice(FR, 40), rng.uniform(0, 2 * np.pi, 40)):
            s = m + A * 2 * np.sin(np.pi * q / STEP) * np.cos(2 * np.pi * q * t / STEP + ph); hit += np.mean(wave(s, FR[np.abs(FR - q) > .002]) >= wave(s, q)[0]) < .05
        f0.append([A, round(100 * hit / 40)])
    R['moon']['found_percent'] = f0; print(json.dumps(R['moon'], indent=1), flush=True)
    # 2 the Sun and the day's swing
    y = F['y'][:, S].reshape(-1, STEP, 4); kd = K.reshape(-1, STEP).max(axis=1); ok = lambda a: np.where(np.sum(~np.isnan(a), axis=1) >= 15, np.nanmean(a, axis=1), np.nan)
    sw = ok(y[:, 30:48]) - ok(y[:, 63:81]); sw[np.abs(sw) > 200] = np.nan; c = np.sum(~np.isnan(sw), axis=1); w = np.where((c >= 2) & (kd <= 3), np.nanmean(sw, axis=1), np.nan)
    fx = pd.read_csv(fluxf, sep=r'\s+', skiprows=[1]); fx['d'] = pd.to_datetime(fx.fluxdate.astype(str)); fx = fx[fx.fluxobsflux.between(50, 500)]; fl = fx.groupby('d').fluxobsflux.median().reindex(pd.date_range(T0, periods=len(w)))
    hp = lambda s, k: (s - s.rolling(81, center=True, min_periods=k).mean()).to_numpy(); a, b = hp(pd.Series(w), 15), hp(pd.Series(fl.to_numpy()), 60)
    def cor(b): g = ~np.isnan(a) & ~np.isnan(b); return spearmanr(a[g], b[g])[0]
    r = cor(b); z = np.array([cor(np.roll(b, k)) for k in range(60, len(b) - 60)]); g = ~np.isnan(a) & ~np.isnan(b); sl = np.polyfit(b[g], a[g], 1)[0]
    mon = pd.period_range('2020-06', '2026-12', freq='M'); wm = pd.Series(w, pd.date_range(T0, periods=len(w)))
    R['sun'] = {'days': int(g.sum()), 'rank_correlation': round(float(r), 3), 'chance_percent': round(100 * float((1 + np.sum(np.abs(z) >= abs(r))) / (1 + len(z))), 3), 'shifts': len(z), 'biggest_by_shift': round(float(np.abs(z).max()), 3), 'nT_per_10_flux': round(float(10 * sl), 2), 'lags': {k: round(float(cor(np.roll(b, k))), 3) for k in range(-3, 5)},
                'swing_by_year_Jun_Aug': {y_: round(float(wm[(wm.index.year == y_) & wm.index.month.isin([6, 7, 8])].mean()), 1) for y_ in range(2020, 2027)}, 'flux_by_year_Jun_Aug': {y_: round(float(fl[(fl.index.year == y_) & fl.index.month.isin([6, 7, 8])].mean())) for y_ in range(2020, 2027)}, 'swing_by_month': [round(float(wm[wm.index.month == k].mean()), 1) for k in range(1, 13)]}; print(json.dumps(R['sun'], indent=1), flush=True)
    # 3 the seasons
    q = kp.dropna(); s = (q >= 5 - 1e-6); Y = pd.DataFrame({'spr': s[s.index.month.isin([3, 4, 9, 10])].groupby(lambda i: i.year).mean(), 'so': s[s.index.month.isin([6, 7, 12, 1])].groupby(lambda i: i.year).mean()}).loc[1932:2026] * 100; d = (Y.spr - Y.so).to_numpy()
    sim = (d * rng.choice([-1, 1], (10000, len(d)))).mean(axis=1); R['seasons'] = {'years': len(d), 'spring_autumn': round(float(Y.spr.mean()), 2), 'midsummer_midwinter': round(float(Y.so.mean()), 2), 'years_won': int((d > 0).sum()), 'years_lost': int((d < 0).sum()), 'chance_percent': round(100 * float((1 + np.sum(np.abs(sim) >= abs(d.mean()))) / 10001), 2), 'by_month': [round(float(100 * s[s.index.month == k].mean()), 2) for k in range(1, 13)]}
    Y.round(2).rename(columns={'spr': 'spring_autumn_percent', 'so': 'midsummer_midwinter_percent'}).to_csv(f'{HERE}/years.csv', index_label='year'); print(json.dumps(R['seasons'], indent=1), flush=True)
    # described: direction, drift, strength, biggest turn
    G = igrf(igrff); rows = []; ym = np.array([(T0 + pd.Timedelta(days=int(v))) for v in range(n // STEP)], 'datetime64[M]').repeat(STEP); mons = np.unique(ym); calm = K <= 1
    for j, s in st.iterrows():
        M = np.array([[np.nanmedian(F[p][(ym == u) & calm, j]) if np.sum(~np.isnan(F[p][(ym == u) & calm, j])) > 50 else np.nan for p in 'xyz'] for u in mons]); yy = 2020 + 5 / 12 + np.arange(len(mons)) / 12 + 1 / 24
        g0 = np.array([G(s.lat, s.lon, v) for v in yy]); real = np.hypot(M[:, 0], M[:, 1]) > 8000; real &= M[:, 2] > 40000
        # unbroken stretches
        best, cur, prev = [], [], None
        for i in range(len(mons)):
            if not real[i] or np.isnan(M[i]).any(): continue
            if prev is not None and np.abs((M[i] - M[prev]) - (g0[i] - g0[prev])).max() > 20: cur = []
            cur = cur + [i]; prev = i; best = max(best, cur, key=lambda c: c[-1] - c[0] if c else -1)
        row = {'id': s.id, 'name': s['name'], 'lat': s.lat, 'lon': s.lon, 'months': int(np.sum(~np.isnan(M[:, 0]))), 'months_true_zero': int(real.sum())}; now = G(s.lat, s.lon, 2027.0); row['model_direction_2027'] = round(float(np.degrees(np.arctan2(now[1], now[0]))), 2); row['model_strength_2027'] = round(float(np.linalg.norm(now)))
        old = G(s.lat, s.lon, 1900.0); row['model_direction_1900'] = round(float(np.degrees(np.arctan2(old[1], old[0]))), 2)
        if len(best) and best[-1] - best[0] >= 35:
            b = np.array(best); D_ = np.degrees(np.arctan2(M[b, 1], M[b, 0])); I_ = np.degrees(np.arctan2(g0[b, 1], g0[b, 0])); f_ = np.linalg.norm(M[b], axis=1); h_ = np.linalg.norm(g0[b], axis=1)
            row |= {'from': str(mons[b[0]]), 'to': str(mons[b[-1]]), 'direction_deg': round(float(D_[-12:].mean()), 2), 'direction_model': round(float(I_[-12:].mean()), 2), 'turn_deg_per_year': round(float(np.polyfit(yy[b], D_, 1)[0]), 3), 'turn_model': round(float(np.polyfit(yy[b], I_, 1)[0]), 3), 'strength_nT': round(float(f_[-12:].mean())), 'strength_model': round(float(h_[-12:].mean())), 'strength_nT_per_year': round(float(np.polyfit(yy[b], f_, 1)[0]), 1), 'strength_model_per_year': round(float(np.polyfit(yy[b], h_, 1)[0]), 1)}
        # turn of the needle within an hour: the part of the field across the needle, against the model's level strength
        gx, gy, _ = G(s.lat, s.lon, 2023.5); H = float(np.hypot(gx, gy)); yh = ((F['y'][:, j] * gx - F['x'][:, j] * gy) / H).reshape(-1, 6); good = np.sum(~np.isnan(yh), axis=1) >= 5; rg = np.where(good, np.nanmax(yh, axis=1) - np.nanmin(yh, axis=1), np.nan); row['_r'] = np.degrees(np.arctan(rg / H)); rows.append(row)
    RR = np.array([r.pop('_r') for r in rows])
    for j, r in enumerate(rows):   # a turn that neither of the two nearest stations feels is a fault (same rule as the aurora layer)
        near = [k for k in np.argsort([np.hypot(q['lat'] - r['lat'], (q['lon'] - r['lon']) / 2.4) for q in rows]) if k != j][:2]; bad = RR[j] > 5 * np.nanmax(np.nan_to_num(RR[near]), axis=0); bad &= RR[j] > .3; v = np.where(bad, np.nan, RR[j]); i = int(np.nanargmax(v)); r['faults'] = int(bad.sum()); r['hours'] = int(np.sum(~np.isnan(v))); r['biggest_turn_deg'] = round(float(v[i]), 2); r['biggest_turn_hour'] = str(T0 + pd.Timedelta(hours=i))[:13]; r['usual_turn_deg'] = round(float(np.nanmedian(v)), 3)
    pd.DataFrame(rows).to_csv(f'{HERE}/directions.csv', index=False); print(pd.DataFrame(rows).T.to_string())
    json.dump(R, open(f'{HERE}/result.json', 'w'), indent=1)


if __name__ == '__main__': main(*sys.argv[1:5])
