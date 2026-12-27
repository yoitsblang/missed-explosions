# dates and chances of eclipses from Gaia DR4 orbits
import csv,glob,numpy as np
from math import erf
class norm:
    cdf=staticmethod(np.vectorize(lambda x:.5*(1+erf(x/2**.5))))
def load(fs=None):
    import os
    if fs is None and os.path.exists('orb.npz'):
        z=np.load('orb.npz');return {k:z[k] for k in z.files}
    D=[];H=None
    for f in sorted(fs or glob.glob('raw/*.csv')):
        for r in csv.DictReader(open(f)): D.append(r)
    k=[c for c in D[0] if c not in('source_id','solution_type','subtype')]
    o={c:np.array([float(r[c]) if r[c] not in('','null') else np.nan for r in D]) for c in k};o['id']=np.array([int(r['source_id']) for r in D]);o['type']=np.array([r['solution_type'] for r in D]);o['sub']=np.array([r['subtype'] for r in D]);return o
def star(mg,c):
    # rough mass and radius of the brighter star from absolute G and colour (main sequence, or giant when far above it)
    x=np.array([-1,1,2.,3,4,5,6,7,8,9,10,11,12,13,14,15]);m=np.array([6,2.8,2.1,1.6,1.25,1.0,.82,.70,.62,.55,.47,.37,.27,.19,.14,.10]);r=np.array([4,2.4,2.0,1.8,1.4,1.0,.80,.70,.62,.55,.46,.37,.28,.21,.16,.12])
    M=np.interp(mg,x,m);R=np.interp(mg,x,r)
    T=np.interp(c,[-.3,0,.3,.6,.82,1.0,1.25,1.5,2,2.5,3,3.5],[20000,9800,7600,6400,5750,5200,4700,4250,3700,3400,3200,3000]);bc=np.interp(T,[3000,3400,4000,5000,6000,8000,10000,20000],[-2.6,-1.6,-.75,-.2,0,0.05,-.25,-1.9])
    L=10**(-.4*(mg+bc-4.74));Rt=np.sqrt(L)*(5772/T)**2;g=(c>.9)&(mg<3.8);return np.where(g,1.3,M),np.where(g,Rt,np.maximum(R,np.minimum(Rt,2*R)))
def geom(o):
    P=o['period'];pl=np.maximum(o['parallax'],.05);e=np.where(np.isfinite(o['eccentricity']),o['eccentricity'],0);w=np.radians(np.where(np.isfinite(o['arg_periastron']),o['arg_periastron'],0))
    mg=o['gm']+5*np.log10(pl/100);M1,R1=star(mg,np.nan_to_num(o['bp_rp'],nan=1.0));a0=o['semi_major_axis']/pl;f=a0**3/(P/365.25)**2     # AU, solar masses
    M2=np.full(len(P),.3)
    for _ in range(60): M2=np.cbrt(np.maximum(f,1e-9)*(M1+M2)**2)
    R2=np.interp(M2,[.08,.2,.5,.8,1,1.5,3],[.1,.22,.48,.76,1,1.6,2.2]);a=np.cbrt((M1+M2)*(P/365.25)**2)*215.03
    out=dict(mg=mg,M1=M1,R1=R1,M2=M2,R2=R2,a=a,a0=a0)
    for j,u in((1,np.pi/2),(2,3*np.pi/2)):
        nu=u-w;E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(nu/2));Ma=np.mod(E-e*np.sin(E),2*np.pi);r=a*(1-e*e)/(1+e*np.cos(nu))
        out[f't{j}']=o['t_periastron']+Ma/(2*np.pi)*P+2457936.875-2400000.5 if False else o['t_periastron']+Ma/(2*np.pi)*P
        lim=(R1+R2)/r;ci=np.cos(np.radians(o['inclination']));s=np.radians(o['inclination_error']);out[f'p{j}']=norm.cdf((lim-ci)/s)-norm.cdf((-lim-ci)/s)
        v=2*np.pi*a/P*(1+e*np.cos(nu))/np.sqrt(1-e*e);out[f'd{j}']=2*(R1+R2)/v
    out['st']=P/(2*np.pi)*o['semi_major_axis_error']/o['semi_major_axis']*1.25/np.sqrt(1)
    return out
if __name__=='__main__':
    o=load();g=geom(o);n=len(o['id']);print(n,'orbits; types',dict(zip(*np.unique(o['type'],return_counts=True))));p=np.maximum(g['p1'],g['p2'])
    print('sum of eclipse chances',p.sum().round(1),'above 0.3:',(p>.3).sum(),'period percentiles',np.percentile(o['period'],[5,25,50,75,95]).round(0),'G',np.percentile(o['gm'],[5,50,95]).round(1),'date error',np.percentile(g['st'],[5,50,95]).round(1),'length',np.percentile(g['d1'],[5,50,95]).round(2))
    print('t_periastron range',np.nanpercentile(o['t_periastron'],[0,50,100]))
