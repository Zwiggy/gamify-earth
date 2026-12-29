"""Australia: PANGAEA WGLC 2010–2018 monthly stroke density (CC BY 4.0).
No individual event coordinates/times are available. Standard sample columns
represent cell-month aggregates, not observed strokes.
Example: python3 countries/AU/second-map/fetch.py 2010-01-01 2019-01-01 sample.csv
         python3 countries/AU/second-map/fetch.py 2010-01-01 2019-01-01 grid.csv --grid
Set WGLC_AU_CACHE to a directory outside git to retain original ZIP.
Requires NumPy, Matplotlib and either netCDF4 or system libnetcdf.
"""
import csv, ctypes as C, ctypes.util, datetime as dt, hashlib, json, os
from pathlib import Path
import sys, urllib.request, zipfile
import numpy as np
from matplotlib.path import Path as Polygon

URL = 'https://store.pangaea.de/Publications/KaplanJ-LauH_2019/WWLLN.zip'
SHA256 = 'ef9ef83797f861c68930856ab4f57e392d575c79e7ca46bc7c2f8cf13e19f7d5'
FILES = {'WWLLN_monthly.nc':'eb43bf169e7b3c7ec67bfb0a067e0e7a4475b2f84e503a05139e9a74bafbe694',
         'WWLLN_climatology.nc':'fde3debfaa26de08e0bea9d2d571bd2c1163257476033b8ec6c35e56e0f3a6ad'}
ROOT = Path(__file__).resolve().parents[3]
RINGS = json.loads((ROOT/'data/borders.json').read_text())['AU']['rings']
POLYGONS = [Polygon(r) for r in RINGS]

