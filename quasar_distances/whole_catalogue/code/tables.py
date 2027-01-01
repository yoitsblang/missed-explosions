import numpy as np,json,csv,collections as C
M=dict(np.load('mq.npz'));A=dict(np.load('match_main.npz'));A.update(np.load('match_late.npz'));T=dict(np.load('settled.npz'));H=np.load('three.npz');G=np.load('gaia.npz');eye={int(a):b for a,b in json.load(open('eye.json')).items()}
z=M['z'];n=len(z);P=M['grp']=='P';dq=np.load('raw/desi_qsocat.npz');zw=np.where(A['DQ_i']>=0,dq['ZWARN'][np.maximum(A['DQ_i'],0)],-1)
# one reading per survey and class
def gal(x):return np.where(x<1.5,x,np.nan)
S=np.where(np.isfinite(A['Q16_z']),A['Q16_z'],np.where(np.isfinite(A['SPQ_z']),A['SPQ_z'],np.where(np.isfinite(A['SPG_z']),gal(A['SPG_z']),A['SPS_z'])))
Sp=np.where(np.isfinite(A['SPQ_z']),A['SPQ_z'],np.where(np.isfinite(A['SPG_z']),gal(A['SPG_z']),np.nan))
V=np.where(np.isfinite(A['VQ_z']),A['VQ_z'],np.where(np.isfinite(A['VG_z']),gal(A['VG_z']),A['VS_z']))
D=np.where(zw==0,A['DQ_z'],np.where(np.isfinite(A['DRQ_z']),A['DRQ_z'],np.where(np.isfinite(A['DRG_z']),gal(A['DRG_z']),A['DRS_z'])))
cl=lambda q,g,s:np.where(np.isfinite(q),'QSO',np.where(np.isfinite(g),'GALAXY',np.where(np.isfinite(s),'STAR','')))
cS=np.where(np.isfinite(A['Q16_z'])|np.isfinite(A['SPQ_z']),'QSO',cl(A['SPQ_z'],gal(A['SPG_z']),A['SPS_z']));cV=cl(A['VQ_z'],gal(A['VG_z']),A['VS_z']);cD=cl(np.where(zw==0,A['DQ_z'],A['DRQ_z']),gal(A['DRG_z']),A['DRS_z'])
e=lambda x:np.abs(x-z)/(1+z);zq=G['zq'];new=T['new'];size=np.abs(new-z)/(1+z)
E=np.array([eye.get(i,'') for i in range(n)])
good=T['use']&(T['basis']!='S+Gaia')&(size>.03)&((E=='new')|((E=='')))
j=[i for i in range(n) if M['name'][i]=='2MASSi J1639179+390500'];good[j]=True;new[j]=.9506;E[j]='new';T['basis'][j]='VD'
unseen_two=good&(E=='')&~np.char.endswith(T['basis'],'Gaia');print('two-survey rows never seen',unseen_two.sum(),[M['name'][i] for i in np.where(unseen_two)[0]][:9])
cor=np.where(good)[0];print('CORRECTIONS',len(cor),'already sent',H['old'][cor].sum(),'NEW',(~H['old'][cor]).sum(),C.Counter(T['basis'][cor]),'seen',(E[cor]=='new').sum(),'off by more than .1',(size[cor]>.1).sum())
print(C.Counter(M['ref'][cor[~H['old'][cor]]]).most_common(14))
f=lambda x,k=4:'' if not np.isfinite(x) else f'{x:.{k}f}'
def w(name,head,rows):
    with open('out/'+name,'w',newline='',encoding='utf8') as h:c=csv.writer(h);c.writerow(head);c.writerows(rows)
    print(name,len(rows))
