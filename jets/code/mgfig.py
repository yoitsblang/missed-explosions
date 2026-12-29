import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import csv,json,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from second import load; from tmpl import norm; from mgtest import FAR,NEAR,W
a=json.load(open('cand_sv.json')); c=json.load(open('cand.json')); T=json.load(open('mgtest.json')); f=json.load(open('sdssv/allspec.json')); R={r['fermi_name']:r for r in csv.DictReader(open('WORK/jets_gas_behind_table_redshift.csv'))}
rows=[]; st=[]
for n,zf,zt,F,N in T:
    sid=a[n]['sid']; u=next((x['sas_url'] for x in f if x['sdss_id']==sid),''); fe=[m for m in F if m.startswith('Fe') and F[m][0]/F[m][1]>=4]; mg=[F[m][0]/F[m][1] for m in ('MgII2796','MgII2804') if m in F]
    v='Mg II pair and at least two Fe II lines above 4 sigma' if len(mg)==2 and min(mg)>=4 and len(fe)>=2 else 'Mg II pair and one Fe II line above 4 sigma' if len(mg)==2 and min(mg)>=4 and len(fe)==1 else 'C IV pair' if F.get('CIV1548',[0,1])[0]/F.get('CIV1548',[0,1])[1]>5 else 'weaker here, see note'
    if v.startswith('Mg II pair and at'): st.append(n)
    near=[m for m in ('CaK','CaH','Gband','NaD') if m in N and N[m][0]/N[m][1]>=4 and N[m][0]>0]
    d=dict(fermi_name=n,sdss_id=sid,sdss_file=u.split('/')[-1],desi_dr1_targetid=(c.get(n) or {}).get('tid',''),table_redshift=zt,gas_at_redshift=zf,joint_significance=json.load(open('refined.json'))[n][2],verdict=v)
    for m,_ in FAR[:8]: d['EW_'+m]='%.2f'%F[m][0] if m in F else ''; d['err_'+m]='%.2f'%F[m][1] if m in F else ''
    for m in ('CaK','CaH','Gband','NaD'): d['EWnear_'+m]='%.2f'%N[m][0] if m in N else ''; d['errnear_'+m]='%.2f'%N[m][1] if m in N else ''
    rows.append(d); print(n,v,fe,'near lines >4 sigma:',near)
o=open('WORK/jets_27_line_check.csv','w',newline='',encoding='utf8'); w=csv.DictWriter(o,rows[0].keys()); w.writeheader(); w.writerows(rows); o.close(); print(len(rows),'two Fe II or more',len(st))
fig,ax=plt.subplots(2,1,figsize=(12,7.4))
for A,n in zip(ax,('J0438.9-4521','J1359.1+5544')):
    zf=json.load(open('refined.json'))[n][1]; zt=float(R[n]['table_redshift']); F_,w_=load(f"sdssv/fits/{a[n]['sid']}.fits"); g,wn,_=norm(F_,w_); g=g+1; y=np.convolve(g*wn,np.ones(5)/5,'same')/np.maximum(np.convolve(wn,np.ones(5)/5,'same'),1e-9); q=(W>2330*(1+zf))&(W<2895*(1+zf))&(w_>0); A.plot(W[q],y[q],lw=.8,color='#222'); lo=y[q].min(); A.set_ylim(lo-.05,1+(1-lo)*.75); A.set_xlim(W[q][0],W[q][-1])
    top=1+(1-lo)*.62
    for m,l in FAR[:8]: x=l*(1+zf); A.plot([x,x],[lo-.03,1+(1-lo)*.42],color='#257de0',lw=1,alpha=.55); A.text(x,1+(1-lo)*(.60 if m in('MgII2804','FeII2383','FeII2600','FeII2344') else .45),m.replace('II',' II ').replace('MgI2','Mg I 2'),color='#1b5fae',fontsize=9,ha='center')
    for m,l in NEAR:
        x=l*(1+zt)
        if W[q][0]<x<W[q][-1]: A.plot([x,x],[lo-.05,lo+.08*(1-lo)],color='#f47230',lw=2); 
    A.set_title(f"{n}: absorber at z = {zf} (blue) against a galaxy at the table value {zt} (orange ticks: Mg b, Fe 5270, Fe 5335)",loc='left',fontsize=11); A.set_ylabel('light, smooth part divided out')
ax[1].set_xlabel('wavelength, Angstrom (vacuum)'); plt.tight_layout(); plt.savefig('WORK/jets_line_check.png',dpi=130)
