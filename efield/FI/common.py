"""Shared by tables.py and the tests: reads the daily files into one series of minutes, UTC, volts per metre."""
import pathlib
import numpy as np, pandas as pd
LAT, LON = 67.367, 26.629
# Harrison 2013, table 4: mean, four amplitudes (V/m), four phases (degrees)
CARNEGIE = {'DJF': (147.8, 26.2, 6.3, 1.3, 2.1, 200.5, 257.6, 190.1, 345.0), 'MAM': (125.9, 22.6, 4.2, 2.3, 2.3, 174.1, 243.0, 176.8, 343.4),
            'JJA': (102.5, 10.8, 12.8, 6.1, 1.3, 148.3, 167.5, 194.1, 86.7), 'SON': (126.4, 17.5, 7.4, 2.3, 1.1, 192.0, 241.9, 201.9, 331.6),
            'year': (132.2, 20.4, 6.1, 2.2, 1.6, 191.2, 239.2, 193.7, 344.1)}


def carnegie(k):
    """The ships' curve at the middle of each hour, as a share of its mean"""
    c, t = CARNEGIE[k], np.arange(24) + .5
    return 1 + sum(c[n] * np.sin(np.radians(15 * n * t + c[n + 4])) for n in (1, 2, 3, 4)) / c[0]


def minutes(folder):
    T, V = [], []
    for f in sorted(pathlib.Path(folder).glob('*_1minute.csv')):
        L = f.read_text(errors='replace').splitlines(); i = next(n for n, l in enumerate(L) if l.strip() == 'data')
        for l in L[i + 2:]:
            p = l.split(',')
            if len(p) > 6 and p[6].strip():
                T.append(f'{int(p[0]):04}-{int(p[1]):02}-{int(p[2]):02}T{int(p[3]):02}:{int(p[4]):02}'); V.append(float(p[6]))
    s = pd.Series(V, index=pd.DatetimeIndex(np.array(T, 'datetime64[s]'))).sort_index()
    return s[~s.index.duplicated()].asfreq('min')


def quiet(s):
    """Hourly means of the quiet hours: at least 50 minutes, all between 0 and 300 V/m"""
    g = s.resample('h'); return g.mean()[(g.count() >= 50) & (g.min() >= 0) & (g.max() <= 300)]


def strokes(path, a, b):
    """Ground strokes near the station: time in unix seconds and distance in km, sorted"""
    A = np.load(path, mmap_mode='r'); t = np.asarray(A[:, 2], float); w = (t >= a) & (t < b)
    la, lo, t = np.asarray(A[w, 0], float), np.asarray(A[w, 1], float), t[w]
    d = 2 * 6371 * np.arcsin(np.sqrt(np.sin(np.radians(la - LAT) / 2)**2 + np.cos(np.radians(LAT)) * np.cos(np.radians(la)) * np.sin(np.radians(lo - LON) / 2)**2))
    o = np.argsort(t); o = o[d[o] < 60]; return t[o], d[o]