base=lambda i:[M['name'][i],f'{M["ra"][i]:.6f}',f'{M["de"][i]:.6f}',M['typ'][i],f(M['rmag'][i],2)]
w('corrections.csv',['name','ra','dec','type','rmag','z_milliquas_v8','z_citation','z_corrected','z_sdss','z_sdss5_dr20','z_desi_dr1','z_gaia_quaia','basis','spectrum_looked_at','in_first_table'],[base(i)+[f(z[i],3),M['ref'][i],f(new[i]),f(S[i]),f(V[i]),f(D[i]),f(zq[i],3),T['basis'][i].replace('SD','SDSS+DESI').replace('VD','SDSS5+DESI').replace('SV','SDSS+SDSS5').replace('D+G','DESI+G').replace('V+G','SDSS5+G'),'yes' if E[i]=='new' else 'no','yes' if H['old'][i] else 'no'] for i in cor])
# all discrepancies
any_=P&((e(S)>.01)|(e(Sp)>.01)|(e(V)>.01)|(e(D)>.01));st=np.full(n,'open',dtype='U40')
sup=sum(((e(x)<=.01)&np.isfinite(x)).astype(int) for x in(S,V,D));mx=np.nanmax(np.array([np.where(np.isfinite(x),e(x),0) for x in(S,Sp,V,D)]),0)
st[(mx<=.03)]='small shift (0.01 to 0.03)'
st[(mx>.03)&(sup>=1)]='one survey agrees with Milliquas'
gs=(np.abs(zq-z)/(1+zq)<.05)&(sup==0)&(mx>.1);st[gs]='Gaia agrees with Milliquas';st[good]='correction'
rej=T['rej']&~good;st[rej]='Milliquas probably right'
bad=np.isin(E,['neither','old']);st[bad&~good&(mx>.03)]='open, looked at'
k=np.where(any_|good)[0];print('all discrepancies',len(k),C.Counter(st[k]))
w('all_discrepancies.csv',['name','ra','dec','type','rmag','z_milliquas_v8','z_citation','z_sdss_dr16q_or_pipeline','sdss_class','z_sdss_pipeline','z_sdss5_dr20','sdss5_class','z_desi_dr1','desi_class','z_gaia_quaia','status'],[base(i)+[f(z[i],3),M['ref'][i],f(S[i]),cS[i],f(Sp[i]),f(V[i]),cV[i],f(D[i]),cD[i],f(zq[i],3),st[i]] for i in k])
o=np.where(st=='open')[0];o=o[np.isin(o,k)];print('open by citation',C.Counter(M['ref'][o]).most_common(12),'brighter than 19',(M['rmag'][o]<19).sum())
# candidates
c=(M['grp']!='P')&(np.isfinite(S)|np.isfinite(V)|np.isfinite(D));q=(cS=='QSO')|(cV=='QSO')|(cD=='QSO');ga=~q&((cS=='GALAXY')|(cV=='GALAXY')|(cD=='GALAXY'));s=~q&~ga
for g in 'CB':
    m=c&(M['grp']==g);print(g,'of',(M['grp']==g).sum(),'with clean spectrum',m.sum(),'QSO',(m&q).sum(),'GAL',(m&ga).sum(),'STAR',(m&s).sum(),'| SDSS-V only view',(np.isin(cV,['QSO','GALAXY','STAR'])&(M['grp']==g)).sum(),C.Counter(cV[(M['grp']==g)&(cV!='')]))
zn=np.where((cV=='QSO'),V,np.where(cD=='QSO',D,S));zn=np.where(q,zn,np.where(np.isfinite(D),D,np.where(np.isfinite(V),V,S)));two=c&np.isfinite(V)&np.isfinite(D);ag=np.abs(V-D)/(1+D)<=.01;print('candidates with two surveys',two.sum(),'agree',(two&ag).sum(),'disagree',(two&~ag).sum())
k=np.where(c)[0];er=np.abs(z-zn)/(1+zn)
kq=c&q&np.isfinite(z);print('estimated z off by >.1',(er[kq]>.1).mean().round(3),'of',kq.sum())
w('candidates_with_spectra.csv',['name','ra','dec','type','rmag','z_milliquas_v8','z_citation','spectrum_says','z_spectrum','z_sdss','sdss_class','z_sdss5_dr20','sdss5_class','z_desi_dr1','desi_class'],[base(i)+[f(z[i],3),M['ref'][i],'two surveys disagree' if two[i] and not ag[i] else 'QSO' if q[i] else 'GALAXY' if ga[i] else 'STAR','' if two[i] and not ag[i] else f(zn[i]),f(S[i]),cS[i],f(V[i]),cV[i],f(D[i]),cD[i]] for i in k])
np.savez('final.npz',good=good,st=st,S=S,V=V,D=D,any_=any_)
