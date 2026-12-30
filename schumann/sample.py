"""Needs lists.pkl from lists.py. Sample the hum: 4 days a month (4, 12, 20, 28; next day if the day is not whole), every 3 hours, both coils, first half of each hourly file.
Days are fixed by the calendar, before any lightning is looked at. Saves only 10-second spectra statistics per piece. Resumable. arg: max pieces (0 = all)"""
import pickle,re,os,sys,struct,zlib,time,threading,urllib.request,urllib.error,collections,numpy as np
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); H=D+'/hours/'; os.makedirs(H,exist_ok=True); A=pickle.load(open(D+'/lists.pkl','rb')); T=collections.defaultdict(dict)
for f in A:
    m=re.search(r'sensor_([01])_(\d{6})(\d\d)(\d\d)$',f[1])
    if m and f[3]>8e5: T[m[2]].setdefault((int(m[3]),int(m[1])),f)
want=[(h,s) for h in range(0,24,3) for s in (0,1)]; P=[]
for k,d0 in enumerate((4,20,12,28)):
    for ym in sorted({d[:4] for d in T}):
        for d in range(d0,d0+8):
            day=f'{ym}{d:02d}'
            if all(w in T.get(day,{}) for w in want): P+=[(day,)+w+(T[day][w],) for w in want]; break
        else: print('no whole day near',ym,d0)
n=int(sys.argv[1]) if len(sys.argv)>1 else 0; todo=[p for p in P if not os.path.exists(H+f'{p[0]}{p[1]:02d}_{p[2]}.i2')]; print('pieces',len(P),'to get',len(todo),'days',len(P)//16,flush=True)
if n: todo=todo[:n]
lock=threading.Lock(); nxt=[time.time()]; got=[0,0,0]; GAP=.75
def one(p):
    U,name,meth,c,u,o=p[3]; need=30+len(name.encode())+200+int(c*.52)
    for k in range(6):
        with lock:
            t=max(nxt[0],time.time()); nxt[0]=t+GAP
        time.sleep(max(0,t-time.time()))
        try:
            r=urllib.request.urlopen(urllib.request.Request(U,headers={'Range':f'bytes={o}-{o+need}','User-Agent':'gamify-earth'}),timeout=90); assert r.status==206; b=r.read()
            if got[0]==0: print({k:v for k,v in r.headers.items() if 'ate' in k or 'etry' in k},flush=True)
            a,x=struct.unpack('<HH',b[26:30]); q=b[30+a+x:]; q=zlib.decompressobj(-15).decompress(q) if meth==8 else q; q=q[:256*1800*2]
            assert len(q)==256*1800*2,(len(q),name); open(H+f'{p[0]}{p[1]:02d}_{p[2]}.i2','wb').write(q)
            got[0]+=1; got[1]+=len(b)
            if got[0]%200==0: print(time.strftime('%H:%M:%S'),got[0],'pieces',round(got[1]/1e6),'MB',flush=True)
            return
        except urllib.error.HTTPError as e:
            w=int(e.headers.get('Retry-After') or 60); print('HTTP',e.code,'wait',w,flush=True)
            with lock: nxt[0]=max(nxt[0],time.time()+w)
        except Exception as e: print(type(e).__name__,str(e)[:120],flush=True)
    got[2]+=1; print('gave up',name,flush=True)
t0=time.time()
with ThreadPoolExecutor(4) as X: list(X.map(one,todo))
print('done',got[0],'pieces',round(got[1]/1e6),'MB, failed',got[2],'in',round(time.time()-t0),'s')
