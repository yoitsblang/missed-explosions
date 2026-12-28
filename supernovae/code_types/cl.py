# type and redshift of a supernova from Gaia's coarse spectra, by comparison with known supernovae seen by Gaia (leave-one-out on the known ones)
import json,os,sys,numpy as np; from sp import *; from collections import Counter,defaultdict
XP='F:/Clusters/pn/exp/'; HERE='F:/Clusters/nova/cls/'
def planck(w,T): return 1/(w**4*(np.exp(1.4388e7/(w*T))-1))   # photons
def flat():
    f=HERE+'flat.npy'
    if os.path.exists(f): return np.load(f)
    L=[]
    for i in open(HERE+'flat.txt').read().split():
        fl,e=comb([(s[2],s[3]) for s in load(i)]); q=fl/planck(WL,6450.); L.append(q/np.nanmedian(q[(WL>500)&(WL<620)]))
    m=np.nanmedian(L,0); np.save(f,m); return m
FL=flat()
def smooth(y,w,s):   # normalized gaussian smoothing on the grid
    n=int(4*s); k=np.exp(-.5*(np.arange(-n,n+1)/s)**2); N=len(w); return np.convolve(np.nan_to_num(y)*w,k)[n:n+N]/np.maximum(np.convolve(w,k)[n:n+N],1e-30)
OKW=(WL>=410)&(WL<=965)
def prep(f,e):
    f,e=f/FL,e/FL; g=np.isfinite(f)&np.isfinite(e)&OKW; w=g.astype(float); c=smooth(f,w,32.); c=np.where(c>0,c,np.nan); d=f/c-1; er=e/c; g&=np.isfinite(d); 
    # taper the ends
    x=np.arange(len(d)); i=np.nonzero(g)[0]
    if len(i)<150: return None
    t=np.clip(np.minimum(x-i[0],i[-1]-x)/12.,0,1); return np.where(g,np.nan_to_num(d)*t,0),np.where(g,np.hypot(np.nan_to_num(er),.02),9.),g&(t>0),float(np.nanmedian(np.abs(f[g]/e[g])))
def specs(i,nmax=6):
    o=[]
    for t,n,f,e in load(i):
        p=prep(f,e)
        if p: o.append((t,n)+p)
    return o
NZ=51   # shifts of .004 in ln: z up to ~.22
def match(d,e,g,T):   # T: templates in the rest frame (d,g) on an extended grid; returns best corr per template with shift
    w=np.where(g,1/e**2,0); R=[]
    M=T['D'];G=T['G']; n=len(d); best=np.full(len(M),-9.); bz=np.zeros(len(M),int)
    for s in range(NZ):
        a=M[:,NZ-s:NZ-s+n]; b=G[:,NZ-s:NZ-s+n]*w; num=(a*b)@d; den=np.sqrt(np.maximum((a*a*b).sum(1)*(b@(d*d)),1e-30)); lap=(b>0).sum(1)/g.sum(); r=num/den*np.where(lap>.72,1,0)*np.sqrt(np.clip(lap,0,1)); k=r>best; best[k]=r[k]; bz[k]=s
    return best,bz
def templates(L):
    D=[];G=[];I=[]
    n=len(WL)
    for x in L:
        sh=np.log1p(x['z'])/.004
        for t,nn,d,e,g,sn in x['S']:
            if sn<7: continue
            u=np.arange(-NZ,n)   # rest grid index u -> observed index u+sh
            dd=np.interp(u+sh,np.arange(n),d,0,0); gg=np.interp(u+sh,np.arange(n),g.astype(float),0,0)>.99; D.append(dd*gg); G.append(gg.astype(float)); I.append((x['id'],x['type'],x['z'],t,sn))
    return dict(D=np.array(D),G=np.array(G),I=I)
def classify(S,T,skip=None,top=12):
    # every spectrum of the event votes; score per template star = sum over spectra of corr * weight
    use=sorted(S,key=lambda s:-s[5])[:3]; tot=defaultdict(list)
    if not use or not len(T['D']): return None
    ids=[q[0] for q in T['I']]; R=[]
    for t,n,d,e,g,sn in use:
        b,z=match(d,e,g,T)
        for k in np.argsort(-b)[:60]:
            if ids[k]==skip: continue
            R.append((b[k],T['I'][k][1],np.expm1(z[k]*.004),ids[k],sn))
    seen=set(); L=[]
    for r in sorted(R,key=lambda r:-r[0]):
        if r[3] in seen: continue
        seen.add(r[3]); L.append(r)
        if len(L)>=top: break
    W=Counter(); 
    for r in L: W[r[1]]+=max(r[0],0)**4
    s=sum(W.values()) or 1; ty,_=W.most_common(1)[0]; zz=[(r[2],max(r[0],0)**4) for r in L if r[1]==ty]; zz.sort(); c=np.cumsum([q[1] for q in zz]); z=zz[int(np.searchsorted(c,c[-1]/2))][0]
    return dict(type=ty,p=round(W[ty]/s,2),z=round(float(z),3),q=round(float(np.mean([r[0] for r in L[:5]])),3),sn=round(max(u[5] for u in use),1),W={k:round(v/s,2) for k,v in W.items()},zs=round(float(np.std([q[0] for q in zz])),3))
