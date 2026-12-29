"""Exploratory positive control using documented tall UK broadcast structures.

Run: python3 countries/GB/second-map/test_masts.py path/to/strokes.csv
Uses unclassified Irish observations west of 5°W and DMI ground observations
east of 5°W. Includes observations across the Irish border to avoid
artificial loss at the national boundary. Requires numpy. No downloads.
"""
import csv
import sys
import numpy as np

MASTS = [
    ('Strabane', 54.7994, -7.3886, 305.5),
    ('Black Mountain', 54.5869, -6.0222, 228.6),
    ('Emley Moor', 53.611944, -1.664444, 319.0),
    ('Belmont', 53.335861, -0.172, 351.7),
    ('Durris', 57.0001, -2.389, 306.6),
]
SEED = 20261228
REPEATS = 5000


def main(path):
    rows = [r for r in csv.DictReader(open(path)) if r['kind'] != 'cloud']
    lat = np.array([float(r['lat']) for r in rows])
    lon = np.array([float(r['lon']) for r in rows])
    day = np.array([r['time_utc'][:10] for r in rows])
    rng = np.random.default_rng(SEED)
    for name, la, lo, height in (MASTS[:2] if '--irish-only' in sys.argv else MASTS):
        x = (lon - lo) * 111.2 * np.cos(np.radians(la))
        y = (lat - la) * 111.2
        # Only events < 11 km can enter a <=3 km circle after a <=8 km shift.
        local = (np.hypot(x, y) <= 11) & ((lon < -5) if lo < -5 else (lon >= -5))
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
