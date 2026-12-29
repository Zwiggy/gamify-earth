"""Make the reproducible country sample and describe seasonal coverage.
Usage: python3 countries/LV/analyse.py /path/strokes-*.csv
Dependencies: numpy, matplotlib. Source: FMI CC BY 4.0, processed.
"""
import collections
import csv
import json
from pathlib import Path
import sys
import numpy as np
from matplotlib.path import Path as Polygon

HERE = Path(__file__).resolve().parent
BORDERS = json.loads((HERE.parents[1]/'data/borders.json').read_text())['LV']['rings']


def inside(lon, lat):
    pts = np.column_stack([lon,lat])
    mask = np.zeros(len(pts),dtype=bool)
    for ring in BORDERS:
        mask |= Polygon(ring).contains_points(pts)
    return mask


def main():
    all_ground = []
    close = []
    la, lo = 56.924185, 24.137487
    for p in sorted(sys.argv[1:]):
        with open(p) as f:
            rows = list(csv.DictReader(f))
        pts = np.array([(float(r['lon']),float(r['lat'])) for r in rows])
        country = [r for r, k in zip(rows,inside(pts[:,0],pts[:,1])) if k]
        ground = [r for r in country if r['kind']=='ground']
        for r in rows:
            if (r['kind']=='ground' and r['error_km'] and 0<=float(r['error_km'])<=.5
                and abs((float(r['lat'])-la)*111.2)<4
                and abs((float(r['lon'])-lo)*111.2*np.cos(np.radians(la)))<4):
                close.append(r)
        all_ground.extend(ground)
        errors = np.array([float(r['error_km']) for r in ground if r['error_km']])
        print(Path(p).name, 'box',len(rows),'inside',dict(collections.Counter(r['kind'] for r in country)),
              'error p10/50/90',np.percentile(errors,[10,50,90]),
              'error <=0.5 km',int((errors<=.5).sum()),'missing',len(ground)-len(errors))
        print('  busiest box days',collections.Counter(r['time_utc'][:10] for r in rows).most_common(3))
        print('  ground by month',dict(sorted(collections.Counter(r['time_utc'][:7] for r in ground).items())))
        print('  identical rows',len(rows)-len(set(tuple(r.values()) for r in rows)))
        for label, subset in [('north',[r for r in ground if float(r['lat'])>=57.2]),
                              ('south',[r for r in ground if float(r['lat'])<56.5])]:
            print(' ',label,'n',len(subset),'median error',np.median([float(r['error_km']) for r in subset if r['error_km']]))
    all_ground.sort(key=lambda r:r['time_utc'])
    n=min(1000,len(all_ground))
    if not n:
        raise ValueError('No ground events')
    with (HERE/'sample.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(all_ground[0]),lineterminator='\n')
        w.writeheader()
        for i in np.linspace(0,len(all_ground)-1,n,dtype=int):
            w.writerow(all_ground[i])
    print('sample',n,'of',len(all_ground),'ground events inside border polygon')
    with (HERE/'close-up.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(all_ground[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(close)
    print('close-up',len(close),'high-quality reported ground events in 8 km square')
if __name__=='__main__':
    main()
