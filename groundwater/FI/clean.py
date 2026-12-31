"""One value for each well and month, from the raw readings. usage: python3 groundwater/FI/clean.py FOLDER CLEAN.csv     needs numpy, pandas
FOLDER is what fetch.py made. Output: station, well, part, year, month, cm (above sea level), days (with a reading).
Left out: readings marked wrong, probably wrong, dry or frozen; old height systems; lone readings over 1 m off both neighbours within 60 days.
A jump of over 3 m that stays (the middle of the year after against the year before) starts a new part, which is compared only with itself. A thaw can lift the water 3 m, so the jump must stay.
The newest reading of a well has no later one to confirm it. If it is over 1 m off the one before and over 50 cm outside everything the well has shown, it waits.
Readings over 10 m off the middle of their part are slips of a sensor and go out."""
import glob, json, os, sys
import numpy as np, pandas as pd
OUT = ('Virheellinen arvo', 'Todennäköisesti virheellinen arvo', 'Kuiva', 'Jäässä')


def load(D):
    st = [s for s in json.load(open(D + '/stations.json'))['payload'][0]['values'] if s['korkeusCount']]; W = json.load(open(D + '/wells.json')); of = {i.strip(): s['code'] for s in st for i in (s['linkedSiteLegacyIds'] or '').split(',')}
    return st, W, of


if __name__ == '__main__':
    D, out = sys.argv[1:3]; st, W, of = load(D); L, WAIT, N = [], [], dict(raw=0, marked=0, datum=0, lone=0, far=0, waiting=0, days=0, jumps=0)
    for f in glob.glob(D + '/levels/*.csv'):
        i = os.path.basename(f)[:-4]; q = pd.read_csv(f, dtype={'flag': str, 'datum': str}); N['raw'] += len(q); k = q.flag.isin(OUT); N['marked'] += int(k.sum()); q = q[~k]; k = q.datum == 'N2000'; N['datum'] += int((~k).sum()); q = q[k]
        if not len(q): continue
        d = (q.groupby(q.time.str[:10])["level"].mean() * 100).sort_index(); d.index = pd.to_datetime(d.index); d = d[(d.index.year >= 1900) & (d.index <= '2026-12-31')]
        while len(d) > 2:                     # lone slips
            v, t = d.values, d.index.values.astype('datetime64[D]').astype(int); a, b = v[1:-1] - v[:-2], v[1:-1] - v[2:]; bad = (np.minimum(abs(a), abs(b)) > 100) & (a * b > 0) & (t[1:-1] - t[:-2] <= 60) & (t[2:] - t[1:-1] <= 60)
            if not bad.any(): break
            N['lone'] += int(bad.sum()); d = d[np.r_[True, ~bad, True]]
        if len(d) > 10 and d.index[-1] >= pd.Timestamp('2026-01-01') and abs(d.iloc[-1] - d.iloc[-2]) > 100 and not d.iloc[:-1].min() - 50 <= d.iloc[-1] <= d.iloc[:-1].max() + 50: WAIT.append((of[str(W[i]['legacy_id'])], i, str(d.index[-1])[:10], round(d.iloc[-1] - d.iloc[-2]))); N['waiting'] += 1; d = d[:-1]
        if not len(d): continue
        v, t = d.values, d.index.values.astype('datetime64[D]').astype(int); p = np.zeros(len(v), int); last = 0
        for j in np.flatnonzero(abs(np.diff(v)) > 300) + 1:
            a, b = v[last:j][t[last:j] >= t[j - 1] - 365], v[j:][t[j:] <= t[j] + 365]
            if min(len(a), len(b)) >= 5 and abs(np.median(a) - np.median(b)) > 300: p[j:] += 1; last = j
        k = abs(v - pd.Series(v).groupby(p).transform('median').values) <= 1000; N['far'] += int((~k).sum()); d, p = d[k], p[k]; N['days'] += len(d); N['jumps'] += int(p.max())
        m = pd.DataFrame(dict(cm=d.values, part=p, year=d.index.year, month=d.index.month)).groupby(['part', 'year', 'month']).cm.agg(['mean', 'size']).reset_index()
        L.append(m.assign(station=of[str(W[i]['legacy_id'])], well=i))
    M = pd.concat(L).rename(columns={'mean': 'cm', 'size': 'days'})[['station', 'well', 'part', 'year', 'month', 'cm', 'days']]; M['cm'] = M.cm.round(1); M.to_csv(out, index=False, lineterminator='\n')
    print('waiting:', *WAIT, sep='\n  '); print(N, len(M), 'months,', M.well.nunique(), 'wells,', M.station.nunique(), 'stations')
