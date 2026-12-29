LL=[.9069,.9531,1.0833,1.2818,1.8751,2.1661,2.6259,3.29,3.7406,4.0523,4.6538]; RR=lambda q:np.where(q<2.42,41,np.where(q<3.82,35,np.where(q<4.42,110,130))); K=np.linspace(np.log(.74),np.log(5.02),9)
def des(q): s=q/RR(q)/2.355; return np.array([np.exp(-.5*((q-l)/np.hypot(s,.02 if l==3.29 else 0))**2) for l in LL]+[np.interp(np.log(q),K,np.eye(9)[i]) for i in range(9)]).T
w=1/np.hypot(e,.05*abs(f)+.02); A=des(x)
for _ in range(6): c=np.linalg.lstsq(A*w[:,None],f*w,rcond=None)[0]; rr=(f-A@c)*w; sc=1.4826*np.median(abs(rr-np.median(rr))); w=np.where(abs(rr)>5*sc,0,1/np.hypot(e,.05*abs(f)+.02))
gx=np.exp(np.linspace(np.log(.75),np.log(5),4000)); gy=des(gx)@c
