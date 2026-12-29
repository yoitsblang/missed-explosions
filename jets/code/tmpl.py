# stack of quiet DESI galaxies = the dips of old stars
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,time,numpy as np; sys.path.insert(0,'DATA/infall'); from spg import post
from scipy.ndimage import gaussian_filter1d
W=3600+.8*np.arange(7781); D=1.15e-4; L0=np.log(3600.); N=8740; K=np.floor((np.log(W)-L0)/D+.5).astype(int); LR=np.arange(np.log(2600.),np.log(9000.),D); G=[]
def reb(s):
    f,v=np.array(s['flux'],float),np.array(s['ivar'],float); v[~np.isfinite(v)|~np.isfinite(f)]=0; f[v<=0]=0; w=np.bincount(K,v,N); return np.bincount(K,v*f,N)/np.maximum(w,1e-30)*(w>0),w
def smooth(f,w,sg):
    a=gaussian_filter1d(f*w,sg); b=gaussian_filter1d(w,sg); return a/np.maximum(b,1e-30)
def norm(f,w,sg=350,it=3):      # high-pass: divide by a wide smooth curve (sigma 350 pixels = 12,000 km/s), lines clipped out
    m=w>0; c=smooth(f,w,sg)
    for _ in range(it):
        r=(f-c)*np.sqrt(w); s=1.4826*np.median(np.abs(r[m])); ok=np.abs(r)<3*max(s,1); c=smooth(f,w*ok,sg)
    return f/np.where(np.abs(c)>1e-6,c,1)-1,w*c**2,c
if __name__=='__main__':
    P=[]
    for z in (.12,.2,.3,.4,.5,.6,.7,.8):
        q=post('find',dict(limit=70),dict(outfields=['sparcl_id','specid','redshift'],search=[['data_release','DESI-DR1'],['specprimary',True],['spectype','GALAXY'],['redshift_warning',0,0],['redshift',z,z+.004]]))[1:]; time.sleep(1.5)
        for s in post('spectras',dict(include='specid,flux,ivar,redshift',format='json'),[x['sparcl_id'] for x in q[:50]])[1:]: P.append((s['redshift'],*reb(s)))
        print(z,len(q),len(P),flush=True); time.sleep(1.5)
    A=np.zeros(len(LR)); B=np.zeros(len(LR)); n=0; keep=[]
    for z,f,w in P:
        r,iv,c=norm(f,w); g=np.log1p(z); X=L0+D*np.arange(N)-g; R=np.interp(LR,X,r,0,0); V=np.interp(LR,X,iv,0,0); V[(LR<X[0])|(LR>X[-1])]=0
        def ew(l,h=8): i=(LR>np.log(l-h))&(LR<np.log(l+h)); return (R[i]*V[i]).sum()/max(V[i].sum(),1e-9),max(V[i].sum(),1e-9)**-.5
        o=ew(3728.8); k=ew(3934.8); h=ew(3969.6)
        if o[0]>max(2*o[1],.05) or k[0]>-.08: continue
        sn=np.median(np.sqrt(V[V>0])); V=np.minimum(V,sn**2*4)/sn**1; A+=R*V; B+=V; n+=1
    T=A/np.maximum(B,1e-9)*(B>0); np.savez('tmpl.npz',LR=LR,T=T,B=B); print('quiet galaxies',n,'of',len(P)); 
    for l in (3934.8,3969.6,4305,4341,4862,5176,5270,5893,3728.8,5008.2,6564.6): i=np.argmin(abs(LR-np.log(l))); print(l,round(float(T[i-6:i+7].mean()),3))
