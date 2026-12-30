"""Strength of the first Schumann note in every sampled half hour. Usage: hum.py FOLDER_OF_PIECES OUT.csv
A piece is YYMMDDHH_coil.i2: 256 samples a second, 16-bit, coil 0 north-south, 1 east-west (Sierra Nevada, CC BY 4.0)."""
import sys, os, csv, numpy as np
from concurrent.futures import ThreadPoolExecutor
n = 2560; w = np.hanning(n); f = np.fft.rfftfreq(n, 1/256); D = sys.argv[1]
def band(p, a, b): return float(p[(f >= a) & (f <= b)].sum() * .1)
def one(q):
    x = np.fromfile(os.path.join(D, q), '<i2').astype(float); clip = float(np.mean(np.abs(x) >= 32700)); x = x[:len(x)//n*n].reshape(-1, n); x = x - x.mean(1)[:, None]
    p = np.median(np.abs(np.fft.rfft(x*w, axis=1))**2, 0) / (256 * (w**2).sum())
    k = (f >= 6.5) & (f <= 9.5); return ['20'+q[:2]+'-'+q[2:4]+'-'+q[4:6], int(q[6:8]), int(q[9]), band(p, 6.5, 9.5), band(p, 12.5, 14.8), band(p, 25, 31), float(f[k][np.argmax(np.convolve(p, np.ones(5)/5, 'same')[k])]), round(clip, 5)]
L = sorted(q for q in os.listdir(D) if q.endswith('.i2') and os.path.getsize(os.path.join(D, q)) == 921600)
with ThreadPoolExecutor(4) as X: R = list(X.map(one, L))
with open(sys.argv[2], 'w', newline='') as o: c = csv.writer(o, lineterminator='\n'); c.writerow('day hour_utc coil first_note second_note noise_25_31 peak_hz clipped'.split()); c.writerows([[*r[:3], *('%.5g' % v for v in r[3:6]), round(r[6], 1), r[7]] for r in R])
print(len(R), 'pieces', len({r[0] for r in R}), 'days')
