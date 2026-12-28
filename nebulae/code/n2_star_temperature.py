# temperature of the star in N2 from DECaPS2 g r i z y (mean fluxes, AB maggies), dust from SFD x S&F2011 factors, black body; neighbours as control of the zero points
# dl(sql, seconds) = any function that runs SQL at NOIRLab Astro Data Lab and returns CSV text
import sys,csv,io,math; import numpy as np
C='ra,dec,'+','.join(f'{a}_{b}' for a in('mean','err','stdev') for b in 'grizy')+','+','.join('nmag_ok_'+b for b in 'grizy')
t=dl(f"select {C} from decaps_dr2.object where q3c_radial_query(ra,dec,138.78125,-60.55667,0.05)",250)
t.startswith("ra,") or sys.exit(t[:400])
R=[{k:float(v or 'nan') for k,v in r.items()} for r in csv.DictReader(io.StringIO(t))]; R=[r for r in R if r['mean_g']>3e-9 and all(r['nmag_ok_'+b]>0 and r['mean_'+b]>0 for b in 'griz')]; print(len(R),'stars brighter than g 21.3 within 3 arcmin')
m=lambda f:-2.5*math.log10(f) if f>0 else 99
D=lambda r:math.hypot((r['ra']-138.78127)*math.cos(math.radians(60.5568)),r['dec']+60.55679)*3600
S=min(R,key=D); print('star at %.2f arcsec'%D(S),{b:(round(m(S['mean_'+b]),3),round(1.086*S['err_'+b]/S['mean_'+b],3),int(S['nmag_ok_'+b])) for b in 'grizy'})
gr=lambda r:m(r['mean_g'])-m(r['mean_r']); ri=lambda r:m(r['mean_r'])-m(r['mean_i']); iz=lambda r:m(r['mean_i'])-m(r['mean_z'])
print('bluest g-r:',[(round(gr(r),2),round(ri(r),2),round(iz(r),2),round(m(r['mean_g']),1),round(D(r))) for r in sorted(R,key=gr)[:6]])
# black body fit
lam=dict(g=4826.,r=6432.,i=7826.,z=9178.,y=9899.); K=dict(g=3.237,r=2.176,i=1.595,z=1.217,y=1.058); B='grizy'
f=np.array([S['mean_'+b] for b in B]); e=np.array([math.hypot(S['err_'+b],0.02*S['mean_'+b]) for b in B]); L=np.array([lam[b] for b in B]); k=np.array([K[b] for b in B])
def bb(T): x=1.4388e8/(L*T); return L**-3./np.expm1(x)
def chi(T,E): q=bb(T)*10**(-.4*k*E); a=(f*q/e**2).sum()/(q*q/e**2).sum(); return (((f-a*q)/e)**2).sum()
Ts=[8e3,1e4,1.5e4,2e4,2.5e4,3e4,4e4,5e4,7e4,1e5,1.5e5,2e5,5e5]
for E in (0,.1,.15,.17,.2,.23,.26,.3): print('E(B-V)',E,' '.join('%dk:%.1f'%(T/1e3,chi(T,E)) for T in Ts))
