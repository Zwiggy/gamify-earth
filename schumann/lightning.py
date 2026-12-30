"""World lightning by month, and as the Spanish station should hear it. Usage: lightning.py wglc_timeseries_05m_monthly.nc OUT.csv
World and regions: strokes a day. heard_ns, heard_ew: each square's strokes times how loud the first note from there is at the
station: sin2 of the angle around the Earth, split between the two coils by direction. A wave from the west or east moves the
north-south coil, one from the south or north the east-west coil."""
import sys, csv, h5py, numpy as np
h = h5py.File(sys.argv[1]); la, lo = h['lat'][:], h['lon'][:]
A = 6371.0088**2*np.radians(1/12)*(np.sin(np.radians(la + 1/24)) - np.sin(np.radians(la - 1/24)))
f0, l0 = np.radians(37.03), np.radians(-3.32)
F, G = np.meshgrid(np.radians(la.reshape(180, 12).mean(1)), np.radians(lo.reshape(360, 12).mean(1)), indexing='ij'); d = G - l0
cosq = np.sin(f0)*np.sin(F) + np.cos(f0)*np.cos(F)*np.cos(d); s2 = 1 - cosq**2
az = np.arctan2(np.sin(d)*np.cos(F), np.cos(f0)*np.sin(F) - np.sin(f0)*np.cos(F)*np.cos(d))
R = {'americas': (-170, -30), 'africa_europe': (-30, 60)}; x = np.degrees(G); out = []
for i in range(38, 86):
    c = h['density'][i]; b = (np.where(c < 0, 0, c)*A[:, None]).reshape(180, 12, 360, 12).sum((1, 3)); w = b.sum()
    r = [b[(x >= p) & (x < q)].sum() for p, q in R.values()]
    out.append([f'{2010 + i//12}-{i % 12 + 1:02d}'] + [round(float(v)) for v in (w, *r, w - sum(r), (b*s2*np.sin(az)**2).sum(), (b*s2*np.cos(az)**2).sum())])
with open(sys.argv[2], 'w', newline='') as o:
    c = csv.writer(o, lineterminator='\n'); c.writerow('month world americas africa_europe asia_oceania heard_ns heard_ew'.split()); c.writerows(out)
print(out[0], out[-1])
