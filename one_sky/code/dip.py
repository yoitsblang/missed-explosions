# ONE SKY, the question. dip.py fake  = directions shuffled, made-up dipoles (may be run as often as wanted) ; dip.py real = the one look
import sys,json,numpy as np,std; from std import *
mode=sys.argv[2]; CUT=json.load(open('cuts.json')); rng=np.random.default_rng(20261228)
def lb(l,b):                                         # galactic -> equatorial unit vector
    R=np.array([[-.0548755604,-.8734370902,-.4838350155],[.4941094279,-.4448296300,.7469822445],[-.8676661490,-.1980763734,.4559837762]]); l,b=np.radians(l),np.radians(b); return R.T@np.array([np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)])
CL=[('Cosmicflows-4, Stiskalek 2025',.087,.019,127,10),('Boubel 2025',.063,.016,142,52),('Pantheon+, Stiskalek 2025',.049,.013,135,-49)]
def ok2(r): return r['ztf'] or len([x for x in r['ph'] if -15<=x<=50])>1
def sample(**kw): o=cut(load(),**{**CUT,'nn':1,**kw},need=ok2); return o
def prep(o):
    g=klass(o); d=arr(o); Z=steps(o); p,r,e,k=solve(d,g,Z); o=[x for x,q in zip(o,k) if q]; N=np.array([nhat(S[x['id']]['ra'],S[x['id']]['dec']) for x in o]); return o,p,r[k],e[k],N,d['z'][k],Z[k]
def fit(r,e,N,z,two,u=None):                         # u given: one amplitude along u, else three free components. Nuisance: zero point, step of date class, slope, stream with prior 150 km/s
    w=1/e; P=2.17/(C*z)[:,None]*N; Dm=(N@u)[:,None] if u is not None else N; X=np.column_stack([Dm,np.ones(len(r)),two,(z-.05)*100,P]); pr=np.zeros(X.shape[1]); pr[-3:]=1/150.**2; pr[Dm.shape[1]+1:Dm.shape[1]+4]=1/.3**2
    A=(X*w[:,None]).T@(X*w[:,None])+np.diag(pr); Cv=np.linalg.inv(A); b=Cv@((X*w[:,None]).T@(r*w)); m=Dm.shape[1]; return b[:m],Cv[:m,:m]
if __name__=='__main__':
    o,p,r,e,N,z,two=prep(sample()); print('supernovae used',len(o),'| error expected on each of three axes, from the shuffled sky only:')
    if mode=='fake':
        for amp in(0.,.049,.087):
            U,Q,H=[],[],[]; 
            for t in range(300):
                i=rng.permutation(len(r)); u=rng.normal(size=3); u/=np.linalg.norm(u); st=rng.normal(size=3)*150.; y=r[i]+amp*(N@u)+2.17/(C*z[i])*(N@st); D,V=fit(y,e[i],N,z[i],two[i]); a,v=fit(y,e[i],N,z[i],two[i],u); U.append(a[0]); Q.append((a[0]-amp)/v[0,0]**.5); H.append(abs(Q[-1])<1)
            print(f'  hidden {amp:.3f}: found on average {np.mean(U):.4f} +- {np.std(U)/300**.5:.4f} (single error {np.std(U):.4f}), within one error {np.mean(H)*100:.0f}% (allowed 58 to 78), spread of pulls {np.std(Q):.2f}')
        for n,A,s,l,b in CL:
            u=lb(l,b); a,v=fit(r[rng.permutation(len(r))],e,N,z,two,u); print(f'  {n}: error along its arrow {v[0,0]**.5:.4f} mag, claim {A} = {A/v[0,0]**.5:.1f} of our errors; both errors together {A/(v[0,0]+s*s)**.5:.1f}')
    if mode=='real':
        def show(tag,o,p,r,e,N,z,two,long=False):
            print(f'== {tag}: {len(r)} supernovae')
            for n,A,s,l,b in CL:
                a,v=fit(r,e,N,z,two,lb(l,b)); D,V=fit(r,e,N,z,two); u=lb(l,b); q=v[0,0]**.5; print(f'  {n:30s} claim {A:+.3f} +- {s:.3f} | here {a[0]:+.4f} +- {q:.4f} ({a[0]/q:+.1f} from zero, {(a[0]-A)/(q*q+s*s)**.5:+.1f} from the claim) | from the free fit {u@D:+.4f} +- {(u@V@u)**.5:.4f}')
            D,V=fit(r,e,N,z,two); c=float(D@np.linalg.inv(V)@D); R=np.array([[-.0548755604,-.8734370902,-.4838350155],[.4941094279,-.4448296300,.7469822445],[-.8676661490,-.1980763734,.4559837762]]); g=R@D
            print(f'  free: size {np.linalg.norm(D):.4f} mag towards l {np.degrees(np.arctan2(g[1],g[0]))%360:.0f} b {np.degrees(np.arcsin(g[2]/np.linalg.norm(g))):.0f} | ra {np.degrees(np.arctan2(D[1],D[0]))%360:.0f} dec {np.degrees(np.arcsin(D[2]/np.linalg.norm(D))):.0f} | chi2 {c:.1f} for 3',end='')
            if long:
                k=0
                for t in range(10000): i=rng.permutation(len(r)); d,v=fit(r[i],e[i],N,z[i],two[i]); k+=float(d@np.linalg.inv(v)@d)>=c
                print(f' | shuffled skies at least as strong: {k/100:.2f}%')
            else: print()
            return D,V
        full=show('ALL',o,p,r,e,N,z,two,True); src=np.array([x['src'] for x in o]); de=np.degrees(np.arcsin(N[:,2])); G=np.array([S[x['id']]['G'] for x in o]); eb=np.array([x['ebv'] for x in o])
        def part(tag,m): return show(tag,None,p,r[m],e[m],N[m],z[m],two[m])
        part('without our own types',src!='N')
        for a,b,m in(('north of the equator','south',de>0),('near, z<.045','far',z<.045),('bright','faint',G<np.median(G)),('little dust','more dust',eb<np.median(eb)),('two nights only','better dated',two[:,0]==1)):
            D1,V1=part(a,m); D2,V2=part(b,~m); d=D1-D2; print(f'  >> halves differ by chi2 {float(d@np.linalg.inv(V1+V2)@d):.1f} for 3 (limit 2.5 errors = 10.4)')
        for zl in(.015,.025,.03): show(f'z above {zl}',*prep(sample(zlo=zl)))
