# test 1 of the exam: Gaia's single speeds against the frozen prediction. pair orbit (size, roundness free; clock fixed) + constant + s * predicted curve
import csv,sys,os,numpy as np
from scipy.optimize import least_squares
from scipy.interpolate import CubicSpline
F=sys.argv[1] if len(sys.argv)>1 else 'rv/EPOCH_PARAMETERS_RVS_SINGLE.csv'; R=list(csv.DictReader(open(F))); V=[r for r in R if r['rv_validity_flag']=='true']; print('passages',len(R),'valid',len(V),'called double-lined',sum(r['rv_assumed_sb2']=='true' for r in V))
t=np.array([float(r['obs_time_rv']) for r in V])+55197.0; v=np.array([float(r['radial_velocity']) for r in V]); e=np.array([float(r['radial_velocity_error']) for r in V])
P=list(csv.DictReader(open('exam_prediction.csv'))); H=open('exam_prediction.csv').read().split('\n')[0].split(','); D=np.array([[float(x) for x in l.split(',')] for l in open('exam_prediction.csv').read().split('\n')[1:] if l]); yr=2000+(t-51544.5)/365.25; print('years %.2f to %.2f, typical error %.1f km/s'%(yr.min(),yr.max(),np.median(e)))
ca,cb=CubicSpline(D[:,0],D[:,7]),CubicSpline(D[:,0],D[:,9]); T00,P00=59985.04294,10.935715
def orb(p,t):
    g,K,ec,es=p[:4]; ecc=min(np.hypot(ec,es),.9); w=np.arctan2(es,ec); f=lambda nu:(lambda E:E-ecc*np.sin(E))(2*np.arctan2(np.sqrt(1-ecc)*np.sin(nu/2),np.sqrt(1+ecc)*np.cos(nu/2))); m=f(np.pi/2-w)+2*np.pi*(t-T00)/P00; m=np.mod(m+np.pi,2*np.pi)-np.pi; E=m+ecc*np.sin(m)
    for _ in range(25): E-=(E-ecc*np.sin(E)-m)/(1-ecc*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+ecc)*np.sin(E/2),np.sqrt(1-ecc)*np.cos(E/2)); return g+K*(np.cos(nu+w)+ecc*np.cos(w))
def fit(t,v,e,c,free=True):
    best=None; y=2000+(t-51544.5)/365.25
    for K0 in(30,60):
        for ec in(-.06,.06):
            f=lambda p:np.r_[(v-orb(p,t)-(p[4]*c(y) if free else 0))/e,(p[2]/.3),(p[3]/.3)]; s=least_squares(f,[np.median(v),K0,ec,0,.5][:5 if free else 4],x_scale=[5,5,.05,.05,.5][:5 if free else 4])
            if best is None or s.cost<best.cost: best=s
    return best
if __name__=='__main__':
    n=len(t); z=fit(t,v,e,ca,False); print('no third star: chi2 %.1f of %d'%(2*z.cost,n-4),'speed %.1f K %.1f e cos w %.3f e sin w %.3f'%tuple(z.x))
    for lab,c in(('all data',ca),('without old data',cb)):
        q=fit(t,v,e,c); C=np.linalg.inv(q.jac.T@q.jac); red=max(1,2*q.cost/(n-5)); rng=np.random.default_rng(1); B=[]
        for _ in range(200): i=rng.integers(n,size=n); B.append(fit(t[i],v[i],e[i],c).x[4])
        print('%-17s s = %.2f +- %.2f (bootstrap %.2f) chi2 %.1f'%(lab,q.x[4],np.sqrt(C[4,4]*red),np.std(B),2*q.cost),'K %.1f e %.3f'%(q.x[1],np.hypot(q.x[2],q.x[3])))
    r=v-orb(z.x,t); 
    for a in range(2014,2020):
        k=(yr>=a)&(yr<a+1); 
        if k.sum(): w=1/e[k]**2; print(a,'n',k.sum(),'left over %.1f +- %.1f'%((r[k]*w).sum()/w.sum(),w.sum()**-.5),'predicted %.1f / %.1f'%(np.average(ca(yr[k]),weights=w),np.average(cb(yr[k]),weights=w)))
