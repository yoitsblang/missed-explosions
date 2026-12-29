# own quasar fit, blind to DESI's redshift: quasar shapes (Redrock's public templates) + smooth curve, every redshift from 0.05 to 5.5
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,glob,json,numpy as np
P=4; D=1e-4*P; L0=3.5575; N=int((3.9915-L0)/D); G=L0+D*np.arange(N); x=np.linspace(-1,1,N); POL=np.array([x**0,x,x*x,x**3])
def tpl(f,l0):
    from astropy.io import fits
    t=fits.getdata(f).astype(float); n=t.shape[1]//P*P; t=t[:,:n].reshape(len(t),-1,P).mean(2); l=l0+1e-4*(P-1)/2; k0=int(np.ceil((l-L0)/D)); g=L0+D*np.arange(k0,k0+t.shape[1]-1); src=l+D*np.arange(t.shape[1]); return np.array([np.interp(g,src,a) for a in t]),k0
def load():
    F='rr/tpl.npz'
    if not os.path.exists(F): a,ka=tpl('rr/rrtemplate-QSO-LOZ-v1.1.fits',3.1236); b,kb=tpl('rr/rrtemplate-QSO-HIZ-v1.2.fits',2.6471); np.savez(F,a=a,ka=ka,b=b,kb=kb)
    q=np.load(F); return [(q['a'],int(q['ka'])),(q['b'],int(q['kb']))]
def spec(t):
    d=np.load(f'sp/{t}.npz'); s=np.zeros(N); w=np.zeros(N)
    for c in 'BRZ':
        wv,f,i=d[c+'w'],d[c+'f'].astype(float),d[c+'i'].astype(float); k=np.floor((np.log10(wv)-L0)/D+.5).astype(int); m=(k>=0)&(k<N)&(i>0)&np.isfinite(f); s+=np.bincount(k[m],(f*i)[m],N); w+=np.bincount(k[m],i[m],N)
    f=np.where(w>0,s/np.maximum(w,1e-30),0); return f,w
SKY=[(5565,5590),(6295,6306),(7586,7700),(9300,9700)]; MW=np.ones(N,bool)
for a,b in SKY: MW&=~((10**G>a)&(10**G<b))
def fit(f,w,T):
    m=MW&(w>0); w=np.where(m,w,0); med=np.median(abs(f[m])) or 1; w=1/(1/np.maximum(w,1e-30)+(.04*med)**2)*m; f=f*m; res=[]
    c0=np.linalg.solve((POL*w)@POL.T,(POL*w)@f); r=f-c0@POL; chi0=(w*r*r).sum(); nb=int(m.sum())
    for ti,(t,k0) in enumerate(T):
        n=t.shape[1]
        # template pixel j sits at grid k0+j at z=0; at shift s at k0+j+s. need cover 0..N-1
        S=np.arange(max(int(np.log10(1.05)/D),N-k0-n),min(-k0,int(np.log10(6.5)/D))+1); S=S[(S+k0<=0)&(S+k0+n>=N)]
        nt=len(t); M=nt+len(POL); W=np.lib.stride_tricks.sliding_window_view(t,N,axis=1)[:,-(S+k0)]  # nt,ns,N
        A=np.zeros((len(S),M,M)); b=np.zeros((len(S),M)); Ww=W*w; A[:,:nt,:nt]=np.einsum('isk,jsk->sij',Ww,W); A[:,:nt,nt:]=np.einsum('isk,jk->sij',Ww,POL); A[:,nt:,:nt]=A[:,:nt,nt:].transpose(0,2,1); A[:,nt:,nt:]=(POL*w)@POL.T
        b[:,:nt]=np.einsum('isk,k->si',Ww,f); b[:,nt:]=(POL*w)@f
        sc=np.sqrt(np.einsum('sii->si',A)); A/=sc[:,:,None]*sc[:,None,:]; A+=1e-9*np.eye(M); b/=sc; c=np.linalg.solve(A,b[...,None])[...,0]; chi=(w*f*f).sum()-(c*b).sum(1); z=10**(S*D)-1
        res+=[(chi[i],z[i],ti,(c[i]/sc[i]).tolist(),int(S[i])) for i in range(len(S))]
    res.sort(key=lambda r:r[0]); o=[]
    for r in res:
        if all(abs(np.log((1+r[1])/(1+q[1])))>.01 for q in o): o.append(r)
        if len(o)==4: break
    return dict(chi0=chi0/nb,n=nb,best=[(round(r[0]/nb,4),round(r[1],4),r[2],r[3],r[4]) for r in o])
if __name__=='__main__':
    T=load(); F='fit.json'; R=json.load(open(F)) if os.path.exists(F) else {}
    for p in glob.glob('sp/*.npz'):
        t=os.path.basename(p)[:-4]
        if t in R: continue
        try: R[t]=fit(*spec(t),T)
        except Exception as e: R[t]=dict(err=repr(e)[:100])
    json.dump(R,open(F,'w')); print(len(R),sum('err' in r for r in R.values()),[r for r in R.values() if 'err' in r][:2])
