# exact eclipse times by template: etv.py <id> <ra> <dec> <P> <Tmain> <phase2> <D main d> <D second d>
import sys,glob,re,json,numpy as np
from tess import cut,lcurve,sectors
i=sys.argv[1]; ra,de,P,T,p2,D1,D2=map(float,sys.argv[2:9])
A=[]
for s in sorted(sectors(i,ra,de)):
    try: t,y,b=lcurve(*cut(i,ra,de,s))
    except Exception as e: print(s,'fault',str(e)[:60]); continue
    k=np.isfinite(y); A.append((s,t[k],y[k]))
def ecl(t,y,c,D):
    k=(abs(t-c)<1.6*D); 
    if k.sum()<12: return None
    x,f=t[k]-c,y[k]; o=abs(x)>.62*D
    if (o&(x<0)).sum()<4 or (o&(x>0)).sum()<4 or (abs(x)<.3*D).sum()<3: return None
    q=np.polyfit(x[o],f[o],1); return x,f/np.polyval(q,x)
out={}
for nm,ph,D in(('main',0,D1),('second',p2,D2)):
    E=[]
    for s,t,y in A:
        for n in range(int(np.ceil((t.min()-T-ph*P)/P)),int(np.floor((t.max()-T-ph*P)/P))+1):
            c=T+(n+ph)*P; e=ecl(t,y,c,D)
            if e: E.append([s,n,c,*e])
    # template: iterate mean shape, symmetric not required
    sh=np.zeros(len(E)); sc=np.ones(len(E)); g=np.linspace(-1.5*D,1.5*D,241)
    for it in range(8):
        X=np.concatenate([e[3]-h for e,h in zip(E,sh)]); Y=np.concatenate([1-(1-e[4])/a for e,a in zip(E,sc)]); o=np.argsort(X); X,Y=X[o],Y[o]
        w=D/14; tm=np.array([np.average(Y[abs(X-q)<3*w],weights=np.exp(-.5*((X[abs(X-q)<3*w]-q)/w)**2)) if (abs(X-q)<3*w).sum()>3 else 1 for q in g])
        for j,e in enumerate(E):
            H=np.linspace(-.02,.02,401); r=[]
            for h in H:
                m=1-np.interp(e[3]-h,g,tm); a=(m*(1-e[4])).sum()/(m*m).sum(); r.append((((1-e[4])-a*m)**2).sum())
            r=np.array(r); k=r.argmin(); sh[j]=H[k]; m=1-np.interp(e[3]-H[k],g,tm); sc[j]=(m*(1-e[4])).sum()/(m*m).sum(); n=len(e[3]); k2=np.where(r<r[k]*(1+1/(n-3)))[0]; e[5:]=[max(1e-4,(H[k2[-1]]-H[k2[0]])/2)]
        sh-=np.median(sh)*0
    out[nm]=[(int(e[0]),int(e[1]),float(e[2]+h),float(e[5]),float(a)) for e,h,a in zip(E,sh,sc)]
for nm,L in out.items():
    n=np.array([l[1] for l in L]); t=np.array([l[2] for l in L]); e=np.array([l[3] for l in L]); c=np.polyfit(n,t,1,w=1/np.hypot(e,2e-4)); r=t-np.polyval(c,n)
    print(nm,'P %.6f'%c[0],'T0 %.5f'%c[1]); [print('   s%d n%d %.5f +-%.5f  depth x%.2f  late by %+.1f min (+-%.1f)'%(*l,1440*q,1440*l[3])) for l,q in zip(L,r)]
    if len(L)>5: c2=np.polyfit(n,t,2,w=1/np.hypot(e,2e-4)); r2=t-np.polyval(c2,n); print('   chi2 line %.0f, curve %.0f for %d'%(((r/np.hypot(e,2e-4))**2).sum(),((r2/np.hypot(e,2e-4))**2).sum(),len(L)),'quadratic %.2e +- '%c2[0])
json.dump(out,open(f'etv_{i}.json','w'))
