"""DMI triangulated lightning observations, CC BY 4.0 (processed).
Usage: python3 fetch.py 2025-05-01 2025-10-01 strokes.csv
UTC start inclusive/end exclusive. DMI_CACHE stores unchanged source JSON.
One row per triangulated observation, not expanded by reported stroke multiplicity.
"""
import csv
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlencode, urlparse
from urllib.request import urlopen, Request
from urllib.error import HTTPError

BASE = 'https://opendataapi.dmi.dk/v2/lightningdata/collections/observation/items'
# Reuse the exact Dutch query/cache for the northern/eastern portion.
# Only two complementary tiles are new downloads for the same seasons.
TILES = ('2.3,49.3,3,51.7', '3,49.3,6.6,50.6', '3,50.6,7.5,53.9')
HEADER = 'time_utc,lat,lon,kind,peak_current_ka,error_km'.split(',')


def get(url):
    if urlparse(url).netloc != urlparse(BASE).netloc:
        raise ValueError('unexpected pagination host')
    cache = Path(os.environ.get('DMI_CACHE', 'work/dmi-cache'))
    cache.mkdir(parents=True, exist_ok=True)
    file = cache / (hashlib.sha256(url.encode()).hexdigest() + '.json')
    if file.exists():
        return json.loads(file.read_bytes())
    for i in range(3):
        try:
            with urlopen(Request(url, headers={'User-Agent':'gamify-earth-research/1.0'}), timeout=120) as response:
                raw = response.read()
            data = json.loads(raw)
            if data.get('type') != 'FeatureCollection':
                raise ValueError('Unexpected response')
            file.write_bytes(raw)
            time.sleep(0.5)
            return data
        except HTTPError as exc:
            if exc.code in (400,401,403,404) or i == 2:
                raise
            time.sleep(15*(i+1))
        except (OSError, ValueError):
            if i == 2:
                raise
            time.sleep(15*(i+1))


def dates(start,end):
    while start < end:
        stop = min(end, start + dt.timedelta(days=14))
        yield start, stop
        start = stop


def segment(period):
    start,end,bbox = period
    a = start.isoformat() + 'T00:00:00Z'
    b = end.isoformat() + 'T00:00:00Z'
    url = BASE + '?' + urlencode({'bbox':bbox,'datetime':a+'/'+b,'limit':50000})
    seen = set()
    rows = {}
    pages = 0
    while url:
        if url in seen:
            raise RuntimeError('pagination loop')
        seen.add(url)
        x = get(url)
        pages += 1
        if x['numberReturned'] != len(x['features']):
            raise ValueError('inconsistent response count')
        for f in x['features']:
            p = f['properties']
            observed = dt.datetime.fromisoformat(p['observed'].replace('Z','+00:00'))
            if not start <= observed.date() < end:
                continue
            lon,lat = f['geometry']['coordinates']
            if not (2.3 <= lon <= 6.6 and 49.3 <= lat <= 51.7):
                continue
            # Disjoint, half-open tile interiors prevent double counts.
            owner = TILES[0] if lon < 3 else TILES[1] if lat < 50.6 else TILES[2]
            if owner != bbox:
                continue
            kind = {0:'ground',1:'ground',2:'cloud'}.get(p['type'],'unknown')
            row = (observed.strftime('%Y-%m-%dT%H:%M:%SZ'), lat,lon,kind,p['amp'],'')
            key = f['id']
            if key in rows and rows[key] != row:
                raise ValueError('Conflicting duplicate ID')
            rows[key] = row
        nexts = [k['href'] for k in x['links'] if k['rel']=='next']
        if not x['features']:
            break
        url = nexts[0] if nexts else None
    print(start,end,bbox,'observations',len(rows),'pages',pages,file=sys.stderr,flush=True)
    return rows


def main():
    if len(sys.argv)!=4:
        raise SystemExit(__doc__)
    a,b = map(dt.date.fromisoformat,sys.argv[1:3])
    if b<=a:
        raise SystemExit('END must follow START')
    result={}
    with ThreadPoolExecutor(max_workers=2) as pool:
        for rows in pool.map(segment,((start,end,bbox) for start,end in dates(a,b) for bbox in TILES)):
            overlap=result.keys() & rows.keys()
            if overlap:
                raise ValueError('Duplicate IDs across non-overlapping windows')
            result.update(rows)
    target=Path(sys.argv[3]);tmp=target.with_suffix(target.suffix+'.partial')
    with tmp.open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(HEADER)
        w.writerows(sorted(result.values()))
    tmp.replace(target)

if __name__=='__main__':
    main()
