# stage 1: times and depths of the pair's dips + times of the passages, from many random starts; stage 2: the full light curve. python tbf.py seed minutes
from tb import *
from scipy.optimize import least_squares
import warnings;warnings.filterwarnings('ignore')
C,X=load();F=Fit(C,X);O=np.load('tbt.npy');T0=60469.56245;Ph=6.0531/2
k=np.round((O[:,2]-T0)/Ph);k+=((k%2)!=O[:,1])*1;Te=T0+k*Ph+O[:,3];sT=np.hypot(6/1440,8/1440*(O[:,0]==78)+8/1440*(O[:,0]==85));dep=O[:,4];sd_=np.hypot(O[:,5],.0015)
PA=np.array([58652.47,59107.31,59335.41,60472.8,60474.28,60927.33,58813.605,59724.24,60636.225]);BEH=np.array([1,1,1,1,1,1,0,0,0])
allT=np.concatenate([Te,PA]);o=np.argsort(allT);LO=np.array([.2,.2,.45,.2,.2,.4,.01,.01,.1,.1,-.1,5.9,60469.3,-.2,-.2,-.25,-4,225,60470,-.8,-.8,-.05]);HI=np.array([.8,.8,1.1,.9,.9,1.2,.4,.4,1.5,1.5,.5,6.2,60469.8,.2,.2,.25,4,230,60477,.8,.8,.05])
def pri(v):
    mA,mB,mC,RA,RB,RC,fA,fB,qr,qg,dil=v[:11];M=mA+mB+mC;a=(M*(v[17]/365.25)**2)**(1/3);fg=(fA+fB)*(qr*.6+qg*.2+.2)
    return np.array([(a*((mA+mB)/M-fg)-.3630)/.012,(np.hypot(v[19],v[20])-.3704)/.04,(mC-.72)/.06,(RC-mC*.98)/.04,(RA-mA*.95-.03)/.05,(RB-mB*.95-.03)/.05,dil/.06,(qr-.65)/.2,(qg-.45)/.2,v[21]/.0145,(fA/mA**2.8*mC**2.8/(1-fA-fB)-1)/.4,(fB/mB**2.8*mC**2.8/(1-fA-fB)-1)/.4])
def s1(v):
    p=np.empty((len(allT),3,3));p[o]=path(v,allT[o],.05);d=.004;q=np.empty_like(p);q[o]=path(v,allT[o]+d,.05);n=len(Te)
    r=p[:n,1,:2]-p[:n,0,:2];w=(q[:n,1,:2]-q[:n,0,:2]-r)/d;dt=-(r*w).sum(1)/(w*w).sum(1);bh=p[:n,1,2]-p[:n,0,2];ph=np.where((bh<0)==(O[:,1]==0),0,1.)   # dip 0: B behind A
    b=np.hypot(*(r+w*dt[:,None]).T);D=np.array([ (v[7] if par==0 else v[6])*cov1(x,v[4] if par==0 else v[3],v[3] if par==0 else v[4]) for x,par in zip(b,O[:,1])])/(1+v[10])
    P=p[n:];dd=np.minimum(np.hypot(*(P[:,0,:2]-P[:,2,:2]).T)-v[3],np.hypot(*(P[:,1,:2]-P[:,2,:2]).T)-v[4])-v[5];cb=P[:,2,2]<P[:,0,2]
    return np.concatenate([np.clip(dt/sT,-60,60),(D-dep)/sd_,ph*20,np.maximum(0,b-(v[3]+v[4])*.95)*8,np.maximum(0,dd+.25)/.25,(cb!=(BEH==1))*20.,pri(v)])
def draw(rng):
    v=np.array([.45,.45,.72,.45,.45,.72,.1,.1,.6,.45,.02,6.0531,T0-.01,.003,0,0,0,227.6,60473.4,.3,-.2,.0])+rng.normal(size=22)*np.array([.06,.06,.04,.05,.05,.03,.03,.03,.05,.05,.02,.008,.01,.004,.01,.03,.12,.5,.6,0,0,.004]);w=np.radians(326.6+180*(rng.random()<.5)+rng.normal()*8);e=np.clip(rng.normal(.37,.035),.2,.55);v[19:21]=e*np.cos(w),e*np.sin(w)
    if rng.random()<.25: v[16]+=np.pi
    return v
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1]));t0=time.time();tl=float(sys.argv[2])*60;res=[]
    while time.time()-t0<tl:
        v=draw(rng)
        # bring the mean inner period right first: two steps on Pin,Tin,P,t1
        try:
            idx=[11,12,17,18]
            f1=lambda u:(lambda z:s1(z))(np.concatenate([v[:11],[v[11]+u[0]*.01,v[12]+u[1]*.02],v[13:17],[v[17]+u[2]*.3,v[18]+u[3]*.5],v[19:]]))
            q=least_squares(f1,np.zeros(4),diff_step=1e-3,x_scale=1.,loss='soft_l1',max_nfev=25);u=q.x;v[11]+=u[0]*.01;v[12]+=u[1]*.02;v[17]+=u[2]*.3;v[18]+=u[3]*.5
            f2=lambda u:s1(v+u*SD);q=least_squares(f2,np.zeros(22),diff_step=1e-3,loss='soft_l1',max_nfev=40);v1=v+q.x*SD
        except Exception as ex: print('x',str(ex)[:60]);continue
        c1=2*q.cost
        if c1>260: print('s1 %.0f'%c1,round(time.time()-t0),flush=True);continue
        f3=lambda u:F.res(v1+u*SD)
        try: q=least_squares(f3,np.zeros(22),diff_step=2e-3,max_nfev=30)
        except Exception as ex: print('y',str(ex)[:60]);continue
        v2=v1+q.x*SD;res.append((2*q.cost,v2));print('s1 %.0f s2 %.1f'%(c1,2*q.cost),round(time.time()-t0),dict(zip(NM,[round(float(z),4) for z in v2])),flush=True);np.savez(f'tbf_{sys.argv[1]}.npz',c=[r[0] for r in res],v=[r[1] for r in res])
