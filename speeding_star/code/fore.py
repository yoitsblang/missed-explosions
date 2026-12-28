# frozen forecast for WDJ081751: changing beat against the best steady beat. samples from the joint fit of Gaia + six TESS sectors
src=open('brk.py').read().split("if mode=='box'")[0].replace("mode=sys.argv[1]","mode=''"); exec(src)
P=phases({s:boxed(s,1) for s in SS},f0); tm=np.array([p[1] for p in P]); ph=np.array([p[2] for p in P]); ep=np.array([p[3] for p in P])
def tot(f,fd): g=gch(f,fd); return g[1]/j2+((((ph-(f*tm+.5*fd*tm*tm)-g[0]+.5)%1-.5)/ep)**2).sum(),g[0]
FF=np.linspace(f0-5e-5,f0+8e-5,131); FD=np.linspace(0,3e-7,121); C=np.array([[tot(f,g) for f in FF] for g in FD]); X=C[:,:,0]; i,k=np.unravel_index(X.argmin(),X.shape); s_=np.array([tot(f,0) for f in np.linspace(f0-1.2e-4,f0+1.2e-4,961)]); ks=int(s_[:,0].argmin()); fs=np.linspace(f0-1.2e-4,f0+1.2e-4,961)[ks]; ps=s_[ks,1]
print('changing chi2 %.1f f %.6f fd %.3e; steady chi2 %.1f f %.6f'%(X.min(),FF[k],FD[i],s_[ks,0],fs))
W=np.exp(-.5*(X-X.min())); W/=W.sum(); rng=np.random.default_rng(3); I=rng.choice(W.size,1500,p=W.ravel()); a,b=np.unravel_index(I,W.shape); SF,SG,SP=FF[b],FD[a],C[a,b,1]
print('dP/dt %.2e +- %.1e'%(np.mean(-SG/SF**2),np.std(SG/SF**2)))
# peak of the two-wave curve against the first wave
g=gch(FF[k],FD[i]); q=2*np.pi*(FF[k]*t+.5*FD[i]*t*t); M=np.stack([np.ones(len(t)),np.cos(q),np.sin(q),np.cos(2*q),np.sin(2*q)],1)/e[:,None]; c,*_=np.linalg.lstsq(M,y/e,rcond=None); u=np.linspace(0,1,2001); sh=c[1]*np.cos(2*np.pi*u)+c[2]*np.sin(2*np.pi*u)+c[3]*np.cos(4*np.pi*u)+c[4]*np.sin(4*np.pi*u); upk=u[sh.argmax()]
# phase convention: light = A cos(2 pi(phase) + 2 pi pg) -> first wave max at phase = -pg
off=(upk+g[0]+.5)%1-.5; print('peak comes %.3f beats after the first wave'%off)
def tmax(f,fd,pg,x):  # time of the first-wave maximum nearest to x
    N=np.round(f*x+.5*fd*x*x+pg); 
    z=x.copy() if hasattr(x,'copy') else x
    for _ in range(6): z=z-(f*z+.5*fd*z*z+pg-N)/(f+fd*z)
    return z
def early(x):  # how many minutes earlier than the steady clock
    d=[]
    for f,fd,pg in zip(SF,SG,SP): d.append(((f*x+.5*fd*x*x+pg)-(fs*x+ps)))
    d=np.array(d); d-=np.round(np.median(d[:,np.argmin(abs(x-0))])); return d*1440/fs
Y=np.arange(2014.5,2034.6,1.); x=(Y-2000)*365.25+51544.5-T0; D=early(x); L=['year,minutes_early_against_steady_clock,error,beats_early']
for y_,m,s in zip(Y,np.median(D,0),D.std(0)): L.append('%.1f,%.2f,%.2f,%.3f'%(y_,m,s,m*fs/1440))
print('\n'.join(L)); open('curve_0817.csv','w').write('\n'.join(L)+'\n')
from astropy.time import Time
R=['date_utc_at_sun,bjd_tdb_brightest_changing,error_min,bjd_tdb_brightest_steady']; 
for yy_ in range(2027,2034):
    for mo in range(1,13):
        x0=Time('%d-%02d-15T00:00:00'%(yy_,mo)).tdb.mjd-T0; A=np.array([tmax(f,fd,pg,np.float64(x0)) for f,fd,pg in zip(SF[:400],SG[:400],SP[:400])]); md=np.median((A-x0)*fs); A=x0+((A-x0)*fs-md+.5)%1/fs-.5/fs+md/fs; Tm=np.median(A)+off/fs+T0; Ts=tmax(fs,0,ps,np.float64(Tm-T0-off/fs))+off/fs+T0
        R.append('%s,%.5f,%.1f,%.5f'%(Time(Tm,format='mjd',scale='tdb').utc.isot[:16],Tm+2400000.5,A.std()*1440,Ts+2400000.5))
open('forecast_0817.csv','w').write('\n'.join(R)+'\n'); print('\n'.join(R[:4])); print('T0 %.6f fs %.8f ps %.4f off %.4f f %.8f fd %.4e pg %.4f'%(T0,fs,ps,off,FF[k],FD[i],C[i,k,1]))
np.savez('fit_0817.npz',T0=T0,fs=fs,ps=ps,off=off,SF=SF,SG=SG,SP=SP,f=FF[k],fd=FD[i],pg=C[i,k,1],tm=tm,ph=ph,ep=ep,t=t,y=y,e=e,c=c)
