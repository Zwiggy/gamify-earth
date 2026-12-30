"""Draw schumann/months.png: hum and lightning, month by month. Usage: months.py hum.csv lightning.csv"""
import sys, os, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = pd.read_csv(sys.argv[1]); L = pd.read_csv(sys.argv[2]).set_index('month').world; H['month'] = H.day.str[:7]; n = H.groupby('month').day.nunique(); H = H[H.month.isin(n[n >= 3].index)]
h = H.groupby(['month', 'coil', 'hour_utc']).first_note.median().groupby(['month', 'coil']).mean().unstack().sum(axis=1); w = L[h.index]; m = np.array([int(k[5:]) for k in h.index]); t = np.arange(len(h)) - len(h)/2
C = np.column_stack([m == k for k in range(1, 13)] + [t]).astype(float); clean = lambda y: 100*(np.exp(np.log(y) - C @ np.linalg.lstsq(C, np.log(y), rcond=None)[0]) - 1)
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'font.size': 12, 'axes.edgecolor': '#3a4552'})
f, A = plt.subplots(2, 1, figsize=(11, 8), sharex=True, facecolor='#0d1117'); X = pd.to_datetime(h.index)
for a, T, q in ((A[0], 'As measured: share of the average, %', lambda y: 100*y/y.mean()), (A[1], 'Seasons and trend taken out: difference, %', clean)):
    a.set_facecolor('#0d1117'); a.plot(X, np.asarray(q(h)), color='#7dffb0', lw=2, marker='o', ms=4, label="The Earth's hum, first note, in Spain"); a.plot(X, np.asarray(q(w)), color='#e8a04c', lw=2, marker='o', ms=4, label='Lightning of the whole world'); a.set_title(T, loc='left', fontsize=12); a.grid(color='#222c37', lw=.7); a.axhline(0 if q is clean else 100, color='#5b6775', lw=1)
    for s in a.spines.values(): s.set_color('#3a4552')
A[0].legend(facecolor='#121922', edgecolor='#3a4552', labelcolor='#e6edf3', loc='lower left', ncol=2, fontsize=11); A[0].set_ylim(35, 150); f.suptitle("Does the Earth's hum follow the world's lightning?", fontsize=16)
f.text(.5, .01, 'Hum: Sierra Nevada ELF station, University of Granada, CC BY 4.0. Lightning: WGLC, Kaplan and Lau, CC BY-SA 4.0. Both processed. Four days stand for each month.', ha='center', fontsize=9, color='#9aa7b4'); f.tight_layout(rect=(0, .03, 1, 1)); f.savefig(os.path.dirname(os.path.abspath(__file__)) + '/months.png', dpi=110, facecolor='#0d1117')
