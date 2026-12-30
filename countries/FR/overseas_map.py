"""Draw overseas.png from grid.csv. usage, from the top folder of the project: python3 countries/FR/overseas_map.py"""
import math, sys
import numpy as np
sys.path[:0] = ['countries/FR', 'tools']
import matplotlib.pyplot as plt; from matplotlib.colors import LogNorm; from common import BORDERS; from grid import OVERSEAS
G=np.loadtxt('countries/FR/grid.csv',delimiter=',',skiprows=1); plt.style.use('dark_background'); f,A=plt.subplots(1,5,figsize=(15,4.6),facecolor='#0d1117',layout='constrained')
for a,(n,(w,s,e,t)) in zip(A,OVERSEAS.items()):
    g=G[(G[:,0]>=s-.1)&(G[:,0]<t)&(G[:,1]>=w-.1)&(G[:,1]<e)]; v=g[:,2]/((11.12**2)*np.cos(np.radians(g[:,0]+.05)))/7; a.set_facecolor('#0d1117')
    nz=LogNorm(.2,5); c=plt.cm.inferno(nz(v))
    for (y,x,_),k in zip(g,c): a.add_patch(plt.Rectangle((x,y),.1,.1,color=k,lw=0))
    for r in BORDERS['FR']['rings']:
        r=np.array(r)
        if w<r[0,0]<e and s<r[0,1]<t: a.plot(*r.T,color='#e6edf3',lw=1.2)
    a.set_xlim(w,e); a.set_ylim(s,t); a.set_xticks([]); a.set_yticks([]); a.set_aspect(1/math.cos(math.radians((s+t)/2))); a.set_title(n.replace('Reu','Réu'))
b=f.colorbar(plt.cm.ScalarMappable(nz,'inferno'),ax=A,orientation='horizontal',shrink=.4,ticks=[.2,.5,1,2,5]); b.ax.set_xticklabels(['0.2','0.5','1','2','5']); b.ax.minorticks_off(); b.set_label('Strokes to the ground per km² per year, 2019-2025. Each area has its own scale of distance.')
f.savefig('countries/FR/overseas.png',dpi=100,facecolor='#0d1117')
