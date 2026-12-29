# blind sheet: real passes, false-place passes and failed troughs, mixed, half mirrored; key written to a file that is not printed
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,pickle,numpy as np; from scipy.ndimage import gaussian_filter1d; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
C=299792.458; D=2.3e-4; G0=np.log(2560.); M=3050; DV=D*C; rng=np.random.default_rng(20261229)
P=lambda o: o['mgd']>=.15 and o['T']>o['mx'] and (((o['he'] or 0)>=5) or ((o['hy'] or 0)>=5 and (o['he'] or 0)>=2.5))
R=[dict(x,g=g) for g in range(6) for x in json.load(open(f'r_real_{g}.json'))['out']]; S={}
for g in range(6): S.update(pickle.load(open(f'r_real_{g}.pkl','rb')))
a=[(x,0.,'real') for x in R if P(x)]; n=len(a); fa=[(x,float(f),'false') for x in R if x['mgd']>=.15 and not P(x) for f in x['fa'][:1]]; no=[(x,0.,'fail') for x in R if x['mgd']>=.15 and not P(x) and not x['fa']]
J=a+[fa[i] for i in rng.choice(len(fa),min(n,len(fa)),replace=False)]+[no[i] for i in rng.choice(len(no),n,replace=False)]; J=[J[i] for i in rng.permutation(len(J))]; mir=rng.random(len(J))<.5
json.dump([dict(n=i+1,t=x['t'],v=x['v'],shift=f,kind=k,mir=bool(m)) for i,((x,f,k),m) in enumerate(zip(J,mir))],open('sheet/KEY_do_not_open.json','w')); print(len(J),'panels')
L=(('Mg',2796.35,0),('He 3889',3889.75,1),('He 3188',3188.67,1),('H beta',4862.68,1),('H gamma',4341.68,1)); q=int(6500/DV); vx=np.arange(-q,q+1)*DV
for pg in range(0,len(J),24):
    fig,ax=plt.subplots(4,6,figsize=(24,17)); 
    for x_ in ax.ravel(): x_.axis('off')
    for x_,i in zip(ax.ravel(),range(pg,min(pg+24,len(J)))):
        (x,f,k),m=J[i],mir[i]; r,iv=S[x['t']][:2]; r=r.astype(float); iv=iv.astype(float); x_.axis('on'); off=0
        for nm,l,sh in L:
            c=int(round((np.log(l*(1+f*sh))-G0+x['dz']/C+np.log1p(x['v']/C))/D)); ix=np.arange(c-q,c+q+1); ok=(ix>=0)&(ix<M); y=np.full(len(ix),np.nan); w=np.zeros(len(ix)); y[ok]=r[ix[ok]]; w[ok]=iv[ix[ok]]; y0=np.where(w>0,y,0); s=2.2; g=gaussian_filter1d(y0*w,s)/np.maximum(gaussian_filter1d(w,s),1e-9); g[gaussian_filter1d((w>0)*1.,s)<.5]=np.nan
            if np.isfinite(g).mean()<.5: continue
            am=.25 if nm=='Mg' else 1.; g=(g-np.nanmedian(g))*am; g=g[::-1] if m else g; lim=.32 ; x_.plot(vx,np.clip(g,-.3,.3)-off,lw=.9,c='#222' if nm=='Mg' else '#1a5fb4' if 'He' in nm else '#c0392b'); x_.text(-6300,-off+.06,nm,fontsize=8); off+=.34
        x_.axvline(0,c='#999',ls=':',lw=.8); hw=x['w']/2; x_.axvspan(-hw,hw,color='#f1c40f',alpha=.13,lw=0); x_.set_title(str(i+1),fontsize=13,loc='left',pad=2); x_.set_yticks([]); x_.set_xlim(-6500,6500); x_.tick_params(labelsize=7)
    plt.tight_layout(h_pad=.3,w_pad=.2); plt.savefig(f'sheet/s{pg//24+1}.png',dpi=62); plt.close()
