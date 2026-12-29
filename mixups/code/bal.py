import sys,csv,numpy as np,json; sys.path.insert(0,'DATA/misfit'); from sq import q as q0; import time; sys.path.insert(0,'.'); from pairs import P,PV
def q(s,t):
    for k in range(6):
        try: return q0(s,t)
        except Exception as e: print(repr(e)[:70]); time.sleep(10)
rd=lambda r:list(csv.DictReader([l for l in r.splitlines() if l.strip() and l[0]!='#']))
import os
if not os.path.exists('bal.json'):
    B={}
    for c in('z_pipe','z_qn'): B[c]=rd(q(f"SELECT sdss_name,plate,mjd,fiberid,ra,dec,z_vi,{c} zw,bal_prob,bi_civ,ai_civ,sn_median_all sn,psfmag_i i FROM mos_sdss_dr16_qso WHERE z_vi>1.57 AND {c}>0.01 AND z_conf=3 AND ABS(LOG((1+{c})/(1+z_vi)))>0.05",240))
    B['ctl']=rd(q("SELECT FLOOR(z_vi*10) a,FLOOR(psfmag_i*2) b,COUNT(*) n,SUM(CASE WHEN bal_prob>0.75 THEN 1 ELSE 0 END) k FROM mos_sdss_dr16_qso WHERE z_vi>1.57 AND z_pipe>0.01 AND z_conf=3 AND ABS(LOG((1+z_pipe)/(1+z_vi)))<0.01 GROUP BY FLOOR(z_vi*10),FLOOR(psfmag_i*2)",240)); json.dump(B,open('bal.json','w'))
B=json.load(open('bal.json')); C={(int(float(r['a'])),int(float(r['b']))):(int(r['n']),int(r['k'])) for r in B['ctl']}; print('controls',sum(v[0] for v in C.values()),'gas share %.1f%%'%(100*sum(v[1] for v in C.values())/sum(v[0] for v in C.values())))
def share(R,nm):
    g=e=n=0
    for r in R:
        c=C.get((int(float(r['z_vi'])*10),int(np.floor(float(r['i'])*2))))
        if not c or c[0]<30: continue
        n+=1; g+=float(r['bal_prob'])>.75; e+=c[1]/c[0]
    if n: rng=np.random.default_rng(1); f=g/n; se=(f*(1-f)/n)**.5; print(f'  {nm}: {n}, with blowing gas {g} = {100*f:.0f}% +- {100*se:.0f}, expected {100*e/n:.1f}%, factor {g/max(e,1e-9):.1f}')
for c in('z_pipe','z_qn'):
    R=B[c]; lr=np.array([np.log((1+float(r['zw']))/(1+float(r['z_vi']))) for r in R]); d=abs(lr[:,None]-PV); k=d.argmin(1); h=d.min(1)<.006; print(c,len(R)); key=[(P[i][1],P[i][2]) if ok else None for i,ok in zip(k,h)]
    for nm,S in (('carbon for hydrogen',[('CIV','Lya'),('CIV','NV')]),('carbon IV for magnesium',[('CIV','MgII')]),('carbon III for magnesium',[('CIII]','MgII')]),('carbon III for carbon IV',[('CIII]','CIV')]),('carbon III for hydrogen',[('CIII]','Lya'),('CIII]','NV')]),('hydrogen for others',[('Lya','CIV'),('Lya','MgII'),('NV','CIV'),('NV','MgII')])): share([r for r,x in zip(R,key) if x in S],nm)
    share([r for r,x in zip(R,key) if x is None],'on no pair')
