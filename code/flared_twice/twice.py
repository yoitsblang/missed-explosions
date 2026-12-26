# galaxies whose core flared twice (or more), with real quiet in between: all 6,030 unknown core flares + the AGN file of Anilkumar and others 2026 (their own light curves)   python twice.py unknown_sources.zip -> twice_unk.json
import zipfile,sys,json,collections,numpy as np
from mtest import read
D='lit/anil/'; fn=sys.argv[1]; ST=25
def bins(t,y,e):
    q=np.floor(t/ST); O=[]
    for k in np.unique(q):
        m=q==k
        if m.sum()<2: continue
        w=e[m]**-2.; a=(y[m]*w).sum()/w.sum(); c=((y[m]-a)**2*w).sum()/(m.sum()-1); O.append((k,a,w.sum()**-.5*max(1,c**.5)))
    return {int(k):(a,b) for k,a,b in O}
def look(t,y,e,fl):
    B={}
    for b in 'gr':
        m=(fl==b+'.ztf')&np.isfinite(y)&(e>0)&(e<60)
        if m.sum()<30: return None
        B[b]=bins(t[m],y[m],e[m])
    # quiet level = low third of the bins, taken out per filter
    for b in 'gr':
        v=np.array([x[0] for x in B[b].values()]); q=np.median(np.sort(v)[:max(5,len(v)//2)]); B[b]={k:(a-q,s) for k,(a,s) in B[b].items()}
    K=sorted(set(B['g'])|set(B['r'])); S=[]
    for k in K:
        v=[B[b][k] for b in 'gr' if k in B[b]]; w=np.array([x[1]**-2. for x in v]); a=sum(x[0]*z for x,z in zip(v,w))/w.sum(); S.append((k,a,w.sum()**-.5,len(v),min(x[0]/x[1] for x in v)))
    S=np.array(S)
    if len(S)<15: return None
    lo=np.sort(S[:,1])[:len(S)//2]; sc=max(1.5,2*1.48*np.median(abs(S[:,1]-np.median(lo))[np.argsort(S[:,1])[:len(S)//2]])); pk=S[:,1].max()
    hi=(S[:,1]>5*S[:,2])&(S[:,1]>max(5*sc/2,.25*pk,8))&(S[:,4]>2.5)
    F=[]; cur=None
    for i in range(len(S)):
        if hi[i]:
            if cur is None or not cur['open']: cur=dict(i0=i,i1=i,open=True); F.append(cur)
            cur['i1']=i; cur['q']=[]
        elif cur is not None and cur['open']:
            if abs(S[i,1])<max(.12*pk,2.5*S[i,2],2) and S[i,2]<.15*pk: cur['q'].append(S[i,0])
            if len(cur['q'])>=4 and (cur['q'][-1]-cur['q'][0])*ST>=100: cur['open']=False
    F=[f for f in F if f['i1']-f['i0']>=1 or hi[f['i0']:f['i1']+1].sum()>=2]
    if len(F)<2: return None
    out=[]
    for f in F:
        w=S[f['i0']:f['i1']+1]; j=w[:,1].argmax(); out.append((round(2018+(w[j,0]*ST+ST/2-58119)/365.25,2),round(w[j,1],1),round(w[j,1]/w[j,2],1),int(round((w[-1,0]-w[0,0]+1)*ST))))
    a=[S[k,1] for k in range(len(S)) if not any(f['i0']-3<=k<=f['i1']+8 for f in F)]
    return dict(fl=out,rest=round(float(np.std(a)),1) if a else None,nrest=len(a),pk=round(pk,1))
if __name__=='__main__':
    z=zipfile.ZipFile(D+fn); O={}; n0=0
    for n in z.namelist():
        if not n.endswith('.csv') or '__MACOSX' in n: continue
        o=n.split('/')[-1][:-4]; n0+=1
        try: H,t,y,e,fl=read(z,n); x=look(t,y,e,fl)
        except Exception as er: x=None; print(o,repr(er)[:80]) if n0<200 else None
        if x: O[o]=x
        if n0%1000==0: print(n0,len(O),flush=True)
    json.dump(O,open('twice_'+fn[:3]+'.json','w')); print('END',n0,len(O))
    for o,x in sorted(O.items(),key=lambda q:-q[1]['pk']/max(q[1]['rest'] or 9,1)): print(o,x)
