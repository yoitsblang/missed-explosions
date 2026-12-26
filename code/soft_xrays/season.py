# season medians of one galaxy, each field+filter alone, corrected by neighbours of the same nights; also the same for galaxies-like neighbours as a control
import sys,json,itertools,numpy as np
from snad import cone
ra,de=map(float,sys.argv[1:3]); nights='-n' in sys.argv; j={}
for a,b in itertools.product((-2,-1,0,1,2),(-2,-1,0,1,2)):
    if abs(a)+abs(b)>3: continue
    k=cone(ra+a*80/3600/np.cos(np.radians(de)),de+b*80/3600,57); j.update(k if 'err' not in k else {})
S={}
for o,v in j.items():
    if not isinstance(v,dict): continue
    m=v['meta']; p=np.array([(x['mjd'],x['mag'],x['magerr']) for x in v['lc'] if x.get('catflags',0)==0])
    if len(p)<30: continue
    S[o]=(m['filter'],m['fieldid'],m['rcid'],p[np.argsort(p[:,0])],3600*np.hypot((m['coord']['ra']-ra)*np.cos(np.radians(de)),m['coord']['dec']-de))
def corr(o,D=.8):
    f,fi,rc,p,_=S[o]; med=np.median(p[:,1]); N=[x[3] for k,x in S.items() if x[:3]==(f,fi,rc) and k!=o and abs(np.median(x[3][:,1])-med)<D]; out=[]
    for t,m,e in p:
        z=[q[i,1]-np.median(q[:,1]) for q in N for i in [np.argmin(abs(q[:,0]-t))] if abs(q[i,0]-t)<.001]
        if len(z)>2: out.append((t,m-med-np.median(z),e))
    return np.array(out),len(N)
def seasons(c):
    # season = Aug 1 to Jul 31; nights first
    d=np.floor(c[:,0]); N=np.array([(t,np.median(c[d==t,1]),(d==t).sum()) for t in np.unique(d)]); y=np.floor((N[:,0]-58331)/365.25); R=[]
    for s in np.unique(y):
        w=N[y==s,1]
        if len(w)>=4: R.append((int(2018+s),len(w),float(np.median(w)),1.25*1.4826*float(np.median(abs(w-np.median(w))))/np.sqrt(len(w))))
    return R,N
if __name__=='__main__':
    for o,x in S.items():
        if x[4]<1.5:
            c,n=corr(o)
            if len(c)<20: continue
            R,N=seasons(c); print(x[0],x[1],'neighbours',n,'|',' '.join(f"{a}/{(a+1)%100}:{m:+.3f}±{e:.3f}({k})" for a,k,m,e in R))
            if nights: print('   nights',[(int(t),round(m,2),int(k)) for t,m,k in N if 58700<t<58960])
