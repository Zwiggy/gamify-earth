"""Strikes for the sharp map (tools/make_fine.py) from DMI's yearly files, for Denmark or the Netherlands.
usage: python3 sharp.py W,S,E,N OUT.csv 2007 2008 ...      ($DMI_BULK: the folder where fetch.py keeps the yearly files)
DMI states no position error, but it lists the sensors that heard each flash. Compared with Sweden's network, flashes placed by only two
sensors are about 4 km off in the middle; the others 0.2 to 2 km, depending on the year (quality.md). So error_km here is OUR estimate:
4 for two sensors and 1.5 for three or more. Ground flashes only."""
import json, os, sys, zipfile
W, S, E, N = map(float, sys.argv[1].split(','))
n = 0
with open(sys.argv[2], 'w') as o:
    o.write('time_utc,lat,lon,kind,peak_current_ka,error_km\n')
    for y in sys.argv[3:]:
        with zipfile.ZipFile(f"{os.environ['DMI_BULK']}/{y}.zip") as z:
            for name in sorted(z.namelist()):
                for line in z.read(name).splitlines():
                    if not line.strip():
                        continue
                    e = json.loads(line); p = e['properties']; lon, lat = e['geometry']['coordinates'][:2]
                    if p.get('type') in (0, 1) and W <= lon <= E and S <= lat <= N:
                        o.write(f"{p['observed'][:19]}Z,{lat:.4f},{lon:.4f},ground,,{1.5 if len((p.get('sensors') or '').split(',')) > 2 else 4}\n"); n += 1
print('ground flashes', n)
