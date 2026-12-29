# fixed rule: H-alpha at my redshift (free by 0.02 in ln(1+z)), 5 sigma; compared with the redshifts of other objects
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,json,numpy as np; sys.path.insert(0,'TOOLS/lens'); os.chdir('TOOLS/lens'); import zq; from scipy.optimize import nnls
def prep(n):
    x,f,e,r,b=zq.load(n); k,s=zq.clean(x,f,e,r); x,f,e,r=x[k],f[k],e[k]*s,r[k]; B=zq.cont(x); Q,_=np.linalg.qr(B/e[:,None]); y=f/e; y=y-Q@(Q.T@y); return x,f,e,r,Q,y
def at(P,z):
    x,f,e,r,Q,y=P; T,nm=zq.lines(x,r,z)
    if T.shape[1]==0: return None
    T=T/e[:,None]; T=T-Q@(Q.T@T); c,rn=nnls(T,y,maxiter=2000); C=np.linalg.pinv(T.T@T); return rn**2,c,np.sqrt(np.diag(C)),nm,T
def test(P,z0,line='Ha'):
    x,f,e,r,Q,y=P; best=None
    for u in np.arange(-.02,.0201,.0025):
        z=(1+z0)*np.exp(u)-1; a=at(P,z)
        if a and (best is None or a[0]<best[1][0]): best=(z,a)
    if best is None: return None
    z,(c2,c,s,nm,T)=best; sc=max(1,c2/(len(x)-20)); 
    if line not in nm: return dict(z=round(float(z),3),sig=None)
    i=nm.index(line); l=.6565*(1+z); fc=np.interp(l,np.sort(x),f[np.argsort(x)]); near=abs(x/l-1)<.06; fc=np.median(f[near]) if near.any() else np.nan; fw=l*np.hypot(1/41,5000/299792.)*1.064
    return dict(z=round(float(z),3),sig=round(float(c[i]/s[i]/sc**.5),1),ew=round(float(c[i]/fc*fw*1e4/(1+z)),0),ew5=round(float(5*s[i]*sc**.5/fc*fw*1e4/(1+z)),0),oth={m:round(float(a/b/sc**.5),1) for m,a,b in zip(nm,c,s)})
def free(P):
    x,f,e,r,Q,y=P; Z=np.exp(np.arange(np.log(1.3),np.log(5.2),.004))-1; D=[]; c0=(y**2).sum()
    for z in Z: a=at(P,z); D.append(0 if a is None else c0-a[0])
    D=np.array(D); sc=max(1,(c0-D.max())/(len(x)-20)); D=D/sc; i=D.argmax(); far=abs(np.log((1+Z)/(1+Z[i])))>.03; return round(float(Z[i]),3),round(float(D[i]),1),round(float(np.where(far,D,-1).max()),1)
W={'Hg':.12,'Hb+OIII':.40,'Ha':1.,'HeI+Pg':.15,'Pb':.05,'Pa':.12}
def free2(P):      # one quasar pattern with one strength instead of free lines: height of each line fixed relative to H-alpha
    x,f,e,r,Q,y=P; Z=np.exp(np.arange(np.log(1.2),np.log(5.4),.0025))-1; D=[]
    for z in Z:
        T,nm=zq.lines(x,r,z); t=sum((T[:,i]*W.get(n,0) for i,n in enumerate(nm)),np.zeros(len(x)))/e
        if 'Ha' not in nm: D.append(0); continue
        t=t-Q@(Q.T@t); a=t@y; D.append(a*abs(a)/(t@t))
    D=np.array(D); sc=max(1,((y**2).sum()-D.max())/(len(x)-20)); D=D/sc; i=D.argmax(); far=abs(np.log((1+Z)/(1+Z[i])))>.03; j=np.where(far,D,-1e9).argmax(); return round(float(Z[i]),3),round(float(max(D[i],0)**.5),1),round(float(Z[j]),3),round(float(max(D[j],0)**.5),1)
if __name__=='__main__':
    M='TOOLS/misfit/'; R=json.load(open(M+'rows.json'))+json.load(open(M+'rows2.json')); R=[r for r in R if r['z'] and os.path.exists(f"spx/mf_{r['t']}.json")]; zs=[r['z'] for r in R]; rng=np.random.default_rng(1); O=json.load(open(M+'irtest.json')) if os.path.exists(M+'irtest.json') else {}; allz=[r['z'] for r in json.load(open(M+'rows.json')) if r['z']]
    for r in R:
        if r['t'] in O: continue
        P=prep('mf_'+r['t']); a=test(P,r['z']); w=[]
        while len(w)<4:
            q=float(rng.choice(allz))
            if .25<q<3.35 and abs(np.log((1+q)/(1+r['z'])))>.06: w.append((q,(test(P,q) or {}).get('sig')))
        O[r['t']]=dict(n=r['n'],zeye=r['z'],s=r['s'],G=r['G'],test=a,wrong=w,free=free2(P)); print(r['n'],r['z'],r['s'],(float(a['z']),a['sig'],a['ew'] if 'ew' in a else '',a.get('ew5')) if a else None,'| wrong z:',w,'| free',O[r['t']]['free'],flush=True)
    json.dump(O,open(M+'irtest.json','w'))
