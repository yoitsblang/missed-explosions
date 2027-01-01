import os;os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,sys,json
from mfits import table
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
M=dict(np.load('mq.npz'));T=dict(np.load('settled.npz'));z=M['z']
have={(int(f.split('_')[0]),f.split('_')[1][0]) for f in os.listdir('spec') if os.path.getsize('spec/'+f)>5000}
ids=sorted({a for a,_ in have});g=np.random.default_rng(11);use=T['use'];rej=T['rej']
over=[i for i in ids if use[i] and M['ref'][i] in('DR16QN','DR16','DESEDR','DR16Q','DR14Q','DR18Q','DESVI')]
rest=[i for i in ids if use[i] and i not in set(over)];pick=over+list(g.choice(rest,min(50,len(rest)),False))+[i for i in ids if rej[i]]
# plants: same spectra list, but the "new" value replaced by a wrong one, so agreement with the new value cannot be a habit
plant=set(g.choice(rest,12,False).tolist());pick+=[-i for i in plant];g.shuffle(pick)
LN=[(1215.7,'Lya'),(1549,'CIV'),(1909,'CIII]'),(2799,'MgII'),(3728,'OII'),(4862,'Hb'),(5008,'OIII'),(6564,'Ha')]
key=[];per=8
for p in range(0,len(pick),per):
    fig,ax=plt.subplots(4,2,figsize=(22,19));ax=ax.ravel()
    for a,i0 in zip(ax,pick[p:p+per]):
        i=abs(i0);s='V' if (i,'V') in have else 'S';d=table(f'spec/{i}_{s}.fits')
        w=10**d['LOGLAM' if 'LOGLAM' in d.dtype.names else 'loglam'].astype(float);f=d['FLUX' if 'FLUX' in d.dtype.names else 'flux'].astype(float);iv=d['IVAR' if 'IVAR' in d.dtype.names else 'ivar'].astype(float)
        k=15;sm=np.convolve(f*iv,np.ones(k),'same')/np.maximum(np.convolve(iv,np.ones(k),'same'),1e-9);ok=(w>3700)&(w<10100)
        zn=T['new'][i] if np.isfinite(T['new'][i]) else np.load('two.npz')['best'][i]
        if i0<0:zn=(1+zn)*g.choice([.72,.8,1.22,1.35])-1;zn=max(zn,.08);zo=z[i]
        else:zo=z[i]
        sw=g.random()<.5;A,B=(zn,zo) if sw else (zo,zn);a.plot(w[ok],sm[ok],'k',lw=.7);lo,hi=np.nanpercentile(sm[ok],[.5,99.7]);r=hi-lo;a.set_ylim(lo-.1*r,hi+.35*r);a.set_xlim(3600,10200)
        for zz,c,y in((A,'tab:blue',.97),(B,'tab:red',.89)):
            for l,nm in LN:
                x=l*(1+zz)
                if 3650<x<10100:a.axvline(x,color=c,lw=.8,ls='--');a.text(x+15,lo-.1*r+y*1.45*r,nm,color=c,fontsize=10,va='top')
        a.set_title(f'#{len(key)+1}',fontsize=13,loc='left');key.append(dict(n=len(key)+1,i=int(i0),new='blue' if sw else 'red',zn=float(zn),zo=float(zo)))
    fig.tight_layout();fig.savefig(f'sheet_{p//per+1:02d}.png',dpi=62);plt.close(fig)
json.dump(key,open('key.json','w'));print('cases',len(key),'overrides',len(over),'sheets',p//per+1)
