import numpy as np
from scipy.optimize import least_squares
# softened-free SIE (Kormann) + shear, deflection in arcsec. e1,e2 -> q,phi
def alpha(p,x,y):
    b,e1,e2,g1,g2,xg,yg=p[:7]
    e=min(np.hypot(e1,e2),0.95); phi=0.5*np.arctan2(e2,e1); q=(1-e)/(1+e)
    dx,dy=x-xg,y-yg; c,s=np.cos(phi),np.sin(phi)
    X=c*dx+s*dy; Y=-s*dx+c*dy
    f=np.sqrt(max(1-q*q,1e-9)); psi=np.sqrt(q*q*X*X+Y*Y)
    aX=b*np.sqrt(q)/f*np.arctan(f*X/psi); aY=b*np.sqrt(q)/f*np.arctanh(f*Y/psi)
    ax=c*aX-s*aY; ay=s*aX+c*aY
    return ax+g1*dx+g2*dy, ay+g2*dx-g1*dy
def jac(p,x,y,h=1e-5):
    a=[np.array(alpha(p,x+h,y))-np.array(alpha(p,x-h,y)),np.array(alpha(p,x,y+h))-np.array(alpha(p,x,y-h))]
    A=np.eye(2)-np.array(a).T/(2*h)
    return A
def M(p,x,y): return np.linalg.inv(jac(p,x,y))