def hashfile(path):
    with open(path,'rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def cache():
    d = Path(os.environ.get('WGLC_AU_CACHE',str(ROOT/'work/wglc-au')))
    d.mkdir(parents=True,exist_ok=True)
    z = d/'WWLLN.zip'
    if not z.exists():
        tmp=z.with_suffix('.part')
        req=urllib.request.Request(URL,headers={'User-Agent':'gamify-earth-research/1.0'})
        with urllib.request.urlopen(req,timeout=120) as response, tmp.open('wb') as out:
            while block:=response.read(1024*1024):
                out.write(block)
        if hashfile(tmp)!=SHA256: raise ValueError('ZIP does not match reviewed release')
        tmp.replace(z)
    if hashfile(z)!=SHA256: raise ValueError('ZIP digest mismatch; do not use')
    with zipfile.ZipFile(z) as arc:
        for name,digest in FILES.items():
            f=d/name
            if not f.exists():
                f.write_bytes(arc.read(name))
            if hashfile(f)!=digest: raise ValueError(f'{name} digest mismatch')
    return d

def read_nc(path, nt):
    """Read known schema with dimension-checked netCDF4 or libnetcdf."""
    sizes={'time':(nt,), 'lat':(360,), 'lon':(720,), 'lightning':(nt,360,720)}
    try:
        from netCDF4 import Dataset
    except ImportError:
        lib=C.CDLL(ctypes.util.find_library('netcdf'))
        def check(rc):
            if rc: raise RuntimeError(f'libnetcdf error {rc}')
        nc=C.c_int(); check(lib.nc_open(os.fsencode(path),0,C.byref(nc)))
        result={}
        try:
            for name,shape in sizes.items():
                v=C.c_int(); check(lib.nc_inq_varid(nc,name.encode(),C.byref(v)))
                ndim=C.c_int(); check(lib.nc_inq_varndims(nc,v,C.byref(ndim)))
                dims=(C.c_int*ndim.value)(); check(lib.nc_inq_vardimid(nc,v,dims))
                actual=[]
                for dim in dims:
                    n=C.c_size_t(); check(lib.nc_inq_dimlen(nc,dim,C.byref(n))); actual.append(n.value)
                if tuple(actual)!=shape: raise ValueError(f'{name} shape {actual}')
                a=np.empty(shape,dtype=np.float64)
                check(lib.nc_get_var_double(nc,v,a.ctypes.data_as(C.POINTER(C.c_double))))
                result[name]=a
        finally: check(lib.nc_close(nc))
        return result
    with Dataset(path) as ds:
        result={n:np.ma.asarray(ds[n][:],dtype=float).filled(np.nan) for n in sizes}
        if any(result[n].shape!=s for n,s in sizes.items()): raise ValueError('Unexpected NetCDF schema')
        return result

def load():
    d=cache(); data=read_nc(d/'WWLLN_monthly.nc',108)
    expected=np.array([(dt.date(2010+y,m+1,1)-dt.date(2010,1,1)).days for y in range(9) for m in range(12)])
    if not np.array_equal(data['time'],expected): raise ValueError('Unexpected monthly time axis (stored offsets follow Gregorian dates despite 365_day metadata)')
    if not np.allclose(data['lat'],np.arange(-89.75,90,.5)) or not np.allclose(data['lon'],np.arange(-179.75,180,.5)):
        raise ValueError('Unexpected native coordinates')
    # Original monthly field is in strokes per km² per MONTH; do not multiply by days.
    if np.any(data['lightning'][np.isfinite(data['lightning'])]<0): raise ValueError('negative density')
    return data

def inside(x,y):
    pts=np.c_[np.asarray(x).ravel(),np.asarray(y).ravel()]
    mask=np.zeros(len(pts),bool)
    for p in POLYGONS: mask |= p.contains_points(pts)
    return mask.reshape(np.shape(x))

def area(lat,step):
    return (111.2*step)**2*np.cos(np.radians(lat))

def months(start,end):
    a,b=map(dt.date.fromisoformat,(start,end))
    if a.day!=1 or b.day!=1 or not dt.date(2010,1,1)<=a<b<=dt.date(2019,1,1):
        raise ValueError('select whole calendar months within 2010-01-01 through 2019-01-01 (end exclusive)')
    return list(range((a.year-2010)*12+a.month-1,(b.year-2010)*12+b.month-1))

def target_grid():
    # Native cell edges are aligned to 0.1 degree target edges. Mask by
    # target centre using project's approximate polygon, not maritime limits.
    iy,ix=np.meshgrid(np.arange(-548,-99),np.arange(1128,1590),indexing='ij')
    la,lo=(iy+.5)/10,(ix+.5)/10
    keep=inside(lo,la)
    iy,ix,la,lo=(v[keep] for v in (iy,ix,la,lo))
    ni=np.floor((la+90)*2).astype(int)
    nj=np.floor((lo+180)*2).astype(int)
    return iy,ix,la,lo,ni,nj

def write_grid(data,idx,path):
    iy,ix,la,lo,ni,nj=target_grid()
    native = data['lightning'][idx].sum(axis=0)
    density=native[ni,nj]
    if not np.isfinite(density).all(): raise ValueError('missing source cells in country grid')
    counts=density*area(la,.1)
    # Allocate rounded integers by largest remainder, preserving rounded total.
    integer=np.floor(counts).astype(int)
    remainder=int(round(counts.sum())-integer.sum())
    order=np.argsort(-(counts-integer),kind='stable')
    integer[order[:remainder]]+=1
    with open(path,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['lat_south','lon_west','strokes'])
        w.writerows((f'{a/10:.1f}',f'{b/10:.1f}',int(c)) for a,b,c in zip(iy,ix,integer) if c>0)
    print('grid',len(integer),'land-centred cells',int((integer>0).sum()),'nonzero',int(integer.sum()),'estimated strokes; native cells',len(set(zip(ni,nj))))

def write_sample(data,idx,path):
    x,y=np.meshgrid(data['lon'],data['lat']); mask=inside(x,y)
    i,j=np.where(mask)
    rng=np.random.default_rng(20261228)
    rows=[]
    for t in idx:
        values=data['lightning'][t,i,j]
        valid=np.where(np.isfinite(values)&(values>0))[0]
        n=min(len(valid),1000//len(idx)+(t-idx[0]<1000%len(idx)))
        if not n: continue
        selected=rng.choice(valid,n,replace=False,p=values[valid]/values[valid].sum())
        stamp=f'{2010+t//12}-{t%12+1:02d}-01T00:00:00Z'
        rows.extend((stamp,y[i[k],j[k]],x[i[k],j[k]],'unknown','','') for k in selected)
    with open(path,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow('time_utc,lat,lon,kind,peak_current_ka,error_km'.split(','));w.writerows(sorted(rows))
    print('sample',len(rows),'cell-month aggregates (not individual strokes)')

if __name__=='__main__':
    if len(sys.argv) not in (4,5) or (len(sys.argv)==5 and sys.argv[4]!='--grid'):
        raise SystemExit(__doc__)
    data=load(); idx=months(*sys.argv[1:3])
    (write_grid if len(sys.argv)==5 else write_sample)(data,idx,sys.argv[3])
