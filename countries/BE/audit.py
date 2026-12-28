"""Summarise fetch completeness and detection coverage using local files only.

Run from any directory:
python3 audit.py /path/to/cache regional2024.csv regional2025.csv belgian.csv
The two regional files must be from 2024/2025-05-01 through 10-01.
"""
import collections
import csv
import datetime as dt
import hashlib
import json
from pathlib import Path
import sys
from urllib.parse import urlencode
from fetch import BASE, TILES, dates

def audit(cache):
    pages = []
    all_ids = set()
    used = collections.defaultdict(set)
    for year in (2024, 2025):
        for a, b in dates(dt.date(year,5,1),dt.date(year,10,1)):
            for bbox in TILES:
                url = BASE + '?' + urlencode({'bbox':bbox,'datetime':a.isoformat()+'T00:00:00Z/'+b.isoformat()+'T00:00:00Z','limit':50000})
                seen = set()
                while url:
                    assert url not in seen
                    seen.add(url)
                    page = json.loads((cache / (hashlib.sha256(url.encode()).hexdigest()+'.json')).read_bytes())
                    features = page['features']
                    assert page['numberReturned'] == len(features)
                    pages.append(len(features))
                    for f in features:
                        lon, lat = f['geometry']['coordinates']
                        owner = TILES[0] if lon < 3 else TILES[1] if lat < 50.6 else TILES[2]
                        p = f['properties']
                        if not (2.3 <= lon <= 6.6 and 49.3 <= lat <= 51.7 and owner == bbox and a.isoformat() <= p['observed'][:10] < b.isoformat()):
                            continue
                        assert f['id'] not in all_ids
                        all_ids.add(f['id'])
                        used[year].update(p['sensors'].split(','))
                    nexts = [k['href'] for k in page['links'] if k['rel']=='next']
                    if not features:
                        break
                    assert nexts, 'Nonempty page without terminal or next link'
                    url = nexts[0]
    print('Pages:',len(pages),'terminal empty:',pages.count(0),'max page size:',max(pages),'distinct selected IDs:',len(all_ids))
    print('Contributing sensor IDs:', {y:sorted(s) for y,s in used.items()})

def summary(label, rows):
    for year in (2024, 2025):
        selected = [r for r in rows if r['time_utc'].startswith(str(year))]
        days = collections.Counter(r['time_utc'][:10] for r in selected)
        months = collections.Counter(r['time_utc'][:7] for r in selected)
        longest = run = 0
        start = None
        best = None
        for i in range(153):
            d = (dt.date(year,5,1)+dt.timedelta(days=i)).isoformat()
            if d not in days:
                if not run:
                    start=d
                run+=1
                if run>longest:
                    longest,best=run,start
            else:
                run=0
        print(label,year,len(selected),dict(collections.Counter(r['kind'] for r in selected)),
              'active days',len(days),'max day',days.most_common(1),'months',sorted(months.items()),
              'longest zero-detection interval',longest,best)

if __name__ == '__main__':
    audit(Path(sys.argv[1]))
    summary('Regional',[r for p in sys.argv[2:4] for r in csv.DictReader(open(p))])
    summary('Belgium',list(csv.DictReader(open(sys.argv[4]))))
