import pandas as pd,numpy as np,pickle,os,hashlib
T=pd.read_pickle('T.pkl'); T['name']=T.jpg_loc_gz_arcsinh_vis_only.str.split('/').str[-1]; d=lambda r,c:np.degrees(np.arccos(np.clip(np.sin(np.radians(T.declination))*np.sin(np.radians(c))+np.cos(np.radians(T.declination))*np.cos(np.radians(c))*np.cos(np.radians(T.right_ascension-r)),-1,1)))
T['field']=np.where(d(52.93,-28.09)<5,'Fornax',np.where(d(61.24,-48.42)<8,'South',np.where(T.declination>60,'North','other')))
T['s2']=~T.warning_galaxy_fails_training_cuts; print(T.groupby('field')[['s1','s2']].sum(), 'both',(T.s1&T.s2).sum())
r=np.random.default_rng(20261228); S=T[T.s1].name.to_numpy(); eye=list(r.choice(S,300,replace=False)); open('eye_names.txt','w').write('\n'.join(eye)); E=set(eye)
pickle.dump({n:(bool(a),bool(b),n in E) for n,a,b in zip(T.name,T.s1,T.s2) if a or b},open('want.pkl','wb')); T.to_pickle('T.pkl')
if not os.path.exists('secret_seed.txt'): s=os.urandom(16).hex(); open('secret_seed.txt','w').write(s)
print('seed fingerprint',hashlib.sha256(open('secret_seed.txt','rb').read()).hexdigest()[:16]); os.makedirs('eye',exist_ok=True)
