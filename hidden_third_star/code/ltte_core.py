# third star by light travel time. TESS times + ASAS-3 + Harvard plates
import json,numpy as np
from scipy.optimize import least_squares
E=json.load(open('etv_6641918605435997312.json')); P0=10.9357
M=np.array([l[:4] for l in E['main']]); S=np.array([l[:4] for l in E['second']])
T00=59985.04294; P00=10.935715
# old points: (year, shift in hours against T00+P00*N, error h)
yr=lambda y:(y-2000)*365.25+51544.5
old=[(1903.,-8.0,.6),(1927.,-6.2,.7),(1940.,-5.5,.5),(1985.,-1.9,1.2),(2005.3,-1.3,.25)]
def lt(t,A,e,w,P3,tau):
    m=2*np.pi*(t-tau)/P3; m=np.mod(m+np.pi,2*np.pi)-np.pi; u=m+e*np.sin(m)
    for _ in range(40): u-= (u-e*np.sin(u)-m)/(1-e*np.cos(u))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(u/2),np.sqrt(1-e)*np.cos(u/2)); return A*((1-e*e)/(1+e*np.cos(n))*np.sin(n+w)+e*np.sin(w))
