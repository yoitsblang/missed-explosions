# visits -> daily points; sample table. NOTHING about directions is printed or fitted here.
import json,os,csv,math,datetime,numpy as np
MJ0=55197.0                                          # 2010-01-01 00:00
def mjd(s): d=datetime.datetime.fromisoformat(s[:19].strip()); return (d-datetime.datetime(1858,11,17)).total_seconds()/86400
def days(L):                                         # one day = one point per band; flux units: Vega, zero point 25
    R=[]
    for b,(t,f,e,zp) in dict(G=(0,1,2,ZP['G']),BP=(4,5,6,ZP['BP']),RP=(7,8,9,ZP['RP'])).items():
        k=np.isfinite(L[:,t])&np.isfinite(L[:,f])&(L[:,e]>0); T,F,E=L[k,t]+MJ0,L[k,f],L[k,e]
        o=np.argsort(T); T,F,E=T[o],F[o],E[o]; i=0
        while i<len(T):
            j=i
            while j<len(T) and T[j]-T[i]<1: j+=1
            w=1/E[i:j]**2; m=(F[i:j]*w).sum()/w.sum(); e=w.sum()**-.5; x=((F[i:j]-m)**2*w).sum()/max(1,j-i-1); e*=max(1,x**.5); s=10**(-.4*(zp-25)); R.append((round(T[i:j].mean(),2),b,m*s,e*s,j-i)); i=j
    return R
ZP=json.load(open('zp.json')) if os.path.exists('zp.json') else dict(G=25.62371,BP=25.3385,RP=24.7479)
def table():
    S={}
    for u in json.load(open('match.json')):
        if u['type'] in('SN Ia','SN Ia-91T-like'): S[u['id']]=dict(id=u['id'],name=u['name'],ra=u['ra'],dec=u['dec'],z=u['z'],date=mjd(u['date']),src='K',ty=u['type'],G=u['G'])
    for u in json.load(open('DATA/typed_z.json')):
        if (u.get('ttype') or '') in('SN Ia','SN Ia-91T-like') and u['id'] not in S: S[u['id']]=dict(id=u['id'],name=u['name'],ra=u['ra'],dec=u['dec'],z=u['z'],date=mjd(u['disc']),src='O',ty=u['ttype'],G=u['mn'])
    for u in json.load(open('DATA/big/t3table.json')):
        if u['type']=='Ia' and not u['not_used_because'] and not u['doubt'] and u['galaxy_redshift_measured'] not in('',None) and u['gaia_dr4'] not in S: S[u['gaia_dr4']]=dict(id=u['gaia_dr4'],name=u['name'],ra=u['ra'],dec=u['dec'],z=float(u['galaxy_redshift_measured']),date=mjd(u['found']),src='N',ty='Ia (ours)',G=u['G'])
    P='REPO/supernovae/'; W={r['gaia_dr4']:r for f in('list.csv','small_galaxies.csv') for r in csv.DictReader(open(P+f,encoding='utf8'))}
    for u in csv.DictReader(open(P+'types.csv',encoding='utf8')):      # this project's own finds with a type and a measured galaxy; start date = first Gaia visit
        i=u['gaia_dr4']
        if u['type']!='Ia' or u['my_doubt'] or not u['galaxy_redshift_measured'] or i in S: continue
        w=W[i]; S[i]=dict(id=i,name=u['name'],ra=float(w['ra_deg']),dec=float(w['dec_deg']),z=float(u['galaxy_redshift_measured']),date=mjd(w['first_visit']+' 00:00:00'),src='N',ty='Ia (ours)',G=float(w['G_brightest']))
    for u in json.load(open('ia3b.json')):             # Open Supernova Catalog, place and redshift from NED; start date = 12 days before Gaia's brightest visit
        f=f"gep/{u['id']}.npy"
        if u['id'] in S or not os.path.exists(f): continue
        L=np.load(f); 
        if len(L): S[u['id']]=dict(id=u['id'],name=u['name'],ra=u['ra'],dec=u['dec'],z=u['z'],date=float(L[np.nanargmax(L[:,1]),0])+MJ0-12,src='O',ty='SN Ia',G=u['mn'],zq=u['zq'])
    return S
def better(S):                                       # measured galaxy redshift (NED, spectroscopic) if a galaxy within 30" agrees with the register within 0.012
    N=json.load(open('nedz.json')); DZ=json.load(open('desiz.json')) if os.path.exists('desiz.json') else {}
    for i,s in S.items():
        k=[x for x in N.get(i,[]) if abs(x[2]-s['z'])<.012 and x[4]<30 and (x[3] or 'S')[0] in 'SMU']; k.sort(key=lambda x:((x[3] or 'U')[0]!='S',x[4])); s['zreg']=s['z']; s['zq']=s['zq'] if 'zq' in s else 'galaxy' if k else ('register 4+' if len(repr(s['z']).split('.')[1])>3 else 'register')
        if k: s['z']=k[0][2]
        elif i in DZ:                                 # DESI DR1 or SDSS DR17 spectrum of a galaxy within 30", same rule
            q=[x for x in DZ[i] if abs(x[1]-s['zreg'])<.012]
            if q: s['z']=q[0][1]; s['zq']='galaxy'
    return S
if __name__=='__main__':
    import collections
    S=table(); print(len(S),collections.Counter(s['src'] for s in S.values()),'z>.02',sum(.015<(s['z'] or 0)<.11 for s in S.values()),collections.Counter(s['ty'] for s in S.values())); print('no z',sum(not s['z'] for s in S.values()))
