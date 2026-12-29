# whole sky. full.py twins | scr <n> <seed> | real
import numpy as np,sys,time,os; from twin import *; from line import *; set_num_threads(3)
def load(): return {k:v for k,v in np.load('full_twins.npz').items()}
if sys.argv[1]=='twins':
    O=[]; t0=time.time(); area=0
    for i in range(768):
        f=f'pairs/{i:04d}.npz'
        if not os.path.exists(f): print('missing',i); continue
        z=np.load(f); u=z['cu']; n=z['cc']; dec=u%10000/10-90+.05; area+=(np.cos(np.radians(dec))*.01*np.minimum(1,n/np.median(n))).sum() if len(n) else 0
        D=rd([i]); 
        if not len(D['ra']): continue
        q,r=chi(D); k=(r['m']<25.2)&(q[:4].sum(0)<6)&(q[4:].sum(0)<9); O.append(dict(ra=D['ra'][k],dec=D['dec'][k],s=D['s'][k].astype('f8'),pa=D['pa'][k].astype('f8'),m=r['m'][k],part=D['part'][k]))
    T={k:np.concatenate([o[k] for o in O]) for k in O[0]}; n=len(T['ra']); c=clean(T['ra'],T['dec'],T['s']); T={k:v[c] for k,v in T.items()}; np.savez('full_twins.npz',**T); print('area',round(area,1),'twins',n,'after cleaning',c.sum(),round(time.time()-t0),'s')
if sys.argv[1]=='scr':
    T=load(); rng=np.random.default_rng(int(sys.argv[3])); t0=time.time(); n=int(sys.argv[2])
    for c,(lo,hi) in enumerate(CL):
        j=(T['s']>=lo)&(T['s']<hi); ra,de,pa=T['ra'][j],T['dec'][j],T['pa'][j]; S=[]
        for _ in range(n): S.append(search(ra,de,rng.permutation(pa))[:,:,0].max(0))
        np.save(f'fscr{c}_{sys.argv[3]}.npy',np.array(S)); print(c,j.sum(),n,round(time.time()-t0),flush=True)
if sys.argv[1]=='real':
    import glob; T=load(); np.set_printoptions(linewidth=250,suppress=True); B=np.euler_gamma; F=[]
    for c,(lo,hi) in enumerate(CL):
        S=np.concatenate([np.load(f) for f in glob.glob(f'fscr{c}_*.npy')]); b=S.std(0)*np.sqrt(6)/np.pi; mu=S.mean(0)-B*b; th=mu+b*np.log(64000); j=np.nonzero((T['s']>=lo)&(T['s']<hi))[0]; u=search(T['ra'][j],T['dec'][j],T['pa'][j]); R=u[:,:,0].max(0); np.savez(f'freal{c}.npz',u=u,j=j,th=th,S=S)
        print('class',c,(lo,hi),len(j),'scrambled skies',len(S)); print(' real'); print(R.reshape(4,4).round(1)); print(' limit'); print(th.reshape(4,4).round(1)); print(' highest scrambled'); print(S.max(0).reshape(4,4).round(1)); print(' share of scrambled >= real'); print((S>=R).mean(0).reshape(4,4).round(2)); 
        for h in range(16):
            for i in np.nonzero(u[:,h,0]>th[h])[0]: F.append((round(u[i,h,0]-th[h],2),c,h,j[i],T['ra'][j[i]].round(4),T['dec'][j[i]].round(4),u[i,h].round(2)))
    print('ABOVE THE LIMIT:',len(F)); [print(f) for f in sorted(F,key=lambda f:-f[0])[:40]]
