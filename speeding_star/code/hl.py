# tools: Gaia DR4 epoch photometry of a star, period search, amplitudes in three colours
import sys,os,csv,math,json,time,urllib.request,urllib.parse,numpy as np
from fast import gls
D='gep/'; os.makedirs(D,exist_ok=True)
def get(s):
    f=D+s+'.csv'
    if not os.path.exists(f):
        d=urllib.parse.urlencode(dict(RETRIEVAL_TYPE='EPOCH_PHOTOMETRY',ID='Gaia DR4 '+s,RELEASE='Gaia DR4',FORMAT='csv',DATA_STRUCTURE='DATAMODEL_GAIA')).encode()
        for k in range(4):
            try: b=urllib.request.urlopen(urllib.request.Request('https://gea.esac.esa.int/data-server/data',data=d,headers={'User-Agent':'research script'}),timeout=120).read(); break
            except Exception as e: er=e; time.sleep(5*(k+1))
        else: raise er
        open(f,'wb').write(b)
    return list(csv.DictReader(open(f)))
def bands(s):
    R=get(s); o={}
    for b in('g','bp','rp'):
        L=[]
        for r in R:
            try: t,F,e=float(r[b+'_obs_time']),float(r[b+'_flux']),float(r[b+'_flux_error'])
            except: continue
            if F>0 and e>0: L.append((t+2455197.5-2400000.5,F,e))
        a=np.array(sorted(L)).reshape(-1,3)
        if len(a)>5:
            m=np.median(a[:,1]); sd=1.4826*np.median(abs(a[:,1]-m)); a=a[(abs(a[:,1]-m)<max(8*sd,.6*m))]; m=np.median(a[:,1]); a=np.c_[a[:,0],a[:,1]/m-1,np.hypot(a[:,2]/m,.004)]
        o[b]=a
    return o
def sfit(t,y,e,f,nh=1):
    A=[np.ones_like(t)]
    for h in range(1,nh+1): A+=[np.cos(2*np.pi*h*f*t),np.sin(2*np.pi*h*f*t)]
    A=np.array(A).T; w=1/e; c,_,_,_=np.linalg.lstsq(A*w[:,None],y*w,rcond=None); r=y-A@c; s=np.sqrt(np.mean((r/e)**2)); C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]))*max(1,s*s)
    return c,np.sqrt(np.diag(C)),r
def search(s,fm=60,nsh=0):
    B=bands(s); a=B['g']; t,y,e=a.T; t0=t.mean(); T=np.ptp(t); df=.12/T; n=int((fm-.02)/df); P=gls(t-t0,y,1/e**2,.02,df,n); i=int(P.argmax()); f=.02+i*df
    ff=np.linspace(f-df,f+df,201); q=gls(t-t0,y,1/e**2,ff[0],ff[1]-ff[0],201); f=float(ff[q.argmax()]); pw=float(q.max())
    m=len(t); z=(m-3)/2*pw/(1-pw) if pw<1 else 999; # log10 false alarm, M = independent frequencies ~ T*fm
    lf=math.log10(T*fm)+(m-3)/2*math.log10(max(1-pw,1e-12))
    P[abs(.02+np.arange(n)*df-f)<3/T]=0; p2=float(P.max()); f2=float(.02+P.argmax()*df)
    out=dict(id=s,n=m,f=f,P=24/f,pw=pw,lfap=lf,pw2=p2,f2=f2,T=T,scat=float(np.std(y)),err=float(np.median(e)))
    for b in B:
        if len(B[b])>12:
            tt,yy,ee=B[b].T; c,ce,r=sfit(tt-t0,yy,ee,f); out['A_'+b]=float(np.hypot(c[1],c[2])); out['e_'+b]=float(np.hypot(ce[1],ce[2])/2**.5); out['ph_'+b]=float(math.atan2(-c[2],c[1])/(2*np.pi)%1)
            c2,ce2,_=sfit(tt-t0,yy,ee,f,2); out['h2_'+b]=float(np.hypot(c2[3],c2[4]))
    out['t0']=float(t0); return out
if __name__=='__main__':
    for s in sys.argv[1:]:
        o=search(s); print({k:(round(v,4) if isinstance(v,float) else v) for k,v in o.items()})
