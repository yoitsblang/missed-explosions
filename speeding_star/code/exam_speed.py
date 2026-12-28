# exam of WDJ081751: ASAS-SN g light, one phase per calendar year against the steady clock, then constant + s x frozen curve. written and tried on made-up data BEFORE the real data came
# exam_speed.py <csv> | sim <seed> <s> <percent swing seen> <percent error of one picture>
import sys,csv,io,numpy as np
P0=1/40.16976448; TM=57951.954540; C=np.array([[float(x) for x in l.split(',')] for l in open('curve.csv').read().split('\n')[1:] if l]); yr=lambda t:2000+(np.asarray(t)-51544.5)/365.25
def load(txt,b='g'):
    R=[r for r in csv.DictReader(l for l in io.StringIO(txt) if not l.startswith('#')) if r['flux'] and r['band']==b]; ap={r['aperture'] for r in R}; ap=sorted(ap,key=lambda a:-sum(r['aperture']==a for r in R))[0]; R=[r for r in R if r['aperture']==ap and float(r['flux_err'])>0]
    return np.array([float(r['bjd'])-2400000.5 for r in R]),np.array([float(r['flux']) for r in R]),np.array([float(r['flux_err']) for r in R]),np.array([r['camera']+r['field'] for r in R])
def norm(t,f,e,cam):
    y=np.full(len(t),np.nan); s=y.copy()
    for c in np.unique(cam):
        for u in np.unique((t[cam==c]//60).astype(int)):
            i=(cam==c)&((t//60).astype(int)==u)
            if i.sum()<10: continue
            m=np.median(f[i]); 
            if m<=0: continue
            y[i]=f[i]/m-1; s[i]=np.hypot(e[i]/m,.005); s[i]*=max(1,1.48*np.median(abs(y[i]))/np.median(s[i]))
    g=np.isfinite(y)&(abs(y)<4*s)&(s<.25); return t[g],y[g],s[g]
def run(t,f,e,cam,quiet=False):
    t,y,s=norm(t,f,e,cam); Y=yr(t); R=[]
    for a in range(int(Y.min()),int(Y.max())+1):
        k=(Y>=a)&(Y<a+1)
        if k.sum()<60: continue
        w=1/s[k]; q=2*np.pi*(t[k]-TM)/P0; X=np.stack([np.ones(k.sum()),np.cos(q),np.sin(q)],1)*w[:,None]; c,*_=np.linalg.lstsq(X,y[k]*w,rcond=None); r=y[k]*w-X@c; V=np.linalg.inv(X.T@X)*max(1,(r@r)/(k.sum()-3)); A=np.hypot(c[1],c[2]); eA=np.sqrt((V[1,1]+V[2,2])/2)
        # noise check with 200 other beats in the same data
        nz=[]; 
        for d in np.linspace(.07,3.7,200): q2=q*(1+d/40.17); X2=np.stack([np.ones(k.sum()),np.cos(q2),np.sin(q2)],1)*w[:,None]; z,*_=np.linalg.lstsq(X2,y[k]*w,rcond=None); nz.append(z[1]**2+z[2]**2)
        eA=max(eA,np.sqrt(np.mean(nz)/2)); early=-np.arctan2(c[2],c[1])/2/np.pi*P0*1440; R.append((Y[k].mean(),early,eA/A/2/np.pi*P0*1440,A,A/eA,int(k.sum())))
        if not quiet: print('  %d: %d pictures, swing %.1f %% (%.1f errors), early %.1f +- %.1f min%s'%(a,k.sum(),100*A,A/eA,early,R[-1][2],'' if A/eA>4 else '  not used'))
    R=np.array([r for r in R if r[4]>4]); 
    if len(R)<4: print('VERDICT BY THE RULE: NO ANSWER (only %d usable years)'%len(R)); return None
    v=np.interp(R[:,0],C[:,0],C[:,1]); X=np.stack([np.ones(len(R)),v],1)/R[:,2:3]; c,*_=np.linalg.lstsq(X,R[:,1]/R[:,2],rcond=None); r=R[:,1]/R[:,2]-X@c; red=max(1,(r@r)/(len(R)-2)); es=np.sqrt(np.linalg.inv(X.T@X)[1,1]*red); S=c[1]
    vd='SURVIVES' if abs(S-1)<=2*es and S>3*es else('FAILS' if (abs(S)<=2*es and es<=.33) or S<-2*es else 'NO ANSWER'); print('  s = %.2f +- %.2f (constant %.1f min, scatter %.1f)  VERDICT BY THE RULE: %s'%(S,es,c[0],red**.5,vd)); return S,es
if __name__=='__main__':
    if sys.argv[1]!='sim': run(*load(open(sys.argv[1],encoding='utf8').read()))
    else:
        rng=np.random.default_rng(int(sys.argv[2])); s,A,er=map(float,sys.argv[3:6]); n=np.unique(rng.integers(0,int(365.25*8.6),1700)); t=np.concatenate([58200+u+rng.uniform(0,.35)+np.arange(3)*.0012 for u in n]); t=t[(yr(t)%1<.62)|(yr(t)%1>.8)]; ea=s*np.interp(yr(t),C[:,0],C[:,1])/1440; f=30*(1+A/100*np.cos(2*np.pi*(t+ea-TM)/P0)+rng.normal(0,er/100,len(t))); run(t,f,f*0+30*er/100,np.where(rng.random(len(t))<.5,'bh','bE').astype(str),quiet=True)
