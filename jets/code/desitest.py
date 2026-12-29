# the same line test on the DESI spectra, where DESI looked too
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import csv,json,numpy as np; import mgtest as m; from tmpl import norm
z=np.load('sp.npz',allow_pickle=True); I=[str(x) for x in z['I']]; RZ=json.load(open('refined.json')); R=list(csv.DictReader(open('WORK/jets_gas_behind_table_redshift.csv')))
out={}
for r in R:
    n=r['fermi_name']
    if n not in I: continue
    i=I.index(n); f,w=z['F'][i].astype(float),z['V'][i].astype(float); g,wn,_=norm(f,w); g=g+1; z0=RZ[n][1] or float(r['gas_at_redshift']); zt=float(r['table_redshift']); L=[l for _,l in m.FAR if 3700<l*(1+z0)<9700]; best=(0,z0)
    for zz in z0+np.arange(-.004,.004,.0001):
        a=b=0
        for l in L:
            k=np.where(abs(m.W-l*(1+zz))<9)[0]; p=np.exp(-.5*((m.W[k]-l*(1+zz))/1.4)**2); a+=((1-g[k])*wn[k]*p).sum(); b+=(wn[k]*p*p).sum()
        if a/np.sqrt(b+1e-9)>best[0]: best=(a/np.sqrt(b+1e-9),zz)
    zz=best[1]; F={k:m.ew(g,wn,l*(1+zz)) for k,l in m.FAR if 3700<l*(1+zz)<9700}; N={k:m.ew(g,wn,l*(1+zt)) for k,l in m.NEAR if 3700<l*(1+zt)<9700}; t=lambda d:' '.join('%s %.1f(%.0f)'%(k,v[0],v[0]/v[1]) for k,v in d.items() if v)
    print(n,'S/N %.0f'%np.median(np.sqrt(wn[wn>0])),'SDSS-V z',RZ[n][1],'| DESI best z %.4f joint %.1f sigma'%(zz,best[0]),'\n  FAR ',t(F),'\n  NEAR',t({k:v for k,v in N.items() if k in('CaK','CaH','Gband','NaD','Mgb2')})); out[n]=dict(z=round(float(zz),4),S=round(float(best[0]),1),F={k:v for k,v in F.items() if v},N={k:v for k,v in N.items() if v})
json.dump(out,open('desitest.json','w'))
