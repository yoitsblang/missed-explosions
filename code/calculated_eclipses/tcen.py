# middle of an eclipse in TESS: trapezoid + straight line, only TESS data. python tcen.py -> tcen.json for all cached cutouts with a calculated date inside
import json,sys,os,numpy as np
from ana import *; from tess import *
def trap(x,D,q): h=D/2;return np.clip((h-np.abs(x))/np.maximum(h*(1-q),1e-3),0,1)
def cen(t,f,t0,w,D0):
    # t0 +- w search range
    m=(np.abs(t-t0)<w+2.5*D0+1.);t,f=t[m],f[m]
    if len(t)<30: return None
    st=max(1,int(round((20/1440)/np.median(np.diff(t)))));n=len(t)//st*st;t=t[:n].reshape(-1,st).mean(1);f=np.median(f[:n].reshape(-1,st),1)
    def sol(T,D,q,full=False):
        k=np.abs(t-T)<D*.5+max(1.,.8*D);x=t[k]-T;y=f[k]
        if k.sum()<15: return (9e9,None)
        A=np.stack([np.ones(k.sum()),x,x*x,-trap(x,D,q)],1);c,*_=np.linalg.lstsq(A,y,rcond=None);r=y-A@c
        return (1.4826*np.median(np.abs(r)) if full else np.abs(r).mean(),c,x,y,A@c)
    best=None
    for D in D0*np.array([.5,.75,1,1.4,2]):
        for q in(0,.4,.7):
            for T in np.arange(t0-w,t0+w,max(D/12,.02)):
                r=sol(T,D,q)
                if r[1] is None or r[1][3]<=0: continue
                z=r[1][3]/max(r[0],1e-4)
                if best is None or z>best[0]: best=(z,T,D,q)
    if best is None: return None
    z,T,D,q=best;sT,sD,sq=.03*D,.1*D,.1;rng=np.random.default_rng(1);cur=sol(T,D,q)[0]
    for _ in range(4000):
        a=T+rng.normal()*sT,abs(D+rng.normal()*sD),min(.95,abs(q+rng.normal()*sq));r=sol(*a)
        if r[1] is not None and r[1][3]>0 and r[0]<cur and D0*.25<a[1]<D0*4: cur=r[0];T,D,q=a
        elif _%400==399: sT*=.6;sD*=.6;sq*=.7
    r=sol(T,D,q,True);x=r[2];dep=r[1][3];left=((x<0)&(x>-D/2)).sum();right=((x>0)&(x<D/2)).sum();full=D/(20/1440)/2;ing=D*(1-q)/2
    return dict(T=T,D=D,q=q,dep=dep,rms=r[0],cover=[round(left/full,2),round(right/full,2)],e=max(.004,r[0]/dep*max(ing,.03)/np.sqrt(max(4,ing*72))*1.5))
if __name__=='__main__':
    import glob
    o=load();g=geom(o);ix={i:k for k,i in enumerate(o['id'])};C=json.load(open('cat.json'));R={}
    for f in sorted(glob.glob('tc/*.npz')):
        i,s=os.path.basename(f)[:-4].split('_');s=int(s);c=C.get(i)
        if not c: continue
        z=np.load(f);t,fl,b=lcurve(z['t'],z['F'],z['q'])
        for j,ss,T,e in c['tess']:
            if ss!=s: continue
            k=ix[int(i)];r=cen(t,fl,T,min(3,max(.6,3*e)),max(.2,g[f'd{j}'][k]))
            print(i,s,'kind',j,'calculated %.2f+-%.2f'%(T,e),{a:(round(b,4) if not isinstance(b,list) else b) for a,b in r.items()} if r else None,flush=True)
            if r: R.setdefault(i,[]).append(dict(s=s,j=j,**r))
    json.dump(R,open('tcen.json','w'))
