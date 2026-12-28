# standardise blind: no directions in here. std.py <mode> ; prints only scatter and slopes, writes resid_<mode>.json
import sys,json,glob,numpy as np
from scipy.optimize import minimize
from math import radians as R
from prep import table,better
mode=sys.argv[1]; S=better(table()); C=299792.458
def nhat(ra,de): a,d=np.radians(ra),np.radians(de); return np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)])
CMB=nhat(167.94,-6.94)                                # l 264.02 b 48.25
def zc(s): return (1+s['z'])*(1+369.8/C*float(nhat(s['ra'],s['dec'])@CMB))-1      # frame of the cosmic background
def dm(z,z0=None): q=-.55; j=1.; return 5*np.log10(C*z/70*(1+(1-q)*z/2-(1-q-3*q*q+j)*z*z/6))+25
def load():
    A=[]
    for f in glob.glob(f'fit_{mode}_*.jsonl'):
        for l in open(f):
            r=json.loads(l)
            if 'why' not in r: r['zq']=S[r['id']]['zq']; r['zc_ztf']=r.get('zc'); r['zc']=zc(S[r['id']]); A.append(r)
    return A
def cut(A,zlo=.02,zhi=.10,dust=.25,sn=5,x1=3,c=.4,ex=.0,sig=1.,early=25,br=9.,cd=1e9,nn=2,need=None):
    o=[]
    for r in A:
        p=r['ph']; n=len([x for x in p if -15<=x<=50]); ok=zlo<r['zc']<zhi and r['ebv']<dust and r['sn']>=sn and n>=nn and any(-10<=x<=early for x in p) and abs(r['x1'])<x1 and abs(r['c'])<c
        v=np.array(r['cov']); s=6.25*v[1][1]+.14**2*v[2][2]+9*v[3][3]-5*.14*v[1][2]+5*3*v[1][3]-2*.14*3*v[2][3]
        if ok and s>0 and s**.5<sig and r['bG']<br*r['pk'] and r['chi']/max(1,r['nd']-2)<cd and n>=nn and (need is None or need(r)): o.append(r)
    return o
def arr(o): 
    V=np.array([r['cov'] for r in o]); return dict(mB=np.array([r['mB'] for r in o]),x1=np.array([r['x1'] for r in o]),c=np.array([r['c'] for r in o]),z=np.array([r['zc'] for r in o]),V=V,ebv=np.array([r['ebv'] for r in o]))
def errs(d,a,b): V=d['V']; return 6.25*V[:,1,1]+a*a*V[:,2,2]+b*b*V[:,3,3]-5*a*V[:,1,2]+5*b*V[:,1,3]-2*a*b*V[:,2,3]      # cov is of (t0, log x0, x1, c); mB=-2.5 log x0
def klass(o):                                       # leftover scatter is fitted for each kind of supernova on its own
    return np.array([(0 if r['ztf'] or len(r['ph'])>2 else 1)+(0 if r['zq']!='register' else 2) for r in o])
def steps(o):                                       # one free step each for: two nights without any date, date from Pantheon+, date from other public curves
    return np.array([[float(not(r['ztf'] or len(r['ph'])>2)),float(r.get('dsrc')=='pan'),float(r.get('dsrc')=='osc')] for r in o])
def solve(d,k0,Z,clip=3.5):                      # alpha, beta, slope with redshift, one zero point per date class, one scatter per class. No directions.
    n=len(d['z']); g=np.zeros(n,int) if k0 is None else k0; G=sorted(set(g)); gi=np.array([G.index(x) for x in g]); k=np.ones(n,bool); pv=(2.17*250/(C*d['z']))**2
    def parts(p): a,b,M,sl=p[:4]; r=d['mB']+a*d['x1']-b*d['c']-M-Z@p[4:7]-sl*(d['z']-.05)*100-dm(d['z']); v=errs(d,a,b)+np.exp(2*np.array(p[7:]))[gi]+pv; return r,v
    p=np.array([.12,2.5,-19.2,0,0,0,0]+[-1.4]*len(G))
    for it in range(2):
        def nl(q): r,v=parts(q); return .5*float((r[k]**2/v[k]+np.log(v[k])).sum())+.5*float(((q[4:7]/.3)**2).sum())+.5*float((((q[7:]+1.4)/1.)**2).sum())
        for _ in range(3): p=minimize(nl,p,method='Nelder-Mead',options=dict(maxiter=9000,xatol=1e-4,fatol=1e-4,adaptive=True)).x
        r,v=parts(p); e=np.sqrt(v)
        if it==0: k=np.array([abs(r[i])<clip*max(e[i],1.483*np.median(abs(r[gi==gi[i]]))) for i in range(n)])
    return p,r,e,k
if __name__=='__main__':
    A=load(); import collections; print(len(A),'fits')
    for nm,kw in(('base<.1',dict(br=.1)),('base<.3',dict(br=.3)),('base<1',dict(br=1)),('base<3',dict(br=3)),('base<1, 1 night if ZTF',dict(br=1,nn=1,need=lambda r:r['ztf'] or len([x for x in r['ph'] if -15<=x<=50])>1)),('.. chi<4',dict(br=1,nn=1,cd=4,need=lambda r:r['ztf'] or len([x for x in r['ph'] if -15<=x<=50])>1)),('.. phase to 35',dict(br=1,nn=1,early=35,need=lambda r:r['ztf'] or len([x for x in r['ph'] if -15<=x<=50])>1))):
        o=cut(A,**{**dict(cd=8,sig=.45),**kw}); g=klass(o); d=arr(o); p,r,e,k=solve(d,g,steps(o)); G=sorted(set(g))
        print(f"{nm:24s} n {len(o):4d} kept {k.sum():4d} a {p[0]:.3f} b {p[1]:.2f} M {p[2]:.2f} steps {p[4]:+.2f} {p[5]:+.2f} {p[6]:+.2f} slope {p[3]:+.3f} | own scatter by class",' '.join(f"{x}:{(g==x).sum()}:{np.exp(p[7+i]):.2f}" for i,x in enumerate(G)),f"| pulls {np.std(r[k]/e[k]):.2f} | err D {(1/e[k]**2).sum()**-.5*3**.5:.4f} mag")
