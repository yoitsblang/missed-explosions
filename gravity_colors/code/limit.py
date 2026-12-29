# k for Q0957+561 with the measured magnification matrix (Barkana 1999, values at the core), free core shift, galaxy pull.
import numpy as np, json, math
from astropy.coordinates import SkyCoord,FK4
import astropy.units as u
rng=np.random.default_rng(1)
G=sorted(json.load(open('g4.json'))['Q0957+561'],key=lambda x:float(x['phot_g_mean_mag'])); B,A=G[0],G[1]
f=FK4(equinox='B1950',obstime='J1984')
a,b=[SkyCoord(float(x['ra'])*u.deg,float(x['dec'])*u.deg).transform_to(f) for x in (A,B)]
g=np.array([(a.ra-b.ra).to(u.mas).value*math.cos((a.dec+b.dec).to(u.rad).value/2),(a.dec-b.dec).to(u.mas).value])
rad=np.array([-1252.54,6046.62]); sep=np.hypot(*rad); e=rad/sep; n=np.array([-e[1],e[0]])
d0=g-rad; print('Gaia A-B (B1950)',g.round(4),'radio',rad,'difference',d0.round(4),'along %.3f across %.3f mas'%(d0@e,d0@n))
sg=np.hypot([float(A['ra_error']),float(A['dec_error'])],[float(B['ra_error']),float(B['dec_error'])]); print('Gaia error',sg.round(3),'radio 0.04 each')
def ev(p): return np.array([np.sin(np.radians(p)),np.cos(np.radians(p))])
def Mba(M1,M2,p1,p2):
    P=np.c_[ev(p1),ev(p2)]; return P@np.diag([M1,M2])@np.linalg.inv(P)
def run(pull,pullerr,prior,rfc,N=4000,kplant=0.,dsim=None):
    ks=[];ws=[]
    for _ in range(N):
        M=Mba(rng.normal(1.27,.03),rng.normal(-.58,.04),rng.normal(18.76,.04),rng.normal(107,7))
        pl=np.array(pull)*max(rng.normal(1,pullerr),0)
        d=(d0 if dsim is None else dsim)+pl            # B is pulled by +pl, so A-B is too small by pl
        J=np.c_[np.eye(2)-M, rad]                      # unknown: shift sA (2), k
        C=np.diag(sg**2+.04**2); 
        # add prior on sA and catalogue measurement of sA
        Jx=np.r_[J,np.c_[np.eye(2),np.zeros(2)]]; y=np.r_[d,0,0]; Cx=np.zeros((4,4)); Cx[:2,:2]=C; Cx[2:,2:]=np.eye(2)*prior**2
        if rfc:
            Jx=np.r_[Jx,np.c_[np.eye(2),np.zeros(2)]]; y=np.r_[y,.19,.91]; Q=np.zeros((6,6)); Q[:4,:4]=Cx; Q[4:,4:]=np.diag([.28**2+.05**2,.49**2+.05**2]); Cx=Q
        W=np.linalg.inv(Cx); H=np.linalg.inv(Jx.T@W@Jx); x=H@Jx.T@W@y; ks.append(rng.normal(x[2],np.sqrt(H[2,2]))); 
    ks=np.array(ks); return ks.mean(),ks.std(),np.percentile(abs(ks),95)
P=(.05,.30)
if __name__=='__main__':
    print('simple (rule 2): k = %.1e +- %.1e'%(d0@e/sep,np.hypot(.04,np.sqrt((e**2)@sg**2))/sep))
    for nm,pl,pe,pr,rf in (('no pull, shift 0.5 mas',(0,0),0,.5,False),('pull 0.3+-0.15, shift 0.5',P,.5,.5,False),('pull, shift 0.5, + catalogue',P,.5,.5,True),('pull, shift 1.0',P,.5,1.,False),('pull, shift 1.0, + catalogue',P,.5,1.,True),('pull, shift 2.0, + catalogue',P,.5,2.,True)):
        k,s,l=run(pl,pe,pr,rf); print(f'{nm:32s} k = {k*1e5:+.1f} +- {s*1e5:.1f} e-5   |k| < {l*1e5:.1f} e-5 (95%)')
    # planted k: true k, random shift 0.5, true pull 0.15-0.45, noise
    for kt in (0,1e-3,3e-4):
        hit=[];kk=[]
        for i in range(150):
            M=Mba(1.27,-.58,18.76,107); s=rng.normal(0,.5,2); pl=np.array(P)*rng.uniform(.5,1.5)
            d=(np.eye(2)-M)@s+kt*rad-pl+rng.normal(0,np.sqrt(sg**2+.04**2)); k,sd,l=run(P,.5,.5,False,N=60,dsim=d); kk.append(k); hit.append(abs(k-kt)<2*sd)
        print('planted',kt,'-> mean %.2e scatter %.1e inside 2 sigma %.0f%%'%(np.mean(kk),np.std(kk),100*np.mean(hit)))
