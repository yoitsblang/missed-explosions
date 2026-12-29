# blind sheets: true candidates and false-pattern candidates mixed, no names, no redshift. sheet.py -> sh2/e01.png ..., key2.json (not to be opened before the reading is frozen)
import json,sys,numpy as np,os,hashlib; from search import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def panel(a,f,w,z,tm,el,al,tag):
    w=np.where(MASK,0,w); r,iv,c=norm(f,w); m=iv>0; y=np.where(m,np.clip(r,-1.5,4),0); ys=smooth(y,iv,5.); rest=lam/(1+z); lo,hi=np.percentile(ys[m],[.3,99.7]); pad=.25*(hi-lo); a.plot(rest[m],ys[m],lw=.6,c='#222')
    i=(LR>np.log(3300)); t=gaussian_filter1d(tm,5); X0=np.exp(LR); q=(X0>rest[m].min())&(X0<rest[m].max())&i
    if q.any():      # star pattern scaled to fit
        R=np.interp(LR,X-np.log1p(z),r*m,0,0); V=np.interp(LR,X-np.log1p(z),iv,0,0)*i; k=(R*V*tm).sum()/max((V*tm*tm).sum(),1e-9); a.plot(X0[q],(k*t)[q]-.55*(hi-lo),lw=.8,c='#d62728')
    for nm,l,_ in el:
        if rest[m].min()<l<rest[m].max(): a.axvline(l,c='#1a9641',lw=.5,ls=':'); a.text(l,hi+pad,nm,fontsize=6,color='#1a9641',ha='center',va='top',rotation=90)
    for nm,l,_ in al:
        if rest[m].min()<l<rest[m].max(): a.axvline(l,c='#6a4ce2',lw=.5,ls=':'); a.text(l,hi+pad,nm,fontsize=5,color='#6a4ce2',ha='center',va='top',rotation=90)
    a.set_ylim(lo-pad-.55*(hi-lo),hi+pad); a.set_xlim(max(2250,rest[m].min()),min(7000,rest[m].max())); a.set_title(tag,fontsize=9,loc='left',pad=1); a.tick_params(labelsize=6)
if __name__=='__main__':
    O=json.load(open('cand.json')); S=np.load('sp.npz'); D_={str(i):k for k,i in enumerate(S['I'])}; F,V=S['F'],S['V']; rng=np.random.default_rng(29); J=[]
    weak=lambda o:o['S']<11 and not(o['E']>=12 and o['nE']>=3)
    T=[(i,o) for i,o in O.items() if o['typ']]; U=[(i,o,None) for i,o in T if weak(o) and not o['known']>0]; KN=[(i,o,None) for i,o in T if weak(o) and o['known']>0]; J=U+[KN[k] for k in rng.choice(len(KN),40,replace=False)]
    FA=[(i,q) for i,o in O.items() for q in o['false'] if q['typ']]; J+=[(i,q,q) for i,q in FA]; rng.shuffle(J); print('sure without the eye',len(T)-sum(weak(o) for _,o in T),'to look at',len(J),'of them false',len(FA)); os.makedirs('sh2',exist_ok=True); key=[]
    for s in range(0,len(J),12):
        fig,ax=plt.subplots(6,2,figsize=(22,17))
        for k,(a,(i,o,fl)) in enumerate(zip(ax.T.ravel(),J[s:s+12])):
            tm=T0 if fl is None else T0[::-1]; el=EL if fl is None else [(n,l,w) for (n,_,w),l in zip(EL,o['el'])]; al=AL if fl is None else [(n,l,w) for (n,_,w),l in zip(AL,o['al'])]; panel(a,F[D_[i]].astype(float),V[D_[i]].astype(float),o['z'],tm,el,al,str(s+k+1)); key.append(dict(k=s+k+1,i=i,false=fl is not None,z=o['z']))
        plt.tight_layout(h_pad=.3,w_pad=.5); plt.savefig(f'sh2/e{s//12+1:02d}.png',dpi=72); plt.close(fig)
    json.dump(key,open('key2.json','w'))
