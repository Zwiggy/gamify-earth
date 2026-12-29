"""Combined UK observations, start inclusive/end exclusive (UTC).
Run: python3 fetch.py 2025-05-01 2025-10-01 strokes.csv
At 5°W partition the regional feeds: Met Éireann ATDnet to the west,
DMI ground/cloud observations east inclusive. No overlapping events.
MET_IE_CACHE and DMI_CACHE keep unchanged original responses off-repo.
"""
import csv
import datetime as dt
from pathlib import Path
import subprocess
import sys
import tempfile
from zoneinfo import ZoneInfo

HEADER = 'time_utc,lat,lon,kind,peak_current_ka,error_km'.split(',')
HERE = Path(__file__).resolve().parent


def main():
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    start,end = map(dt.date.fromisoformat,sys.argv[1:3])
    if end<=start:
        raise SystemExit('END must follow START')
    utc_start=dt.datetime.combine(start,dt.time.min,dt.timezone.utc)
    utc_end=dt.datetime.combine(end,dt.time.min,dt.timezone.utc)
    local=ZoneInfo('Europe/Dublin')
    local_start=utc_start.astimezone(local).date()
    local_end=(utc_end-dt.timedelta(microseconds=1)).astimezone(local).date()+dt.timedelta(days=1)
    with tempfile.TemporaryDirectory() as tmp:
        irish=Path(tmp)/'irish.csv'
        danish=Path(tmp)/'danish.csv'
        subprocess.run([sys.executable,str(HERE/'fetch_irish.py'),str(local_start),str(local_end),str(irish)],check=True)
        subprocess.run([sys.executable,str(HERE/'fetch_dmi.py'),str(start),str(end),str(danish)],check=True)
        result=[]
        for name,p in [('irish',irish),('dmi',danish)]:
            with p.open() as stream:
                for row in csv.DictReader(stream):
                    t=dt.datetime.fromisoformat(row['time_utc'].replace('Z','+00:00'))
                    lon=float(row['lon'])
                    if not utc_start<=t<utc_end:
                        continue
                    if (name=='irish' and lon< -5) or (name=='dmi' and lon>= -5):
                        result.append(row)
        result.sort(key=lambda x:(x['time_utc'],float(x['lat']),float(x['lon'])))
        target=Path(sys.argv[3]);partial=target.with_suffix(target.suffix+'.partial')
        with partial.open('w',newline='') as stream:
            w=csv.DictWriter(stream,fieldnames=HEADER,lineterminator='\n')
            w.writeheader();w.writerows(result)
        partial.replace(target)
        print('combined rows',len(result))

if __name__=='__main__':
    main()
