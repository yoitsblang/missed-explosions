# answer to the referee question: is the far Mg II doublet really a nearby galaxy's Mg b triplet? equivalent widths of ALL expected lines for both readings
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import csv,json,numpy as np; from second import load; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from tmpl import norm
a=json.load(open('cand_sv.json')); R=list(csv.DictReader(open('WORK/jets_gas_behind_table_redshift.csv'))); D=1.15e-4; X=np.log(3600.)+D*np.arange(8740); W=np.exp(X)
FAR=[('FeII2344',2344.21),('FeII2374',2374.46),('FeII2383',2382.76),('FeII2587',2586.65),('FeII2600',2600.17),('MgII2796',2796.35),('MgII2804',2803.53),('MgI2853',2852.96),('CIV1548',1548.2),('CIV1551',1550.77),('AlII1671',1670.79)]
NEAR=[('CaK',3934.8),('CaH',3969.6),('Gband',4305.6),('Mgb1',5168.7),('Mgb2',5174.1),('Mgb3',5185.0),('Fe5270',5270.),('Fe5335',5335.),('NaD',5894.6)]
def ew(n,w,lam,hw=4.5):      # observed equivalent width in Angstrom inside +-hw A, local level from 12-40 A on both sides
    i=np.where((abs(W-lam)<hw)&(w>0))[0]; c=np.where((abs(W-lam)>12)&(abs(W-lam)<40)&(w>0))[0]
    if len(i)<5 or len(c)<20: return None
    m=np.average(n[c],weights=w[c]); d=W*D; e=((1-n[i]/m)*d[i]).sum(); s=np.sqrt((d[i]**2/w[i]/m**2).sum()); return e,s
RZ=json.load(open('refined.json')) if os.path.exists('refined.json') else {}
def run():
    out=[]; fig,ax=plt.subplots(27,1,figsize=(12,54))
    for k,r in enumerate(R):
        n=r['fermi_name']; s=a.get(n) or a.get(n.strip()); 
        if not s: print(n,'no SDSS-V'); continue
        p=f"sdssv/fits/{s['sid']}.fits"; 
        if not os.path.exists(p): print(n,'no file'); continue
        f,w=load(p); g,wn,_=norm(f,w); g=g+1; zf=RZ.get(n,(0,None))[1] or float(r['gas_at_redshift']); zt=float(r['table_redshift'])
        F={m:ew(g,wn,l*(1+zf)) for m,l in FAR if 3750<l*(1+zf)<9200}; N={m:ew(g,wn,l*(1+zt)) for m,l in NEAR if 3750<l*(1+zt)<9200}
        t=lambda d:' '.join('%s %.1f(%.0f)'%(m,v[0],v[0]/v[1]) for m,v in d.items() if v); print(n,'zfar',zf,'ztab',zt,'\n   FAR ',t(F),'\n   NEAR',t(N)); out.append((n,zf,zt,{m:v for m,v in F.items() if v},{m:v for m,v in N.items() if v}))
        A=ax[k]; q=(W>2320*(1+zf))&(W<2900*(1+zf))&(w>0) if zf<1.6 else (W>3700)&(W<7700)&(w>0); y=np.convolve(g,np.ones(5)/5,'same'); A.plot(W[q],y[q],lw=.6,color='#222'); A.set_title(f"{n}  far {zf}  table {zt}",fontsize=8,loc='left'); lo,hi=np.percentile(y[q],[.2,99.8]) if q.sum()>50 else (0,2); A.set_ylim(lo-.05,hi+.05)
        for m,l in FAR: 
            if q.any() and W[q][0]<l*(1+zf)<W[q][-1]: A.axvline(l*(1+zf),color='#257de0',lw=.7,alpha=.6)
        for m,l in NEAR:
            if q.any() and W[q][0]<l*(1+zt)<W[q][-1]: A.axvline(l*(1+zt),color='#f47230',lw=.7,alpha=.6,ls='--')
    json.dump(out,open('mgtest.json','w')); plt.tight_layout(); plt.savefig('mgtest.png',dpi=70)
if __name__=="__main__": run()
