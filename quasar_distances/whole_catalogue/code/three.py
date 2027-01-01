import numpy as np,collections as C,csv
from scipy.spatial import cKDTree
src=open('two.py').read().split('# already sent')[0];exec(src)
def xyz(r,d):r,d=np.radians(r),np.radians(d);return np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
Q=r'..\../';T=cKDTree(xyz(M['ra'],M['de']));rad=np.radians(2/3600)
old=np.zeros(n,bool)
for f in('milliquas_update.csv','corrected_quasars.csv'):
    H=list(csv.DictReader(open(Q+f,encoding='utf8')));d,i=T.query(xyz(np.array([float(h['ra']) for h in H]),np.array([float(h['dec']) for h in H])));ok=d<rad
    old[i[ok]]=True;print(f,len(H),'found in v8',ok.sum())
    if 'update' in f:
        zc=np.array([float(h['z_corrected']) for h in H]);b=best[i];k=ok&~np.isnan(b);print('  sent rows where two surveys give a value',k.sum(),'agree with what we sent',(np.abs(b-zc)/(1+zc)<=.01)[k].sum())
        k=ok&sup[i];print('  sent rows where some survey reading supports the old value',k.sum(),[(H[j]['name'],H[j]['z_milliquas_v8'],H[j]['z_corrected'],H[j]['basis']) for j in np.where(k)[0][:12]])
new=t&~old;dd=np.abs(best-z)/(1+z);print('settled by two surveys',t.sum(),'already sent',(t&old).sum(),'NEW',new.sum(),'new with size >0.02/0.05/0.1',[(new&(dd>a)).sum() for a in(.02,.05,.1)])
print(C.Counter(M['ref'][new]).most_common(12))
# one survey only, nothing supports the catalogue
P=M['grp']=='P';bad=np.zeros(n,bool)
for r in R:bad|=(Z[r]==Z[r])&~near(Z[r],z)
one=P&bad&~sup&~t;print('one survey against, none for',one.sum(),'not sent',(one&~old).sum());np.savez('three.npz',old=old,new=new,one=one)
# candidates
for g in 'CB':
    c=M['grp']==g;v={k:c&np.any([A[r+'_i']>=0 for r in rs],0) for k,rs in dict(Vq=['VQ'],Vg=['VG'],Vs=['VS'],Dq=['DQ','DRQ'],Dg=['DRG'],Ds=['DRS'],Sq=['Q16','SPQ'],Sg=['SPG'],Ss=['SPS']).items()}
    q=v['Vq']|v['Dq']|v['Sq'];ga=(v['Vg']|v['Dg']|v['Sg'])&~q;s=(v['Vs']|v['Ds']|v['Ss'])&~q&~ga;both=q&(v['Vs']|v['Ds']|v['Ss']|v['Vg']|v['Dg'])
    a=q|ga|s;print(g,'with spectrum',a.sum(),'quasar',q.sum(),'galaxy only',ga.sum(),'star only',s.sum(),'quasar in one, other class in another',both.sum())
    V=v['Vq']|v['Vg']|v['Vs'];print('   SDSS-V alone:',V.sum(),'quasar %.2f%%'%(100*v['Vq'].sum()/V.sum()),'star',(v['Vs']&~v['Vq']).sum())
    zs=np.nanmean(np.array([np.where(A['DQ_i']>=0,Z['DQ'],Z['VQ'])]),0);k=q&(zs==zs)&~np.isnan(z);e=np.abs(z-zs)/(1+zs)
    if k.sum():
        print('   candidate z vs spectrum: n',k.sum(),'within .05',(e[k]<.05).mean().round(3),'.1',(e[k]<.1).mean().round(3),'.2',(e[k]<.2).mean().round(3))
        for r,_ in C.Counter(M['ref'][k]).most_common(6):
            m=k&(M['ref']==r);print('    ',r,m.sum(),(e[m]<.1).mean().round(3))
