"""Exploratory positive control using the two tallest Dutch broadcast towers
and KNMI's Cabauw meteorological mast. Run:
python3 countries/NL/test_masts.py path/to/strokes.csv
Ground observations only, including those outside the Dutch border.
Requires NumPy. No downloads.
"""
import csv
import sys
import numpy as np

MASTS = [
    ('Gerbrandy', 52.0100667, 5.0535750, 366.8),
    ('Smilde', 52.902722, 6.4033972, 303.5),
    ('Cabauw', 51.9702944, 4.9262361, 213),
]
SEED = 20261228
REPEATS = 5000


def main(path):
    rows = [r for r in csv.DictReader(open(path)) if r['kind'] == 'ground']
    lat = np.array([float(r['lat']) for r in rows])
    lon = np.array([float(r['lon']) for r in rows])
    day = np.array([r['time_utc'][:10] for r in rows])
    rng = np.random.default_rng(SEED)
    for name, la, lo, height in MASTS:
        x = (lon - lo) * 111.2 * np.cos(np.radians(la))
        y = (lat - la) * 111.2
        # Only events < 11 km can enter a <=3 km circle after a <=8 km shift.
        local = (np.hypot(x, y) <= 11)
        x, y, d = x[local], y[local], day[local]
        print(f'{name} ({height} m): {len(x)} observations within 11 km, {len(set(d))} UTC dates')
        near = np.hypot(x,y)
        count = np.array([(near <= r).sum() for r in (1,3)])
        controls = np.empty((REPEATS,2), dtype=int)
        for i in range(REPEATS):
            # One displacement per storm day preserves within-day clustering.
            days, groups = np.unique(d, return_inverse=True)
            theta = rng.uniform(0, 2*np.pi, len(days))
            radius = rng.uniform(3, 8, len(days))
            dist = np.hypot(x + (radius*np.cos(theta))[groups], y + (radius*np.sin(theta))[groups])
            controls[i] = [(dist <= r).sum() for r in (1,3)]
        for j, r in enumerate((1,3)):
            mean = controls[:,j].mean()
            lower, upper = np.quantile(controls[:,j], [.025,.975])
            p = (1 + (controls[:,j] >= count[j]).sum()) / (1 + REPEATS)
            print(f'  {r} km: observed {count[j]}, null mean {mean:.3f}, 95% predictive interval {lower:.0f}–{upper:.0f}, upper-tail p={p:.4f}')
if __name__ == '__main__':
    main(sys.argv[1])
