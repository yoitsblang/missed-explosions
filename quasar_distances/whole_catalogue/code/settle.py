import numpy as np,glob
exec(open('match.py').read().split('def log')[0]);A=dict(np.load('match_main.npz'));A.update(np.load('match_late.npz'))
z=M['z'];n=len(z);CID=[l.split(',')[5] for f in glob.glob('raw/dr20_QSO_*.csv') for l in open(f).read().strip().split('\n') if l[:1].isdigit() or l[:1]=='-'];t=np.load('two.npz');h=np.load('three.npz');G=np.load('gaia.npz');zq=G['zq'];dq=np.load('raw/desi_qsocat.npz');q16=np.load('raw/dr16q.npz')
zw=np.where(A['DQ_i']>=0,dq['ZWARN'][np.maximum(A['DQ_i'],0)],-1)
S=np.where(np.isfinite(A['Q16_z']),A['Q16_z'],A['SPQ_z']);D=np.where(zw==0,A['DQ_z'],np.nan);V=A['VQ_z']
v=rd(glob.glob('raw/dr20_QSO_*.csv'),['ra','de','z','mjd','field','catalogid','sn'])
two=t['t'];one=h['one'];new=np.where(two,t['best'],np.nan);basis=np.where(two,t['who'],'').astype('U12');rej=np.zeros(n,bool)
ea=np.abs(zq-z)/(1+zq)
rej|=two&(ea<.05)&(np.abs(zq-t['best'])/(1+zq)>.1)
for lab,X in(('D',D),('V',V),('S',S)):
    k=one&(np.abs(zq-X)/(1+zq)<.05)&(ea>.1)&~np.isfinite(new);new[k]=X[k];basis[k]=lab+'+Gaia'
    k=one&(np.abs(zq-X)/(1+zq)>.1)&(ea<.05);basis[k&(basis=='')]='old ok vs '+lab
use=np.isfinite(new)&~rej
import collections as C
print(C.Counter(basis[use]),'rejected',rej.sum(),'total',use.sum(),'not yet sent',(use&~h['old']).sum());print('catalogue backed by Gaia',C.Counter(basis[np.char.startswith(basis,'old')]))
L=[]
B='https://data.sdss.org/sas/'
for i in np.where(use|rej)[0]:
    a=A['Q16_i'][i]
    if a>=0:
        p,m,f=[int(q16[c][a]) for c in('PLATE','MJD','FIBERID')];b='dr17/sdss/spectro/redux/26' if p<3510 and not p>=3500 else 'dr17/eboss/spectro/redux/v5_13_2'
        L.append((i,'S',B+f'{b}/spectra/lite/{p:04d}/spec-{p:04d}-{m}-{f:04d}.fits'))
    a=A['VQ_i'][i]
    if a>=0:
        F,m=[int(v[c][a]) for c in('field','mjd')];c=CID[a];assert len(CID)==len(v['ra']) and abs(float(c)-v['catalogid'][a])<2000;L.append((i,'V',B+f'dr20/spectro/boss/redux/v6_2_1/spectra/daily/lite/{F//1000:03d}XXX/{F:06d}/{m}/spec-{F:06d}-{m}-{c}.fits'))
open('speclist.txt','w').write('\n'.join(f'{a}|{b}|{c}' for a,b,c in L));np.savez('settled.npz',new=new,basis=basis,use=use,rej=rej);print('spectra to get',len(L))
