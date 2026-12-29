# the same halo as Hainje et al. 2026: NFW rs 14.46 kpc, rhos 0.566 GeV/cm3 ; Sun at 8.277 kpc. D(psi) in GeV/cm2 ; signal per channel in MJy/sr for a coupling g
import numpy as np
RS,RH,R0,KPC=14.46,0.566,8.277,3.0857e21
def rho(r): x=np.maximum(r,1e-3)/RS; return RH/(x*(1+x)**2)
_ps=np.radians(np.linspace(0,180,721)); _s=np.r_[np.linspace(0,30,6001),np.linspace(30.02,300,4000)]
_D=np.array([np.trapezoid(rho(np.sqrt(R0**2+_s**2-2*R0*_s*np.cos(p))),_s) for p in _ps])*KPC
def D(l,b,l0=0.,b0=0.):   # toward (l,b) for a halo centred at (l0,b0)
    l,b,l0,b0=map(np.radians,(l,b,l0,b0)); c=np.sin(b)*np.sin(b0)+np.cos(b)*np.cos(b0)*np.cos(l-l0); return np.interp(np.arccos(np.clip(c,-1,1)),_ps,_D)
def peak(g,lam,R):        # MJy/sr per (GeV/cm2) in a channel with bandwidth lam/R (box response), line at centre
    m=2*1.239842/lam      # eV
    G=g**2*(m*1e-9)**3/(64*np.pi)/6.582e-25    # 1/s
    I=G/(4*np.pi)*1.60218e-10*1e4              # W/m2/sr per GeV/cm2
    nu=2.99792458e14/lam; return I/(nu/R)*1e20
if __name__=='__main__':
    print('local density',rho(R0)); 
    for l,b in ((0,30),(90,30),(180,30),(0,90),(0,60),(0,20),(180,20)): print(l,b,'%.3g'%D(l,b))
    for lam,R in ((.9,39),(1.4,41),(2.,41),(3.,35),(4.09,112),(4.7,128)): print(lam,'m %.3f eV'%(2*1.2398/lam),'signal at g=2.1e-11, D=2.5e22: %.2e MJy/sr'%(peak(2.1e-11,lam,R)*2.5e22),' at 4.16e-11: %.2e'%(peak(4.16e-11,lam,R)*2.5e22))
