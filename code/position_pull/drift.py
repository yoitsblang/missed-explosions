# the slow drift: is it the average motion of the stars that ZTF's map is built on?
import json,csv,numpy as np
from qfit import fit
B=json.load(open('qbins.json')); K=json.load(open('qfit.json')); G=json.load(open('qso_gaia.json')); PM={int(float(r['h'])):(float(r['pa']),float(r['pd'])) for r in csv.DictReader(open('pmmap.csv'))}
def hpix(ra,dec,k=3):                        # nested healpix index
    n=2**k; z=np.sin(np.radians(dec)); p=(ra%360)/90; za=abs(z)
    if za<=2/3:
        a=n*(.5+p); b=n*z*.75; jp=int(a-b); jm=int(a+b); fp,fm=jp//n,jm//n; f=(fp%4)+4 if fp==fm else (fp%4 if fp<fm else (fm%4)+8); x=jm%n; y=n-jp%n-1
    else:
        t=p-int(p); s=n*np.sqrt(3*(1-za)); jp=min(int(t*s),n-1); jm=min(int((1-t)*s),n-1); x,y,f=(n-jm-1,n-jp-1,int(p)) if z>0 else (jp,jm,int(p)+8)
    r=0
    for i in range(k): r|=((x>>i)&1)<<(2*i)|((y>>i)&1)<<(2*i+1)
    return f*n*n+r
D=[]
for q,b in B.items():
    k0=K.get(f'after{q}'); 
    if not k0: continue
    for t,f,x,y,dm,s,rb,o in b:
        if dm>4 or t<58818: continue
        g=G[o]; p=PM.get(hpix(g[0],g[1])); 
        if p: D.append((2018+(t-58119)/365.25,x,y,s*10**(.4*dm),int(q),p[0],p[1],g[0],g[1]))
A=np.array(D); print(len(A)); Y,X,N,R,Q,pa,pd,ra,de=A.T
def rob(M,y,n=12):
    w=np.ones(len(y))
    for _ in range(n): c=np.linalg.lstsq(M*w[:,None]**.5,y*w**.5,rcond=None)[0]; r=y-M@c; s=1.4826*np.median(abs(r-np.median(r)))+1e-3; w=1/(1+(r/(2*s))**2)
    return c
if __name__=='__main__':
    one=np.ones(len(A)); QM=np.array([(Q==q)*R for q in range(64)]).T; T=Y-2023
    c=rob(np.column_stack([one,QM,R*T]),X); print('drift east per year (mas) %.1f'%(1000*c[-1]),' mean star motion E %.1f'%pa.mean()); c=rob(np.column_stack([one,R,R*T]),N); print('drift north per year (mas) %.1f'%(1000*c[-1]),' mean star motion N %.1f'%pd.mean(),'zero year %.1f'%(2023-c[1]/c[2]))
    c=rob(np.column_stack([one,QM,R*T*pa]),X); print('E = c * star motion: c %.2f'%(1000*c[-1])); c=rob(np.column_stack([one,R*pd,R*T*pd]),N); print('N: c %.2f'%(1000*c[-1]),'zero year %.1f'%(2023-c[1]/c[2]))
    for lo in range(0,360,30):
        k=(ra>=lo)&(ra<lo+30)
        if k.sum()<1500: continue
        u=np.unique(Q[k]); M=np.array([(Q[k]==q)*R[k] for q in u]).T; ce=rob(np.column_stack([one[k],M,(R*T)[k]]),X[k])[-1]; cn=rob(np.column_stack([one[k],R[k],(R*T)[k]]),N[k])[-1]; print('RA %3d-%3d n %6d  drift E %+5.1f  minus stars %+5.1f | drift N %+5.1f  minus stars %+5.1f'%(lo,lo+30,k.sum(),1000*ce,-pa[k].mean(),1000*cn,-pd[k].mean()))
