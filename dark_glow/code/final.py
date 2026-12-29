# DARK GLOW final form. final.py false i n | plant i n g | sum | (after freezing) true i n first|later|all
# like mass.py runx, plus: the glow is dimmed by the Milky Way's dust in front (SFD map, tile mean; CCM near-infrared law), tile list by file.
import os,sys
for v in('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[v]='1'
import glob,json,numpy as np,ld; from mass import *
EBV=np.load('dust/ebv32.npy')
def loadf(files,bmin=20):
    g0=ld.glob.glob
    class G: glob=staticmethod(lambda p:files)
    ld.glob=G; d=ld.load(bmin); ld.glob=glob; d['ebv']=EBV[d['n']]; return d
def tr(d,x): return 10**(-.4*.404*x**-1.61*3.1*.86*d['ebv'])
def runf(d,cents,S,xs,unblind=False,inj=None,sel=None):
    if not unblind: assert all(sep(c,TRUE)>60 for c in cents),'true halo is sealed'
    if sel is not None: d={k:(v[sel] if isinstance(v,np.ndarray) and len(v)==len(sel) else v) for k,v in d.items()}
    I0=d['I']; N=len(I0); T=prep(d); T=np.c_[np.ones(N),(T-T.mean(0))/T.std(0)]; H0=np.stack([D(d['l'],d['b'],*c)/D0 for c in cents],1); nc=len(cents); pt=np.unique(d['n']//64,return_inverse=True)[1]; P=pt.max()+1; o=np.argsort(pt,kind='stable'); e=np.r_[0,np.cumsum(np.bincount(pt))]; T=T[o]
    A=np.zeros((len(xs),nc)); J=A.copy(); s2=np.full(102,np.inf); s2[OK]=S**2
    for q,x in enumerate(xs):
        t=tr(d,x); H=(H0*t[:,None]); H=(H-H.mean(0))[o]; f=resp(x); I=I0 if inj is None else I0+np.outer(D(d['l'],d['b'],*inj[0])/D0*t,f*inj[1](x)); I=I[o]; tg=f>.03; u=np.where(tg,f/s2,0); u/=(u*f).sum(); near1=np.zeros(102,bool); ti=np.nonzero(tg)[0]; near1[max(ti.min()-1,0):ti.max()+2]=True; near1|=f>.002
        use=[k for k in OK if not near1[k]]; X=I[:,use]; m=np.median(X,0); X=(X-m)/(1.4826*np.median(abs(X-m),0)); M=np.c_[T,X]; p=M.shape[1]; y=I[:,ti]@u[ti]; sc=1.4826*np.median(abs(y-np.median(y))); y=(y-np.median(y))/sc; w=np.ones(N); R=np.eye(p)*1e-9*N
        for _ in range(5):
            Mw=M*w[:,None]; c=np.linalg.solve(M.T@Mw+R,Mw.T@y); r=y-M@c; sd=1.4826*np.median(abs(r)); a=abs(r)/sd; w=np.where(a<2,1,2/np.maximum(a,1e-9))*(a<7)
        fr=(a<2).sum()/w.sum(); Z=np.c_[M,H,y]; Zw=Z*w[:,None]; G=np.stack([Z[e[i]:e[i+1]].T@Zw[e[i]:e[i+1]] for i in range(P)]); Gs=G.sum(0)
        def est(F): K=np.linalg.solve(F[...,:p,:p]+R,F[...,:p,p:]); C=F[...,p:,p:]-np.swapaxes(F[...,:p,p:],-1,-2)@K; i=np.arange(nc); return C[...,i,nc]/C[...,i,i]
        a0=est(Gs); aj=est(Gs-G); A[q]=a0*sc/fr; J[q]=np.sqrt((P-1)/P*((aj-aj.mean(0))**2).sum(0))*sc/fr
    return A,J
DX=np.array([DET[OK[np.argmin(abs(LAM[OK]-x))]] for x in XG]); UX=np.array([unit(x) for x in XG])
def join(tag):
    Z=[np.load(f) for f in sorted(glob.glob(f'ff_{tag}_*.npz'))]; q=np.concatenate([z['q'] for z in Z]); o=np.argsort(q); assert len(q)==len(XG),(tag,len(q)); return [np.concatenate([z[k] for z in Z])[o] for k in 'AJ']
def infl(A,J): z=A/J; s=np.array([z[DX==k].std() for k in range(1,7)]); return np.maximum(1,s)[DX-1]
if __name__=='__main__':
    m=sys.argv[1]; F1=[l.strip() for l in open('first.txt')]
    if m in('false','plant','true'):
        i,n=int(sys.argv[2]),int(sys.argv[3]); qs=np.arange(len(XG))[i::n]; which=sys.argv[4] if m!='plant' else 'first'; al=sorted(glob.glob('out/s_*.npz')); al=[f.replace('\\','/') for f in al]; files={'first':F1,'later':[f for f in al if f not in F1],'all':al}[which]; d=loadf(files); _,_,S,_=run(d,FALSE[:1])
        if m=='false': A,J=runf(d,FALSE,S,XG[qs]); np.savez(f'ff_false{which}_{i}.npz',q=qs,A=A,J=J,nt=len(d['n']))
        if m=='plant':
            g=float(sys.argv[4]); A=np.zeros((len(qs),6)); J=A.copy(); C=FALSE[1::5]
            for a,c in enumerate(C): B,JB=runf(d,[c],S,XG[qs],inj=(c,lambda x:unit(x)*(g/1e-11)**2)); A[:,a],J[:,a]=B[:,0],JB[:,0]
            np.savez(f'ff_plant{g:.0e}_{i}.npz',q=qs,A=A,J=J)
        if m=='true':
            assert os.path.exists('FROZEN.txt'); A,J=runf(d,[TRUE],S,XG[qs],unblind=True); np.savez(f'ff_true{which}_{i}.npz',q=qs,A=A,J=J,nt=len(d['n']))
        print(m,which,i,'tiles',len(d['n']))
    if m=='sum':
        A,J=join('falsefirst'); z=A/J; I=infl(A,J); print('spread of false halos per detector',[round(float(I[DX==k][0]),2) for k in range(1,7)]); mx=np.sort(z.max(0)); print('highest z of each of the 30 false halos',np.round(mx,1)); kn=np.array([bool(near(x)) for x in XG]); mk=np.sort(z[~kn].max(0)); print('same without known lines (%d of %d colours)'%((~kn).sum(),len(XG)),np.round(mk,1))
        mz=(z/I[:,None])[~kn].max(0); print('in units of the spread',np.round(np.sort(mz),1))
        for g in sys.argv[2:]:
            B,JB=join('plant%.0e'%float(g)); G=1e-11*np.sqrt((np.maximum(B,0)+1.645*JB*I[:,None])/UX[:,None]); print('planted',g,'limit below the planted value (should be 5 %% or less): %.1f %%'%(100*(G<float(g)).mean()),'without known lines %.1f %%'%(100*(G<float(g))[~kn].mean()),'comes back at (median) %.2f'%np.median(((B-A[:,1::5])/UX[:,None]/(float(g)/1e-11)**2)))
