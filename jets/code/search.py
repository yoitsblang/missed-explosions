# distance search in the light of jets: star dips (S), gas glow (E), magnesium/iron dips (A). search.py -> cand.json
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,json,time,numpy as np; from tmpl import norm,smooth,D,L0,N; from scipy.ndimage import gaussian_filter1d
X=L0+D*np.arange(N); lam=np.exp(X); Q=np.load('tmpl.npz'); LR,T0=Q['LR'],Q['T'].copy()
EL=(('[O II]',3728.8,1.),('[Ne III]',3869.9,.3),('H-beta',4862.7,.35),('[O III]a',4960.3,.35),('[O III]',5008.2,1.),('H-alpha',6564.6,1.),('[N II]',6585.3,.5),('[S II]',6725.5,.35))
AL=(('Mg II a',2796.35,1.),('Mg II b',2803.53,.9),('Fe II 2600',2600.17,.7),('Fe II 2586',2586.65,.4),('Fe II 2382',2382.76,.8),('Fe II 2374',2374.46,.3),('Fe II 2344',2344.21,.6),('Mg I',2852.96,.3))
for l,h in ((3712,3742),(3860,3878),(4935,4975),(4992,5024),(6530,6605),(6700,6750)):   # no glow in the star pattern
    i=(LR>np.log(l))&(LR<np.log(h)); a,b=np.where(i)[0][[0,-1]]; T0[i]=np.linspace(T0[a-3],T0[b+3],i.sum())
T0[(LR<np.log(3300))]=0; T0-=gaussian_filter1d(T0,350)*0; LZ=np.arange(np.log(1.02),np.log(3.5),D); NZ=len(LZ)
MASK=np.zeros(N,bool)
for l,h in ((3600,3625),(3929,3940),(3964,3975),(5886,5902),(5768,5806),(6862,6925),(7588,7700),(9780,9900)): MASK|=(lam>l)&(lam<h)
def corr(a,t):      # sum over x of a(x) t(x - shift): shift k means template start moves by k pixels
    n=1<<int(np.ceil(np.log2(len(a)+len(t)))); return np.fft.irfft(np.fft.rfft(a,n)*np.conj(np.fft.rfft(t,n)),n)
def zcurve(num,den):
    s=np.where(den>0,num/np.sqrt(np.maximum(den,1e-30)),0); return s
def score(s,ok):      # in units of its own scatter over all other redshifts
    v=s[ok]; md=np.median(v); sc=1.4826*np.median(np.abs(v-md)); return np.where(ok,(s-md)/max(sc,1e-9),0)
def patt(r,iv,tm,lines,sign,sg):
    k=np.exp(-.5*(np.arange(-15,16)/sg)**2); a=np.convolve(r*iv,k,'same'); b=np.convolve(iv,k**2,'same'); L=np.where(b>0,sign*a/np.sqrt(np.maximum(b,1e-30)),0); g=b>0; L/=max(1.4826*np.median(np.abs(L[g]-np.median(L[g]))),1)
    if sign>0:      # a broad quasar line is not narrow glow: drop places where a four times wider bell fits better
        k2=np.exp(-.5*(np.arange(-48,49)/(4*sg))**2); a2=np.convolve(r*iv,k2,'same'); b2=np.convolve(iv,k2**2,'same'); L2=np.where(b2>0,a2/np.sqrt(np.maximum(b2,1e-30)),0); L=np.where(L2>1.1*L,np.minimum(L,2),L)
    out=np.zeros(NZ); wt=np.zeros(NZ); each=[]
    for nm,l,w in lines:
        p=np.round((np.log(l)+LZ-L0)/D).astype(int); q=(p>=20)&(p<N-20); v=np.where(q,L[np.clip(p,0,N-1)]*g[np.clip(p,0,N-1)],0); q&=g[np.clip(p,0,N-1)]; out+=w*np.minimum(v,20); wt+=w*w*q; each.append(np.where(q,v,np.nan))
    return np.where(wt>.8,out/np.sqrt(np.maximum(wt,.1)),0),wt>.8,np.array(each)
def run(f,w,tm=T0,el=EL,al=AL):
    w=np.where(MASK,0,w); r,iv,c=norm(f,w); r=np.where(iv>0,np.clip(r,-1.5,3),0); sn=float(np.median(np.sqrt(iv[iv>0])))*1.0
    # stars: template on log grid starting at LR[0]; shift k: LR[0]+k*D+... = X
    k0=int(round((LR[0]-L0)/D)); sh=np.round(LZ/D).astype(int)+k0; a=corr(r*iv,tm); b=corr(iv,tm**2); n=len(a); num=a[sh%n]; den=b[sh%n]; ok=den>.25*np.median(den[den>0]); S=zcurve(num,den); S=S-gaussian_filter1d(S,300); S=score(S,ok)
    rr=r-gaussian_filter1d(r*(iv>0),60); E,oe,Le=patt(rr,iv,None,el,1,4.); A,oa,La=patt(rr,iv,None,al,-1,4.); E=score(E,oe); A=score(A,oa); return S,E,A,Le,La,sn
def best(S,E,A,Le,La):      # limits raised after the first false-alarm test (see RULES)
    m=2      # patterns may sit 70 km/s apart
    from scipy.ndimage import maximum_filter1d as mf
    s,e,a=mf(S,2*m+1),mf(E,2*m+1),mf(A,2*m+1); L=mf(np.nan_to_num(Le),2*m+1,axis=1); K=mf(np.nan_to_num(La),2*m+1,axis=1); tot=np.minimum(np.maximum(s,0),20)**2+np.minimum(np.maximum(e,0),20)**2+np.minimum(np.maximum(a,0),20)**2
    ng=((L[[0,2,4,5]]>=5).sum(0)>=2)&((L>=3).sum(0)>=3)&((L[4]<10)|(L[3]>.18*L[4]))      # two of [O II], H-beta, [O III], H-alpha, and a third line of the list
    na=(K[0]>=4)&(K[1]>=4)&((K>=3.5).sum(0)>=4)                # both magnesium dips and two more
    c=(s>=7)|((s>=4)&(e>=5))|((s>=4)&na)|((e>=5)&na)|((e>=5)&ng)|((a>=6)&na)
    i=int(np.argmax(np.where(c,tot,0))) if c.any() else int(np.argmax(tot)); typ='' if not c.any() else 'limit' if s[i]<4 and e[i]<5 else 'firm'
    return dict(z=float(np.exp(LZ[i])-1),S=float(s[i]),E=float(e[i]),A=float(a[i]),nE=int((L[:,i]>=4.5).sum()),nA=int((K[:,i]>=3.5).sum()),typ=typ)
def false(rng): return T0[::-1].copy(),[(n,l*(1+rng.choice([-1,1])*rng.uniform(.01,.04)),w) for n,l,w in EL],[(n,l*(1+rng.choice([-1,1])*rng.uniform(.01,.04)),w) for n,l,w in AL]
