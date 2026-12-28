"""Compare busiest days with 6-hour queries; check network during quiet days.
Usage: FMI_CACHE=/path/cache python3 countries/LV/check.py /path/strokes-*.csv
Runs sequentially; does not re-fetch an identical cached window.
"""
from collections import Counter
from datetime import datetime, timedelta, timezone
import csv
import sys
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import HTTPError
import time
import xml.etree.ElementTree as ET
from fetch import get, stamp

days=Counter()
quiet=[]
for p in sys.argv[1:]:
    with open(p) as f:
        counts=Counter(r['time_utc'][:10] for r in csv.DictReader(f))
    days.update(counts)
    year=int(p.split('-')[-1][:4])
    a=datetime(year,5,1,tzinfo=timezone.utc)
    # pick midpoint of first five consecutive days with no box records
    for i in range(149):
        d=a+timedelta(days=i)
        if all(not counts[(d+timedelta(days=j)).date().isoformat()] for j in range(5)):
            quiet.append(d+timedelta(days=2))
            break
for day, original in days.most_common(3):
    a=datetime.fromisoformat(day).replace(tzinfo=timezone.utc)
    count=sum(len(get((a+timedelta(hours=h),a+timedelta(hours=h+6)))) for h in range(0,24,6))
    print('busy',day,'original',original,'partitioned',count,flush=True)

for a in quiet:
    url='https://opendata.fmi.fi/wfs?'+urlencode({
        'service':'WFS','version':'2.0.0','request':'getFeature',
        'storedquery_id':'fmi::observations::lightning::multipointcoverage',
        'starttime':stamp(a),'endtime':stamp(a+timedelta(days=1,seconds=-1)),
        'bbox':'19,59.5,31.6,70.1'})
    for k in range(3):
        try:
            with urlopen(url,timeout=90) as response:
                root=ET.fromstring(response.read())
            if not root.tag.endswith('}FeatureCollection'):
                raise ValueError('Not FeatureCollection')
            p=root.find('.//{http://www.opengis.net/gmlcov/1.0}positions')
            print('quiet',a.date(),'Finland box',len((p.text or '').split())//3 if p is not None else 0,flush=True)
            break
        except (OSError,ValueError,ET.ParseError):
            if k==2: raise
            time.sleep(15*(k+1))
