"""Estonia's sea temperatures from EMODnet Chemistry Baltic profiles (EUT_BALTIC_PROFILES, ERDDAP).
Licence CC BY 4.0 with mandatory citation (see source.json): "This resource was generated in the framework
of EMODnet Chemistry, under the support of DG MARE Call for Tender CINEA/2024/OP/0006/European Marine
Observation and Data Network (EMODnet) - Lot 4 - Chemistry". DOI 10.13120/a054c4a1-2bbe-4b85-858a-23dbffe55ff2.
usage: python3 sea/EE/fetch_emodnet.py EMODNET.csv   standard library only; one request, retried.
Downloads the box 57-60.5N, 20.5-30.5E, depth <= 1 m, then keeps what is Estonia's water: not on land in
the repo outline, and nearer Estonia's coast than Finland's, Latvia's, Russia's or Sweden's
(data/borders.json). One row per dataset (LOCAL_CDI_ID) and day, the shallowest value, exact duplicates
removed. No quality flag is in this download, so temp_qc is left empty. These profiles overlap the
SeaDataCloud aggregation (same SeaDataNet holdings); merge_profiles.py removes the overlap."""
import csv, json, math, os, sys, time, urllib.request, collections
URL = ('https://erddap.emodnet-chemistry.eu/erddap/tabledap/EUT_BALTIC_PROFILES.csv?'
       'time,latitude,longitude,depth,ITS_90_water_temperature,EDMO_code,LOCAL_CDI_ID,Station'
       '&latitude%3E=57&latitude%3C=60.5&longitude%3E=20.5&longitude%3C=30.5&depth%3C=1'
       '&ITS_90_water_temperature!=NaN')
HERE = os.path.dirname(os.path.abspath(__file__))
def download():
    for k in range(5):
        try:
            req = urllib.request.Request(URL, headers={'User-Agent': 'gamify-earth fetch'})
            return urllib.request.urlopen(req, timeout=900).read().decode()
        except Exception as e:
            if k == 4: raise RuntimeError(f'ERDDAP: {e}')
            time.sleep(10 * (k + 1))
def main():
    lines = download().splitlines(); rows = list(csv.DictReader([lines[0]] + lines[2:]))  # skip ERDDAP units row
    borders = json.load(open(os.path.join(HERE, '..', '..', 'data', 'borders.json'), encoding='utf-8'))
    countries = ['EE', 'FI', 'LV', 'RU', 'SE']
    segs = {c: [(ring[i], ring[i + 1]) for ring in borders[c]['rings'] for i in range(len(ring) - 1)
                if 19 < ring[i][0] < 32 and 56 < ring[i][1] < 62] for c in countries}
    rings = [ring for c in countries for ring in borders[c]['rings']
             if min(q[0] for q in ring) < 31 and max(q[0] for q in ring) > 20
             and min(q[1] for q in ring) < 61 and max(q[1] for q in ring) > 57]
    def on_land(lon, lat):
        for ring in rings:
            inside = False
            for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
                if (y1 > lat) != (y2 > lat) and lon < (x2 - x1) * (lat - y1) / (y2 - y1) + x1: inside = not inside
            if inside: return True
        return False
    def nearest(lon, lat):
        kx = 111.32 * math.cos(math.radians(lat)); ky = 110.57; best = (1e9, '')
        for c in countries:
            for (x1, y1), (x2, y2) in segs[c]:
                ax, ay, bx, by = x1 * kx, y1 * ky, x2 * kx, y2 * ky
                dx, dy = bx - ax, by - ay; L = dx * dx + dy * dy
                t = 0 if not L else max(0, min(1, ((lon * kx - ax) * dx + (lat * ky - ay) * dy) / L))
                d = math.hypot(lon * kx - (ax + t * dx), lat * ky - (ay + t * dy))
                if d < best[0]: best = (d, c)
        return best
    kept = []
    for r in rows:
        if not r['time']: continue
        lon, lat = float(r['longitude']), float(r['latitude'])
        if on_land(lon, lat): continue
        d, c = nearest(lon, lat)
        if c != 'EE': continue
        kept.append(dict(station_id=r['LOCAL_CDI_ID'], time=r['time'], latitude=lat, longitude=lon,
                         depth=round(float(r['depth']), 3), temp=round(float(r['ITS_90_water_temperature']), 3),
                         temp_qc='', type='', dist_ee_km=round(d, 1),
                         source='EMODnet Chemistry Baltic profiles, profile'))
    by = collections.defaultdict(list)
    for r in kept: by[(r['station_id'], r['time'][:10])].append(r)
    shallow = [min(v, key=lambda r: float(r['depth'])) for v in by.values()]
    seen = set(); out = []
    for r in sorted(shallow, key=lambda r: r['time']):
        k = (r['time'], r['latitude'], r['longitude'], r['depth'], r['temp'])
        if k in seen: continue
        seen.add(k); out.append(r)
    with open(sys.argv[1], 'w', newline='', encoding='utf-8') as o:
        w = csv.DictWriter(o, fieldnames=list(out[0]), lineterminator='\n'); w.writeheader(); w.writerows(out)
    print(len(rows), 'in the box,', len(kept), 'Estonia water,', len(out), 'after dataset-day and exact dedup')
if __name__ == '__main__':
    main()
