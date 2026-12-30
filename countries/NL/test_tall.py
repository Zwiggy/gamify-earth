"""Netherlands: do tall structures get more ground flashes than chance? All 14 places of 150 m or more in OpenStreetMap.
usage: python3 test_tall.py strokes.csv      (from ../DK/sharp.py 3,50.6,7.5,53.9 OUT.csv YEARS...)
Flashes near each place are counted, then each day's flashes are moved together 3-8 km in a random direction and counted again, 1,000
times. This is local, so it does not matter that the network sees some parts of the country better than others. Range: storm days resampled."""
import csv, sys
import numpy as np
T = [('Gerbrandytoren', 367, 52.01005, 5.05355), ('Smilde', 303, 52.90279, 6.40354), ('Cabauw', 213, 51.97027, 4.92620), ('Pernis east', 213, 51.88398, 4.36503),
     ('Pernis west', 213, 51.88012, 4.33537), ('Waalhaven', 207, 51.87567, 4.44849), ('Lelystad', 190, 52.52615, 5.43784), ('Geertruidenberg', 175, 51.70951, 4.84390),
     ('Maasvlakte', 171, 51.95899, 4.02666), ('Roermond', 160, 51.18394, 5.97565), ('Rotterdam', 158, 51.92446, 4.47247), ('Zwolle', 155, 52.51175, 6.07336),
     ('Amsterdam Rembrandttoren', 150, 52.34512, 4.91706), ('Emmaberg', 150, 50.87507, 5.84661)]
R = [(float(r['lat']), float(r['lon']), r['time_utc'][:10]) for r in csv.DictReader(open(sys.argv[1])) if r['kind'] == 'ground' and float(r['error_km'] or 0) < 2]
lat, lon = (np.array([r[k] for r in R]) for k in (0, 1)); day = np.unique([r[2] for r in R], return_inverse=True)[1]
rng = np.random.default_rng(1); KM = (.3, .5, 1, 2, 3); obs = np.zeros((len(T), 5)); null = np.zeros((1000, len(T), 5)); near = []
for i, (n, h, a, o) in enumerate(T):
    x, y = (lon - o) * 111.19 * np.cos(np.radians(a)), (lat - a) * 111.19; k = np.hypot(x, y) < 11.1; x, y = x[k], y[k]; u, d = np.unique(day[k], return_inverse=True)
    obs[i] = [(np.hypot(x, y) <= r).sum() for r in KM]
    for q in range(1000):
        t, s = rng.uniform(0, 2 * np.pi, len(u)), rng.uniform(3, 8, len(u)); w = np.hypot(x + (s * np.cos(t))[d], y + (s * np.sin(t))[d]); null[q, i] = [(w <= r).sum() for r in KM]
    near.append((day[k], np.hypot(x, y)))
print('flashes', len(R), 'days', day.max() + 1)
for i, t in enumerate(T):
    print(f'| {t[0]} | {t[1]} | ' + ' | '.join(f'{obs[i, k]:.0f} / {null[:, i, k].mean():.1f}' for k in (1, 2, 3)) + ' |')
nd = day.max() + 1
for lab, sel in (('all 14', list(range(14))), ('300 m and more', [0, 1]), ('150 to 213 m', list(range(2, 14)))):
    for k, r in enumerate(KM):
        o = obs[sel, k].sum(); z = null[:, sel, k].sum(1); C = sum(np.bincount(near[i][0], near[i][1] <= r, nd) for i in sel)
        b = np.array([rng.poisson(1, nd) @ C for _ in range(1000)]) / z.mean()
        print(f'| {lab} | {r} km | {o:.0f} | {z.mean():.1f} | {o / z.mean():.2f} | {np.percentile(b, 2.5):.2f}-{np.percentile(b, 97.5):.2f} | {(z >= o).sum()} of 1000 |')
