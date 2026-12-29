# tests 1 to 3 for PKS 1717+177 (rules in "fast jets/RULES.md")
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,numpy as np; from scipy.ndimage import median_filter,gaussian_filter1d
CK=299792.458; D=2.3e-4; X=np.arange(np.log(3650.),np.log(9780.),D); N=len(X); lam=np.exp(X)
def grid(w,f,v):       # to steps of 69 km/s with weights
    ok=(v>0)&np.isfinite(f); k=np.floor((np.log(np.where(w>0,w,1))-X[0])/D+.5).astype(int); ok&=(k>=0)&(k<N); s=np.bincount(k[ok],v[ok],N); return np.bincount(k[ok],(v*f)[ok],N)/np.maximum(s,1e-30)*(s>0),s
def prep(f,v):         # divide by a smooth curve that ignores bumps: running median 45,000 km/s wide, then smoothed
    g=v>0; y=np.interp(X,X[g],f[g]); c=median_filter(gaussian_filter1d(y,8),653,mode='nearest'); c=gaussian_filter1d(c,150,mode='nearest'); r=np.where(g,y/c-1,0); iv=v*c*c; return np.clip(r,-.5,.5)*(iv>0),iv
def shape(parts):      # parts: (offset ln, weight, fwhm km/s); mean taken out over the window so a slope gives nothing
    m=max(abs(o)/D+4*w/CK/2.355/D for o,_,w in parts); h=int(m*1.6)+8; x=np.arange(-h,h+1)*D; t=sum(a*np.exp(-.5*((x-o)/(w/CK/2.355))**2) for o,a,w in parts); return t-t.mean()
def filt(r,iv,t):      # matched filter, in units of its own scatter over the spectrum
    a=np.correlate(r*iv,t,'same'); b=np.correlate(iv,t*t,'same'); s=np.where(b>0,a/np.sqrt(np.maximum(b,1e-30)),0); q=s[len(t)//2:-len(t)//2]; loc=median_filter(abs(s),1501,mode='nearest')*1.4826; return s/np.maximum(loc,.3*np.median(loc[loc>0]))
MG=shape([(0,1,4000)]); HB=shape([(0,1,4000)]); O3=shape([(0,1,1000),(np.log(4960.3/5008.24),1/3,1000)]); O2=shape([(0,1,1000)])
LN=(('Mg II',2799.1,MG),('[O II]',3728.8,O2),('H-beta',4862.7,HB),('[O III]',5008.24,O3)); T=[LN[0][2],O2,O3]
BAD=np.zeros(N,bool)
for l,h in((3650,3700),(5886,5902),(5570,5585),(6862,6925),(7588,7700),(9300,9700)): BAD|=(lam>l)&(lam<h)
def all_(f,v): r,iv=prep(f,np.where(BAD,0,v)); return dict(MG=filt(r,iv,MG),O2=filt(r,iv,O2),O3=filt(r,iv,O3))
Z=np.arange(np.log(1.1),np.log(1.85),D)
def summ(F,ls):        # sum of squares of the positive strengths, in parts, at every redshift
    S=np.zeros(len(Z)); n=np.zeros(len(Z)); E=[]
    for (nm,_,t),l in zip(LN,ls):
        s=F['MG' if t is MG or t is HB else 'O2' if t is O2 else 'O3']; p=np.round((np.log(l)+Z-X[0])/D).astype(int); q=(p>40)&(p<N-40); u=np.where(q,s[np.clip(p,0,N-1)],0); S+=np.clip(u,0,12)**2; n+=q; E.append(u)
    return np.sqrt(S)*(n>=2),np.array(E)
def peaks(S,k=5):
    S=S.copy(); o=[]
    for _ in range(k): i=S.argmax(); o.append((round(float(np.exp(Z[i])-1),4),round(float(S[i]),1),int(i))); S[max(0,i-40):i+41]=0
    return o
if __name__=='__main__':
    P=np.load('spec.npz'); M=json.loads(str(P['meta'])); J=[i for i,m in M.items() if m[0]=='1717+178']; L0=[l for _,l,_ in LN]; FF=[all_(*grid(*(P[f'{i}_{k}'].astype(float) for k in 'wfv'))) for i in J]; k0=int(round((np.log(1.6645)-Z[0])/D))
    for i,F in zip(J,FF):
        S,E=summ(F,L0); print(M[i][3],'best',[x[:2] for x in peaks(S)],'| at 0.6645:',round(S[k0-10:k0+11].max(),1),[f'{n} {E[j,k0-13:k0+14].max():.1f}' for j,(n,_,_) in enumerate(LN)],'| at 0.137:',round(S[abs(Z-np.log(1.137))<.002].max(),1))
    C=np.minimum(*[summ(F,L0)[0] for F in FF]); print('both together: best',[x[:2] for x in peaks(C)]); top=C[k0-13:k0+14].max()
    rng=np.random.default_rng(7); n=0; b=[]
    for _ in range(400):
        ls=[l*(1+rng.choice([-1,1])*rng.uniform(.03,.15)) for l in L0]; c=np.minimum(*[summ(F,ls)[0] for F in FF]).max(); b.append(c)
    print('scrambled lines as strong in both: %d of 400, highest %.1f, middle %.1f, ours %.1f'%(sum(x>=top for x in b),max(b),np.median(b),top))
    # test 1
    Q=np.load('../jets/sp.npz'); I=[str(x) for x in Q['I']]; from numpy import load; x0=8.188689 if False else None
    import sys; sys.path.insert(0,'../jets'); import tmpl; lam2=np.exp(tmpl.L0+tmpl.D*np.arange(tmpl.N)); A=[]
    for k in range(len(I)):
        if not (np.nan_to_num(Q['V'][k])>0).sum()>2000: A.append((np.nan,np.nan)); continue
        f,v=Q['F'][k].astype(float),np.nan_to_num(Q['V'][k].astype(float)); F=all_(*grid(lam2,f,v)); g=lambda s,l,w: s[abs(X-np.log(l))<w].max(); A.append((g(F['MG'],2799.1*1.6645,.0025),g(F['O3'],5008.24*1.6645,.0012)))
    A=np.array(A); ii=I.index('J1719.2+1745'); print('ours in the jets file',A[ii].round(1)); o=np.arange(len(I))!=ii
    for j,n in enumerate(('4658 A','8335 A')): print(n,'others as strong: %d of %d = %.2f%%'%((A[o,j]>=A[ii,j]).sum(),o.sum(),100*(A[o,j]>=A[ii,j]).mean()),[I[k] for k in np.where(o&(A[:,j]>=A[ii,j]))[0]][:12],'99th',np.nanpercentile(A[o,j],[50,90,99]).round(1))
    np.savez('ot.npz',A=A,I=np.array(I),C=C)
