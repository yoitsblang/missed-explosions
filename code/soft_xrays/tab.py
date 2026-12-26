# numbers for each kept source: would a steady source have hidden in scan 1?  brightness, power, chance of a wrong galaxy.  tab.py -> tab.json, tab.txt
import json,math
from scipy.stats import poisson
S=json.load(open('sel.json')); P=json.load(open('pz.json')) if __import__('os').path.exists('pz.json') else {}; X=json.load(open('pt.json')) if __import__('os').path.exists('pt.json') else {}
def DL(z):  # Mpc, flat 70/0.3
    n=200; s=0
    for i in range(n): u=z*(i+.5)/n; s+=1/math.sqrt(.3*(1+u)**3+.7)
    return (1+z)*4282.7*s*z/n
N=lambda r:10**(.49*(r-19)+2.75)/3600**2   # galaxies brighter than r per square arcsec (about 560 per square degree at r=19)
O=[]
for r in S:
    x=r['x']; k=r['c3']; e3,e1=r['exp3'],r['exp1'] or None; pz=[q for q in P.get(r['n'],[]) if q['type']!='DUP']; pz=pz[0] if pz else {}
    z=float(pz.get('z_spec') or -99); kind='measured'
    if z<0: z=float(pz.get('z_phot_median') or -99); kind='estimated'
    if x['zS']: z=float(x['zS']); kind='measured'
    f1=e1/e3 if e1 else .33; lam=k*f1; lim=max(8,r['c1']+0)
    p0=poisson.cdf(7,lam) if r['c1']==0 else poisson.cdf(r['c1'],lam)   # steady source: chance to give fewer than 8 counts (not listed) or as few as seen
    ro=(k-r['c1'])/max(1,e3*(1-f1)); r1=r['c1']/(e3*f1); F=ro*1.0e-12; rm=float(x['r0mag'] or 99); sep=float(x['SepLS10ERO'])
    O.append(dict(n=r['n'],ra=float(x['RALdeg']),dec=float(x['DELdeg']),counts=k,b=r['b'],c1=r['c1'],hard=r['hard'],p0=float(p0),later_rate=ro,first_rate=r1,flux=F,r=rm,z=z,kind=kind,Mr=rm-5*math.log10(DL(z)*1e5) if z>0 else None,L=F*4*math.pi*(DL(z)*3.086e24)**2 if z>0 else None,sep=sep,err=r['err'],chance=N(rm)*math.pi*max(sep,r['err'])**2,W=r['w'],known=bool(r['extra'] or r['paper'])))
O.sort(key=lambda o:(o['known'],o['p0'])); json.dump(O,open('tab.json','w'))
for o in O: print(o['n'].split('J')[1],'%.0f(%.0f)'%(o['counts'],o['c1']),'hard %.2f'%o['hard'],'P0 %.1e'%o['p0'],'flux %.1e'%o['flux'],'r %.1f'%o['r'],'z %.3f %s'%(o['z'],o['kind'][0]),'M %.1f'%o['Mr'] if o['Mr'] else '','L %.0e'%o['L'] if o['L'] else '','sep %.1f±%.1f'%(o['sep'],o['err']),'chance %.4f'%o['chance'],'W %.2f'%o['W'] if o['W'] is not None else '','KNOWN' if o['known'] else '')
