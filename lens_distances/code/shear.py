# isothermal sphere + pull of neighbours (external shear): 4 image coordinates + flux ratio fix 5 numbers. delay follows.
import numpy as np, json
from scipy.optimize import least_squares
from clocks import Ddt,Mpc_d,as2
F={'J0259-2338':(19.00,19.79),'J0501-4118':(18.61,18.88),'J1344+6200':(19.61,20.39),'J2124+1632':(18.66,19.16),'J2305+3714':(17.30,18.51)}
def lens(t,b,g1,g2): r=np.hypot(*t); G=np.array([[g1,g2],[g2,-g1]]); return b*t/r+G@t
def mu(t,b,g1,g2):
    r=np.hypot(*t); H=b/r*(np.eye(2)-np.outer(t,t)/r**2)+np.array([[g1,g2],[g2,-g1]]); return 1/np.linalg.det(np.eye(2)-H)
def tau(t,s,b,g1,g2): d=t-s; return .5*d@d-b*np.hypot(*t)-.5*t@(np.array([[g1,g2],[g2,-g1]])@t)
for n,zs,zl,A,B,dt,e,_ in json.load(open('pos/clockpos.json')):
    A,B=np.array(A),np.array(B); out=[]
    for dm in (-.2,0,.2):
        R=10**(.4*(F[n][1]-F[n][0]+dm)); best=None
        for g in np.linspace(0,np.pi,12,endpoint=False):
            def f(p):
                b,g1,g2=p; s=(A-lens(A,*p))-(B-lens(B,*p)); return [s[0]/.01,s[1]/.01,(2.5*np.log10(abs(mu(A,*p)/mu(B,*p)))-2.5*np.log10(R))/.1,np.hypot(g1,g2)/.3]
            r=least_squares(f,[np.hypot(*(A-B))/2,.1*np.cos(2*g),.1*np.sin(2*g)],bounds=([.1,-.8,-.8],[5,.8,.8]))
            if best is None or r.cost<best.cost: best=r
        p=best.x; s=A-lens(A,*p); d=abs(tau(A,s,*p)-tau(B,s,*p)); out.append((d,70*Ddt(zl[1],zs,70)*Mpc_d*as2*d/dt,p[0],np.hypot(p[1],p[2]),best.cost))
    print(n,'| simple law %.2f |'%(abs(A@A-B@B)/2),' '.join('Dphi %.2f H0 %.0f b %.2f shear %.2f (cost %.1f);'%o for o in out))
