"""Draw schumann/one-day.png from spectra of one day at the Sierra Nevada station, Spain (15 July 2013, 48 files of one hour).
usage: python3 one-day.py day.npz        (needs numpy, matplotlib)
Data: Four-year measurements from Sierra Nevada ELF station, https://zenodo.org/records/6348930, CC BY 4.0."""
import os, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D = np.load(sys.argv[1]); fr = D['fr']; q = (fr > 5.5) & (fr < 25)
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'font.size': 12})
f, a = plt.subplots(figsize=(11, 6), facecolor='#0d1117'); a.set_facecolor('#0d1117')
for k, n, c in (('ns', 'Coil pointing north-south', '#7dffb0'), ('ew', 'Coil pointing east-west', '#ffc06b')):
    m = np.log10(D[k].mean(0)); m = np.convolve(m, np.ones(5) / 5, 'same')[q]; x = fr[q]
    a.plot(x, m - np.polyval(np.polyfit(x, m, 1), x), color=c, lw=2, label=n)     # the coil's own slope is taken out with a straight line
for h, n in ((7.9, 'First note\n7.9 Hz'), (14.1, 'Second\n14.1 Hz'), (20.4, 'Third\n20.4 Hz')):
    a.axvline(h, color='#5b6775', lw=1, ls='--', zorder=0); a.text(h, 1.03, n, fontsize=12, ha='center', transform=a.get_xaxis_transform())
for h, n in ((15.0, 'narrow line,\nprobably man-made'), (16.7, 'narrow line,\nprobably man-made')):
    a.annotate(n, (h, .72 if h < 16 else .42), xytext=(h + .25, .8 if h < 16 else .5), xycoords=a.get_xaxis_transform(), fontsize=10, color='#ff8f8f')
a.set_xlabel('Frequency, Hz'); a.set_ylabel('Strength (log scale, slope removed)'); a.set_yticks([]); a.set_title("The Earth's own hum, heard in Spain on 15 July 2013", fontsize=15, pad=48); a.legend(facecolor='#121922', edgecolor='#3a4552', labelcolor='#e6edf3', loc='lower left')
for s in a.spines.values(): s.set_color('#3a4552')
f.text(.5, .01, 'Data: Sierra Nevada ELF station, University of Granada, CC BY 4.0, processed.', ha='center', fontsize=9, color='#9aa7b4'); f.tight_layout(rect=(0, .03, 1, 1)); f.savefig(os.path.dirname(os.path.abspath(__file__)) + '/one-day.png', dpi=110, facecolor=f.get_facecolor())
