# picture per dust-glow hit: ZTF extra light (10-day means, each series against its own quiet level) over NEOWISE extra light; line = start of the infrared flare (Flaires)
import json,sys,numpy as np; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
O=json.load(open('irvet.json')); N=json.load(open('ir/neo.json')) if __import__('os').path.exists('ir/neo.json') else {}; yr=lambda t:2018+(np.asarray(t)-58119)/365.25
def ztf(n,step=10,quiet=None):
    # quiet level: median of the lowest two seasons-of-data (per series), so a long flare does not lift it
    j=json.load(open('ir/lc/'+n+'.json')); B={}
    for o,v in j.items():
        if not isinstance(v,dict): continue
        f=v['meta']['filter']; p=np.array([(x['mjd'],10**(-.4*(x['mag']-23.9)),x['magerr']) for x in v['lc'] if x.get('catflags',0)==0]).reshape(-1,3)
        if len(p)<20: continue
        y=np.floor((p[:,0]-58331)/365.25); S=[np.median(p[y==s,1]) for s in np.unique(y) if (y==s).sum()>=4]
        if quiet is not None:
            q=quiet(p[:,0]); b=np.median(p[q,1]) if q.sum()>5 else np.median(p[:,1])
        else: b=np.median(sorted(S)[:3]) if len(S)>=4 else np.median(p[:,1])
        e=1.0857**-1*p[:,2]*p[:,1]; B.setdefault(f[1],[]).append(np.c_[p[:,0],p[:,1]-b,e,np.full(len(p),b)])
    R={}
    for f,L in B.items():
        a=np.concatenate(L); a=a[np.argsort(a[:,0])]; k=np.floor(a[:,0]/step); out=[]
        for q in np.unique(k):
            w=a[k==q]; m=np.median(w[:,1]); out.append((w[:,0].mean(),m,max(1.25*1.48*np.median(abs(w[:,1]-m)),np.median(w[:,2]))/np.sqrt(len(w)),len(w)))
        R[f]=(np.array(out),float(np.median(a[:,3])))
    return R
if __name__=='__main__':
    K=[o for o in O if (not o['tns'])==(sys.argv[1]=='new')]; K.sort(key=lambda o:-o['st']); per=9
    for pg in range(0,len(K),per):
        fig,ax=plt.subplots(6,3,figsize=(17,17),gridspec_kw=dict(height_ratios=[1.5,1]*3,hspace=.28,wspace=.13,left=.04,right=.99,top=.98,bottom=.03))
        for a in ax.flat: a.axis('off')
        for i,o in enumerate(K[pg:pg+per]):
            n=o['n'].split()[-1]; r,c=divmod(i,3); A,B=ax[2*r,c],ax[2*r+1,c]; A.axis('on'); B.axis('on')
            try: Z=ztf(n,20)
            except FileNotFoundError: continue
            for f,col in(('g','tab:green'),('r','tab:red'),('i','tab:orange')):
                if f in Z: d=Z[f][0]; d=d[(d[:,3]>2)]; A.errorbar(yr(d[:,0]),d[:,1],d[:,2],fmt='o',ms=3,lw=.6,c=col)
            v=[z[0][:,1] for f,z in Z.items() if f in 'gr' and len(z[0])]
            if v: v=np.concatenate(v); A.set_ylim(np.percentile(v,2)-8,max(np.percentile(v,99.3)*1.15,10))
            A.axhline(0,c='k',lw=.5); A.set_xlim(2014,2026); A.axvline(o['ir'],c='b',ls=':'); B.axvline(o['ir'],c='b',ls=':'); A.set_title(f"{pg+i} {o['n'][:24]} z{o['z'][:6]} W12 {o['w12']} str {o['st']:.0f} {o['mq']}{o['sdss'][:9]} base "+' '.join(f'{f}{z[1]:.0f}' for f,z in Z.items()),fontsize=9)
            w=N.get(n) or []
            for j,col in((3,'tab:blue'),(5,'tab:purple')):
                q=[(x[0],x[j],x[j+1]) for x in w if x[j]]
                if q: q=np.array(q); b=np.median(q[q[:,0]<57900,1]) if (q[:,0]<57900).any() else q[0,1]; B.errorbar(yr(q[:,0]),q[:,1]-b,q[:,2],fmt='o-',ms=3,lw=.6,c=col)
            B.axhline(0,c='k',lw=.5); B.set_xlim(2014,2026)
        fig.savefig(f'ir/{sys.argv[1]}_{pg//per}.png',dpi=62); plt.close(fig)
    print(len(K))
