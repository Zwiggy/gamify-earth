"""World lightning on each sampled day, and as the Spanish station should hear it (see lightning.py). Usage: lightning-daily.py wglc_timeseries_30m_daily.nc hum.csv OUT.csv
Also the same dates one year later and earlier, for the check that should fail."""
import sys, csv, h5py, numpy as np, datetime as D
h = h5py.File(sys.argv[1]); la, lo = h['lat'][:], h['lon'][:]; t = h['time'][:]; unit = h['time'].attrs['units'].decode(); print(unit, h['density'].shape, h['density'].attrs['units'], t[:2])
A = 6371.0088**2*np.radians(.5)*np.abs(np.sin(np.radians(la + .25)) - np.sin(np.radians(la - .25)))
f0, l0 = np.radians(37.03), np.radians(-3.32); F, G = np.meshgrid(np.radians(la), np.radians(lo), indexing='ij'); d = G - l0
s2 = 1 - (np.sin(f0)*np.sin(F) + np.cos(f0)*np.cos(F)*np.cos(d))**2; az = np.arctan2(np.sin(d)*np.cos(F), np.cos(f0)*np.sin(F) - np.sin(f0)*np.cos(F)*np.cos(d))
W = [np.ones_like(s2), s2*np.sin(az)**2, s2*np.cos(az)**2, (G > np.radians(-170)) & (G < np.radians(-30)), (G >= np.radians(-30)) & (G < np.radians(60))]
W = [w*A[:, None] for w in W]; z = D.date.fromisoformat(unit.split()[2]); at = {z + D.timedelta(int(np.floor(q))): i for i, q in enumerate(t)}
def read(day):
    if day not in at: return [''] * 5
    b = h['density'][at[day]]; b = np.where(b < 0, 0, b); return [round(float((b*w).sum())) for w in W]
def year(day, k): return day.replace(year=day.year + k)
days = sorted({r['day'] for r in csv.DictReader(open(sys.argv[2]))})
with open(sys.argv[3], 'w', newline='') as o:
    c = csv.writer(o, lineterminator='\n'); c.writerow('day world heard_ns heard_ew americas africa_europe world_year_later world_year_earlier'.split())
    for s in days: q = D.date.fromisoformat(s); c.writerow([s, *read(q), read(year(q, 1))[0], read(year(q, -1))[0]])
print(len(days), 'days')
