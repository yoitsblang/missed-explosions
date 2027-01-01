import os;os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
from mfits import table
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
M=dict(np.load('mq.npz'));T=dict(np.load('settled.npz'));z=M['z'];g=np.random.default_rng(29)
have={(int(f.split('_')[0]),f.split('_')[1][0]) for f in os.listdir('spec')};done={abs(k['i']) for k in json.load(open('key.json'))if k['i']>0}
ids=[i for i in sorted({a for a,_ in have}) if T['use'][i] and i not in done and T['basis'][i]!='S+Gaia' and abs(T['new'][i]-z[i])/(1+z[i])>.03]
pl=[-i for i in g.choice(ids,12,False)];pick=ids+pl;g.shuffle(pick);per=24;key=[]
LN=[(1215.7,'La'),(1549,'C4'),(1909,'C3'),(2799,'Mg'),(3728,'O2'),(4862,'Hb'),(5008,'O3'),(6564,'Ha')]
for p in range(0,len(pick),per):
    fig,ax=plt.subplots(8,3,figsize=(25,26));ax=ax.ravel()
    for a in ax:a.set_yticks([])
    for a,i0 in zip(ax,pick[p:p+per]):
        i=abs(i0);s='V' if (i,'V') in have else 'S';d=table(f'spec/{i}_{s}.fits');c={n.upper():n for n in d.dtype.names}
        w=10**d[c['LOGLAM']].astype(float);f=d[c['FLUX']].astype(float);iv=d[c['IVAR']].astype(float);k=17
        sm=np.convolve(f*iv,np.ones(k),'same')/np.maximum(np.convolve(iv,np.ones(k),'same'),1e-9);ok=(w>3700)&(w<10000)
        zn=T['new'][i]
        if i0<0:zn=max((1+zn)*g.choice([.72,.8,1.22,1.35])-1,.08)
        sw=g.random()<.5;A,B=(zn,z[i]) if sw else (z[i],zn);a.plot(w[ok],sm[ok],'k',lw=.8);lo,hi=np.nanpercentile(sm[ok],[.5,99.7]);r=hi-lo;a.set_ylim(lo-.1*r,hi+.35*r);a.set_xlim(3600,10100)
        for zz,q,y in((A,'tab:blue',.97),(B,'tab:red',.87)):
            for l,nm in LN:
                x=l*(1+zz)
                if 3650<x<10000:a.axvline(x,color=q,lw=1,ls='--');a.text(x+15,lo-.1*r+y*1.45*r,nm,color=q,fontsize=12,va='top')
        a.set_title(f'#{len(key)+1}',fontsize=14,loc='left',pad=2);key.append(dict(n=len(key)+1,i=int(i0),new='blue' if sw else 'red',zn=float(zn),zo=float(z[i])))
    fig.tight_layout();fig.savefig(f'more_{p//per+1:02d}.png',dpi=60);plt.close(fig)
json.dump(key,open('key2.json','w'));print(len(ids),'rows',len(key),'panels',p//per+1,'sheets')
