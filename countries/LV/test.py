"""Local random displacement test against broadcast tower sites.
Usage: python3 countries/LV/test.py ../raw/strokes-*.csv
Requires numpy. FMI CC BY 4.0, processed.
Site locations and reported heights: factual values from SPRK's public
Telekom Baltija report (2024), p. 7; Riga coordinates cross-checked separately.
See test.md for caveats and source links.
"""
import csv
import sys
import numpy as np

# Label, latitude, longitude, reported height in metres. Selection based on
# published heights before looking at local lightning counts.
SITES = [
    ('Riga TV tower',56.924185,24.137487,368),
    ('Aluksne',57.407274,27.077028,168),
    ('Cesvaine',56.970504,26.299615,204),
    ('Daugavpils',55.872554,26.533911,150),
    ('Dundaga',57.514140,22.330632,203),
    ('Greiskani',56.520983,27.419582,220),
    ('Kuldiga',56.934872,22.012756,203),
    ('Valmiera',57.526722,25.384759,203),
    ('Viesite',56.341040,25.549036,156),
    ('Jelgava',56.646960,23.703270,70),
    ('Liepaja',56.513232,21.001847,100),
    ('Sigulda',57.163649,24.880919,120),
    ('Tukums',56.953661,23.181241,60),
]
REPS=1000
rng=np.random.default_rng(20261228)


def load():
    rows=[]
    for p in sys.argv[1:]:
        with open(p) as f:
            for r in csv.DictReader(f):
                if r['kind']=='ground' and r['error_km'] and 0<=float(r['error_km'])<=.5:
                    rows.append((float(r['lat']),float(r['lon']),r['time_utc'][:10]))
    lat,lon,day=zip(*rows)
    dates,di=np.unique(day,return_inverse=True)
    return np.asarray(lat),np.asarray(lon),dates,di


def analyse(lat,lon,dates,di,radius):
    output=[]
    for name,la,lo,h in SITES:
        x=(lon-lo)*111.2*np.cos(np.radians(la))
        y=(lat-la)*111.2
        d=np.hypot(x,y)
        obs=np.bincount(di[d<=radius],minlength=len(dates))
        m=d<=8+radius
        x,y,day=x[m],y[m],di[m]
        expected=np.zeros(len(dates))
        counts=np.zeros(REPS,dtype=int)
        for j in range(REPS):
            angle=rng.uniform(0,2*np.pi,len(x))
            shift=rng.uniform(3,8,len(x))
            hit=np.hypot(x+shift*np.cos(angle),y+shift*np.sin(angle))<=radius
            expected+=np.bincount(day[hit],minlength=len(dates))
            counts[j]=hit.sum()
        output.append((name,h,obs,expected/REPS,counts))
    for name,h,obs,exp,counts in output:
        print(f'{name:16} {h:3} m observed {obs.sum():3} expected {exp.sum():6.2f}')
    for label, group in [('tall >=150m',[r for r in output if r[1]>=150]),
                         ('tall excluding Riga',[r for r in output if r[1]>=150 and r[0]!='Riga TV tower']),
                         ('short 60–120m',[r for r in output if r[1]<150])]:
        obs=np.sum([r[2] for r in group],axis=0)
        exp=np.sum([r[3] for r in group],axis=0)
        counts=np.sum([r[4] for r in group],axis=0)
        # Resample storm days, preserving all tested sites within each day.
        idx=rng.integers(0,len(dates),size=(2000,len(dates)))
        o,e=obs[idx].sum(axis=1),exp[idx].sum(axis=1)
        ratio=np.divide(o,e,out=np.full(len(o),np.nan),where=e>0)
        print(f'{label}: observed={obs.sum()}, chance={exp.sum():.3f}, ratio={obs.sum()/exp.sum():.3f}, '
              f'day-bootstrap95={np.nanpercentile(ratio,[2.5,97.5])}, '
              f'null95={np.percentile(counts,[2.5,97.5])}, p_one_sided={(1+(counts>=obs.sum()).sum())/(REPS+1):.4f}')


if __name__=='__main__':
    lat,lon,dates,di=load()
    print('Ground records in box, reported error <=0.5 km:',len(lat),'days',len(dates))
    for radius in (.3,.5):
        print('Radius',radius,'km')
        analyse(lat,lon,dates,di,radius)
