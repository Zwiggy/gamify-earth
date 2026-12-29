"""Scale-aware native-cell tests; never test interpolated 0.1° cells.
Run with WGLC_AU_CACHE set if archive is already downloaded."""
import numpy as np
from fetch import load, inside
# Public broadcast structures >= 200m, named and listed in test.md.
MASTS = np.array([
 [-33.942083,150.8855583],[-27.1441194,151.302667],
 [-33.8054917,151.1808194],[-37.7205528,144.78405],
 [-30.2888361,116.6094028],[-27.9977139,148.6763861],
 [-37.837333,145.346889],[-27.4630222,152.9481806],
 [-36.6405583,142.2555611],[-33.3363222,117.0924833]])
rng=np.random.default_rng(20261228)
d=load()['lightning'].reshape(9,12,360,720).sum(1)
mean=d.mean(0)
def indices(la,lo):
    return np.floor((la+90)*2).astype(int),np.floor((lo+180)*2).astype(int)
la,lo=MASTS.T
i,j=indices(la,lo)
observed=mean[i,j].mean()
angle=rng.uniform(0,2*np.pi,(10000,len(la)))
radius=rng.uniform(3,8,angle.shape)
i2,j2=indices(la+radius*np.sin(angle)/111.2,lo+radius*np.cos(angle)/(111.2*np.cos(np.deg2rad(la))))
null=mean[i2,j2].mean(1)
print('mast: observed, null mean, ratio, null ratio range, same-cell proportion')
print(observed,null.mean(),observed/null.mean(),np.quantile(null/observed,[.025,.975]),np.mean((i2==i)&(j2==j)))

# Broad coastline contrast: same latitude, fully land vs fully outside AU polygon
# under the project's boundary. Stay south of 12°S to avoid PNG/Indonesia.
# Use adjacent same-latitude pairs, spaced greedily and each cell used once.
lat=np.arange(-39.75,-12,.5); lon=np.arange(112.25,155,.5)
x,y=np.meshgrid(lon,lat)
cover=np.mean([inside(x+dx,y+dy) for dx in [-.2,-.1,0,.1,.2] for dy in [-.2,-.1,0,.1,.2]],axis=0)
pairs=[]; used=set()
for a,b in zip(*np.where(cover==1)):
    for delta in (-1,1,-2,2):
        c=b+delta
        if 0<=c<len(lon) and cover[a,c]==0 and (a,b) not in used and (a,c) not in used:
            pairs.append((a,b,c));used.update([(a,b),(a,c)]);break
a,b,c=np.array(pairs).T
i,j=indices(lat[a],lon[b]); _,k=indices(lat[a],lon[c])
land,sea=d[:,i,j],d[:,i,k]
L,S=land.mean(0),sea.mean(0)
observed=L.mean()/S.mean()
swap=rng.integers(0,2,(10000,len(a))).astype(bool)
null=np.where(swap,L,S).mean(1)/np.where(swap,S,L).mean(1)
year_ratio=land.mean(1)/sea.mean(1)
print('coast: pairs, land, water, ratio, null 95%, yearly ratios')
print(len(a),L.mean(),S.mean(),observed,np.quantile(null,[.025,.975]),year_ratio)
