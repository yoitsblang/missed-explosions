# Gaia DR4 epoch photometry of single sources straight from the bulk files (page index, no ESA archive needed)
import struct,json,sys,os,time,threading,numpy as np,pyarrow as pa,pyarrow.parquet as pq
from rng import rd,F,B,N
class T:                                   # small reader for the thrift compact protocol
    def __init__(s,b,p=0): s.b,s.p=b,p
    def vi(s):
        r=k=0
        while 1:
            c=s.b[s.p]; s.p+=1; r|=(c&127)<<k; k+=7
            if c<128: return r
    def zz(s): v=s.vi(); return (v>>1)^-(v&1)
    def val(s,t):
        if t in(1,2): return t==1
        if t==3: v=s.b[s.p]; s.p+=1; return v
        if t in(4,5,6): return s.zz()
        if t==7: v=struct.unpack('<d',s.b[s.p:s.p+8])[0]; s.p+=8; return v
        if t==8: n=s.vi(); v=s.b[s.p:s.p+n]; s.p+=n; return v
        if t in(9,10):
            h=s.b[s.p]; s.p+=1; n=h>>4; e=h&15; n=s.vi() if n==15 else n
            if e in(1,2):
                v=[x==1 for x in s.b[s.p:s.p+n]]; s.p+=n; return v
            return [s.val(e) for _ in range(n)]
        if t==12:
            o={}; f=0
            while 1:
                h=s.b[s.p]; s.p+=1
                if h==0: return o
                d=h>>4; f=f+d if d else s.zz(); o[f]=s.val(h&15)
        raise ValueError(t)
C=['g_obs_time','g_flux','g_flux_error','g_mag','bp_obs_time','bp_flux','bp_flux_error','rp_obs_time','rp_flux','rp_flux_error']; DT={1:'<i4',2:'<i8',4:'<f4',5:'<f8'}
SZ={}; REG={}
for l in open('cdn/sizes.txt'):
    p,s=l.split(); p=p[2:]; SZ[p]=int(s); REG.setdefault(p.split('/')[1][7:],[]).append(p)
for r in REG: REG[r].sort()
FT={}; lk=threading.Lock()
def foot(p):
    if p in FT: return FT[p]
    n=SZ[p]; t=rd(B+p,n-24000,n); L=struct.unpack('<i',t[-8:-4])[0]
    if L+8>len(t): t=rd(B+p,n-L-8,n)
    m=T(t,len(t)-8-L).val(12); G=[]
    for g in m[4]:
        c={'.'.join(x.decode() for x in k[3][3]):k for k in g[1]}; st=c['source_id'][3].get(12,{}); a,b=(struct.unpack('<q',st.get(i,st.get(j)))[0] for i,j in((6,2),(5,1))); G.append((a,b,g[3],c))
    FT[p]=G; return G
def region(s):
    h=s>>35; b=h>>24; path='%X'%b+''.join(str((h>>(2*k))&3) for k in range(11,-1,-1))
    for k in range(len(path),0,-1):
        if path[:k] in REG: return path[:k]
def find(s):
    f=REG[region(s)]; lo,hi=0,len(f)-1
    while lo<hi:
        m=(lo+hi)//2
        if s>foot(f[m])[-1][1]: lo=m+1
        else: hi=m
    return [(f[lo],i) for i,g in enumerate(foot(f[lo])) if g[0]<=s<=g[1]]
def rle(b,n):                              # definition levels, 1 bit
    o=[];t=T(b)
    while len(o)<n:
        h=t.vi()
        if h&1:
            k=h>>1; v=np.unpackbits(np.frombuffer(b,'u1',k,t.p),bitorder='little'); t.p+=k; o.extend(v)
        else: v=b[t.p]; t.p+=1; o.extend([v]*(h>>1))
    return np.array(o[:n],bool)
def col(p,k,a,b):                          # rows a..b of one column chunk
    u=B+p; oi=T(rd(u,k[4],k[4]+k[5])).val(12)[1]; first=[x[3] for x in oi]; i0=np.searchsorted(first,a,'right')-1; i1=np.searchsorted(first,b-1,'right')-1; raw=rd(u,oi[i0][1],oi[i1][1]+oi[i1][2]); out=[]; q=0
    for i in range(i0,i1+1):
        t=T(raw,q); h=t.val(12); d=pa.decompress(raw[t.p:t.p+h[3]],decompressed_size=h[2],codec='zstd',asbytes=True); q=oi[i][1]+oi[i][2]-oi[i0][1]; n=h[5][1]; ty=DT[k[3][1]]; assert h[1]==0 and h[5][2]==0,(h[1],h[5])
        L=struct.unpack('<i',d[:4])[0]; df=rle(d[4:4+L],n); v=np.full(n,np.nan); v[df]=np.frombuffer(d,ty,df.sum(),4+L); out.append(v)
    v=np.concatenate(out); return v[a-first[i0]:b-first[i0]]
def lc(s):
    R=[]
    for p,g in find(s):
        c=foot(p)[g][3]; k=c['source_id'][3]; f=F(B+p,SZ[p],24000); ids=pq.ParquetFile(f).read_row_group(g,columns=['source_id']).column(0).to_numpy(); a,b=np.searchsorted(ids,s),np.searchsorted(ids,s,'right')
        if b>a: R.append(np.column_stack([col(p,c[x],a,b) for x in C]))
    return np.vstack(R) if R else np.zeros((0,len(C)))
if __name__=='__main__':
    for s in sys.argv[1:]:
        t=time.time(); r=lc(int(s)); print(s,region(int(s)),r.shape,round(time.time()-t,1),'s',N)
        for x in r[:4]: print('  ',[round(float(y),3) for y in x])
