"""The file list of the four Zenodo zips (Sierra Nevada, CC BY 4.0), read with range requests. Writes lists.pkl."""
import urllib.request,struct,pickle,time,json,re,os,collections
D=os.path.dirname(os.path.abspath(__file__)); ALL=[]
def op(u,h={}): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'gamify-earth',**h}),timeout=90)
for rec in (6348930,6348691,6348773,6348838):
    J=json.load(op(f'https://zenodo.org/api/records/{rec}')); print(rec,J['metadata']['title'],J['metadata']['license'],[(f['key'],f['size']) for f in J['files']]); time.sleep(5)
    for z in [f for f in J['files'] if f['key'].endswith('.zip')]:
        U=f"https://zenodo.org/api/records/{rec}/files/{z['key']}/content"; N=z['size']
        def rng(a,b):
            r=op(U,{'Range':f'bytes={a}-{b}'}); assert r.status==206; return r.read()
        t=rng(N-70000,N-1); i=t.rfind(b'PK\x06\x06')
        if i>=0: cs,co=struct.unpack('<QQ',t[i+40:i+56])
        else: j=t.rfind(b'PK\x05\x06'); cs,co=struct.unpack('<II',t[j+12:j+20])
        time.sleep(3); d=rng(co,co+cs-1); p=0; n0=len(ALL)
        while d[p:p+4]==b'PK\x01\x02':
            m=struct.unpack('<HHHHHHIIIHHHHHII',d[p+4:p+46]); n=d[p+46:p+46+m[9]].decode('utf8','replace'); x=d[p+46+m[9]:p+46+m[9]+m[10]]; c,u,o=m[7],m[8],m[15]; k=0
            while k<len(x):
                h,l=struct.unpack('<HH',x[k:k+4])
                if h==1:
                    q=list(struct.unpack('<%dQ'%(l//8),x[k+4:k+4+l//8*8]))
                    if u==0xffffffff:u=q.pop(0)
                    if c==0xffffffff:c=q.pop(0)
                    if o==0xffffffff:o=q.pop(0)
                k+=4+l
            ALL.append((U,n,m[3],c,u,o)); p+=46+m[9]+m[10]+m[11]
        print(z['key'],len(ALL)-n0,'files',ALL[n0][1],ALL[-1][1]); time.sleep(5)
pickle.dump(ALL,open(D+'/lists.pkl','wb'))
S=[f for f in ALL if re.search(r'sensor_[01]_\d{10}$',f[1])]; print(len(S),'sensor hours; median MB',sorted(f[3] for f in S)[len(S)//2]/1e6)
c=collections.Counter(re.search(r'_(\d{4})\d{6}$',f[1]).group(1) for f in S); print(sorted(c.items()))
print([f[1] for f in S[1000:1012]])
