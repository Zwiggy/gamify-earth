"""Merge Estonia's two profile downloads without counting the same cast twice.
usage: python3 sea/EE/merge_profiles.py SDC.csv EMODNET.csv PROFILES.csv   standard library only.
Both aggregations draw on the same SeaDataNet holdings, so an EMODnet value on the same day, within
2 km of a SeaDataCloud value and within 0.11 degrees C of it, is the same cast seen again and is
dropped; the SeaDataCloud row (which carries a quality flag) is kept. Everything else is kept."""
import csv, math, sys, collections
def distkm(a, b, c, d):
    return math.hypot((a - c) * 111.32 * math.cos(math.radians(b)), (b - d) * 110.57)
sdc = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
emod = list(csv.DictReader(open(sys.argv[2], encoding='utf-8')))
byday = collections.defaultdict(list)
for s in sdc: byday[s['time'][:10]].append(s)
new = []
for r in emod:
    lat, lon, temp = float(r['latitude']), float(r['longitude']), float(r['temp'])
    if any(distkm(lat, lon, float(s['latitude']), float(s['longitude'])) <= 2
           and abs(temp - float(s['temp'])) <= 0.11 for s in byday.get(r['time'][:10], [])):
        continue
    new.append(r)
out = sorted(sdc + new, key=lambda r: r['time'])
with open(sys.argv[3], 'w', newline='', encoding='utf-8') as o:
    w = csv.DictWriter(o, fieldnames=list(out[0]), lineterminator='\n'); w.writeheader(); w.writerows(out)
print(len(sdc), 'SeaDataCloud +', len(new), 'new EMODnet (', len(emod) - len(new), 'overlap dropped ) =', len(out))
