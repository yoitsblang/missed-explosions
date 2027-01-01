import os;os.environ.update(OPENBLAS_NUM_THREADS='1')
import numpy as np,glob,io,time,re
from scipy.spatial import cKDTree
M=dict(np.load('mq.npz'))
def xyz(r,d):r,d=np.radians(r),np.radians(d);return np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
def rd(fs,cols):
    P=[]
    for f in fs:
        t=open(f).read();
        if t.startswith('#'):t=t.split('\n',1)[1]
        h,t=t.split('\n',1);h=[x.strip() for x in h.split(',')]
        t=re.sub(r'[A-Za-z][A-Za-z_ ]{2,}','0',t) if ('class' in h or 'survey' in h) else t
        t=t.strip().replace(',,',',nan,').replace(',,',',nan,').replace('\n',',');v=np.fromstring(t,sep=',');assert len(v)%len(h)==0,(f,len(v),h);P.append(v.reshape(-1,len(h))[:,[h.index(c) for c in cols]])
    P=np.concatenate(P);return {c:P[:,i] for i,c in enumerate(cols)}
def log(*a):print(time.strftime('%H:%M:%S'),*a,flush=True)
import sys
J='../joinz/';R={}
if sys.argv[1]=='main':
    a=rd(glob.glob(J+'sdss_flag_*.csv'),['ra','dec','z','zWarning']);k=a['zWarning']==0;R['SPQ']=(a['ra'][k],a['dec'][k],a['z'][k]);R['SPQw']=(a['ra'][~k],a['dec'][~k],a['z'][~k])
    a=rd(glob.glob(J+'sdss_gal_[0-9]*.csv'),['ra','dec','z','zWarning']);k=a['zWarning']==0;R['SPG']=(a['ra'][k],a['dec'][k],a['z'][k]);log('sdss read')
    a=rd(glob.glob('raw/s3_sstar_*.csv'),['ra','de','z']);R['SPS']=(a['ra'],a['de'],a['z'])
    for c in('QSO','GALAXY','STAR'):
        a=rd(glob.glob(f'raw/dr20_{c}_*.csv'),['ra','de','z']);R['V'+c[0]]=(a['ra'],a['de'],a['z'])
    d=np.load('raw/desi_qsocat.npz');print('DESI qso cat zwarn',np.unique(d['ZWARN'],return_counts=True)[1][:3],'mask0',(d['QSO_MASKBITS']==0).mean());R['DQ']=(d['TARGET_RA'],d['TARGET_DEC'],d['Z'])
    a=rd([J+'desi_qso.csv'],['ra','dec','z']);R['DRQ']=(a['ra'],a['dec'],a['z'])
    a=rd([J+'desi_galaxy.csv'],['ra','dec','z']);R['DRG']=(a['ra'],a['dec'],a['z']);log('desi read')
if sys.argv[1]=='late':
    R={};a=rd(glob.glob('raw/desi_star_*.csv'),['ra','de','z']);R['DRS']=(a['ra'],a['de'],a['z']);q=np.load('raw/dr16q.npz');R['Q16']=(q['RA'],q['DEC'],q['Z'])
X=xyz(M['ra'],M['de']);rad=2*np.sin(np.radians(1.5/3600)/2);out={}
Y=xyz(M['ra']+30/3600/np.cos(np.radians(M['de'])),M['de'])
for n,(r,e,z) in R.items():
    T=cKDTree(xyz(r,e));D,i=T.query(X,k=2,distance_upper_bound=rad);ok=D[:,0]<rad
    out[n+'_i']=np.where(ok,i[:,0],-1).astype('i4');out[n+'_z']=np.where(ok,z[np.minimum(i[:,0],len(z)-1)],np.nan);out[n+'_d']=np.where(ok,np.degrees(D[:,0])*3600,np.nan).astype('f4')
    two=D[:,1]<rad;out[n+'_z2']=np.where(two,z[np.minimum(i[:,1],len(z)-1)],np.nan)
    s=(T.query(Y,k=1,distance_upper_bound=rad)[0]<rad).sum();print(f'{n:5s} rows {len(z):9d} matched {ok.sum():8d} two {two.sum():6d} shifted control {s}',flush=True)
np.savez('match_'+sys.argv[1]+'.npz',**out)
