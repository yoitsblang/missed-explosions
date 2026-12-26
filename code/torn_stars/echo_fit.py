# heat of the dust: NEOWISE magnitudes (from neo5.txt style file) minus the level before the flare -> black body per epoch, power, total energy
import sys,re,math,numpy as np
def DLcm(z):
    x=np.linspace(0,z,2000); return 2.998e5/70*np.trapezoid(1/np.sqrt(.3*(1+x)**3+.7),x)*(1+z)*3.0857e24
def fit(fn,o,z,t0):
    s=open(fn).read().split('== '+o)[1].split('== ')[0]; E=[(int(a),float(b),float(c),float(d or .02),int(n)) for a,b,c,d,n in re.findall(r'(\d{5}):([\d.]+)/([\d.]+)±([\d.]+)\((\d+)\)',s)]
    F=[(t,309.54e6*10**(-.4*a),171.79e6*10**(-.4*b),e,n) for t,a,b,e,n in E]; pre=[x for x in F if x[0]<t0]; p1,p2=np.median([x[1] for x in pre]),np.median([x[2] for x in pre]); s1,s2=(1.48*np.median(abs(np.array([x[k] for x in pre])-p)) for k,p in((1,p1),(2,p2)))
    print(o,'before W1 %.0f±%.0f W2 %.0f±%.0f uJy'%(p1,s1,p2,s2)); D=DLcm(z); L=[]
    for t,a,b,e,n in F:
        if t<t0-200: continue
        d1,d2=a-p1,b-p2; l1,l2=3.3526/(1+z),4.6028/(1+z); T=np.arange(300,3000,10); B=lambda l:l**-3/np.expm1(14388/(l*T)); r=B(l1)/B(l2); txt=''
        if d1>4*s1 and d2>4*s2:
            k=abs(r-d1/d2).argmin(); Tk=T[k]; nu=2.998e14/l2; Bnu=2*6.626e-27*nu**3/2.998e10**2/math.expm1(14388/(l2*Tk)); om=d2*1e-29/Bnu/(1+z)**-0/(1+z)   # solid angle*pi R^2/D^2 (f_nu(obs)=(1+z) L_nu/(4 pi D_L^2))
            R2=om*D**2/math.pi; Lb=4*math.pi*R2*5.6704e-5*Tk**4; L.append((t,Lb)); txt='T %d K  R %.3f pc  L %.2e erg/s'%(Tk,R2**.5/3.0857e18,Lb)
        print('  ',t,'%.2f'%(2018+(t-58119)/365.25),'extra W1 %.0f W2 %.0f uJy'%(d1,d2),txt)
    if len(L)>1: L=np.array(L); print('   energy in dust heat so far %.2e erg'%(np.trapezoid(L[:,1],L[:,0])*86400/(1+z)))
if __name__=='__main__': fit(sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]))
