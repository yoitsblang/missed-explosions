import sys,time,numpy as np; sys.path.insert(0,'TOOLS'); from spg import post
O=[]; t0=time.time(); z=2.40
while z<4.3:
    dz=.02 if z<3 else .04 if z<3.4 else .1; r=post('find',dict(limit=24000),dict(outfields=['sparcl_id','specid','redshift','ra','dec','data_release'],search=[['data_release','BOSS-DR17','SDSS-DR17'],['redshift',z,z+dz],['spectype','QSO']]))[1:]
    if len(r)>=24000: print('FULL',z,len(r))
    O+=[(x['sparcl_id'],int(x['specid']),x['redshift'],x['ra'],x['dec'],(x.get('data_release') or x.get('_dr'))[:4]) for x in r]; print(round(z,2),len(r),len(O),round(time.time()-t0),'s',flush=True); z+=dz; time.sleep(.5)
np.save('idx.npy',np.array(O,dtype=[('id','U36'),('sid','i8'),('z','f8'),('ra','f8'),('dec','f8'),('dr','U4')])); print('rows',len(O),'unique',len({o[0] for o in O}))
