import json,re,urllib.request,math,numpy as np,csv,os
F=json.load(open('fam2.json')); DROP={'H211','ZTF20aalbfpx','ZTF19abtdulo'}; F=[f for f in F if f['e']['n'] not in DROP]
from math import *
def dl(z,H=70.,Om=.3):
    x=np.linspace(0,z,400); c=299792.458/H*np.trapezoid(1/np.sqrt(Om*(1+x)**3+1-Om),x); return c*(1+z),c/(1+z)
Z=json.load(open('sibdust.json')) if os.path.exists('sibdust.json') else {}
for f in F:
    e=f['e']; n=e['n']
    if n not in Z:
        s=re.sub(r'\s+',' ',urllib.request.urlopen(urllib.request.Request(f"https://irsa.ipac.caltech.edu/cgi-bin/DUST/nph-dust?locstr={e['ra']}+{e['dec']}+equ+j2000",headers={'User-Agent':'research script'}),timeout=60).read().decode()); Z[n]=float(re.findall(r'<meanValueSandF> ([\d.]+)',s)[0])
json.dump(Z,open('sibdust.json','w'))
for f in F:
    e=f['e']; e['ebv']=Z[e['n']]; z=[(float(p['z']),p['n']) for p in f['P'] if p['z']]
    if z: f['z'],f['zs']=round(z[0][0],4),z[0][1]
    elif e['z'] and 'measured' in (e['zk'] or ''): f['z'],f['zs']=float(e['z']),'galaxy'
    else: f['z']=f['zs']=None
    if f['z']:
        D,A=dl(f['z']); R=2.6 if e['page']!='supernovae' else 2.3; f['mu']=5*log10(D*1e5); f['kpc']=[round(p['sep']*A*1e3/206265,1) for p in f['P']]
        f['M']=round(float(e['mag'])-f['mu']-R*e['ebv'],1) if e['mag'] and e['mag']!='None' else None; f['Mly']=round(D/(1+f['z'])*3.2616)
    print(e['n'],e['date'],e['mag'],'E(B-V)',e['ebv'],'z',f['z'],f['zs'],'M',f.get('M'),'kpc',f.get('kpc'),f.get('Mly'),'|',[(p['n'],p['type'],p['sep']) for p in f['P']])
json.dump(F,open('sib3.json','w'),ensure_ascii=False); print(len(F))
