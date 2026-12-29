# one thrown-away sky per Sloan plate, 2000-2020, onto one grid -> old.npz
import sys,json,time,os,numpy as np; sys.path.insert(0,'DATA/infall'); from spg import post
D=1e-4*np.log(10); L0=np.log(3650.); N=int((np.log(10350)-L0)/D)+1; G=L0+np.arange(N)*D
H=json.load(open('have.json')); H.sort(key=lambda h:h[2][0]); back={h[2][0]:(h[0],h[1]) for h in H}; ids=list(back); S=[];K=[];t0=time.time(); os.makedirs('old',exist_ok=True)
# the two data sets have to be asked separately
a=np.load('../fastwind/idx.npy'); dr=dict(zip(a['id'].tolist(),a['dr'].tolist())); X={'SDSS-DR17':[i for i in ids if dr[i]=='SDSS'],'BOSS-DR17':[i for i in ids if dr[i]=='BOSS']}; print({k:len(v) for k,v in X.items()},flush=True)
for ds,I in X.items():
    for j in range(0,len(I),50):
        f=f'old/{ds[:4]}_{j:05d}.npz'
        if os.path.exists(f): continue
        r=post('spectras',dict(include='sparcl_id,sky,wavelength,ivar,dateobs_center,exptime',format='json',dataset_list=ds),I[j:j+50])[1:]; S=[];K=[];T=[]
        for x in r:
            w=np.log(np.array(x['wavelength'],float)); s=np.array(x['sky'],float); S.append(np.interp(G,w,s,left=np.nan,right=np.nan).astype('f4')); K.append((*back[x['sparcl_id']],float(x['exptime'] or 0))); T.append(x['dateobs_center'])
        np.savez(f,s=np.array(S),k=np.array(K),t=np.array(T)); time.sleep(.4)
        if j%500==0: print(ds,j,round(time.time()-t0),'s',flush=True)
print('done')
