# exact period and next dates of the new repeating stars (E4, E5): ZTF exposures + ZTF alerts of missing light + TESS centres + Gaia. fit = final.py's run()
import json,sys,os,time,numpy as np
import final,fitx
from final import *
from e5_an import light
from e4_q1 import good
A=json.load(open('e4/al.json'));R5=json.load(open('e5/res.json'))['R'];z0=np.load('orb.npz')
TS={4605162414082930944:[(74,60332.125,.004,.498)],1349593696384699904:[(79,60459.578,.03,.71)]}
def trapc(i,s,t0,L):
    """middle, full length, depth of the dip in the 2 h means"""
    z=np.load(f'e5/{i}_{s}.npz');t,F=z['t'],z['F'].astype(float);r,sd=light(t,F,(0,0));w=np.abs(t-t0)<max(1.5*L,1.);x,y=t[w],r[w];best=None;sub=np.linspace(-1/24,1/24,5)
    for D in np.exp(np.linspace(np.log(max(.4*L,.2)),np.log(2.5*L),28)):
        for q in(0,.2,.4,.6,.8):
            for T in np.arange(t0-.5*L-.1,t0+.5*L+.1,.01):
                f=fitx.shape((x[:,None]-T+sub[None]),D,q).mean(1);B=np.stack([np.ones(len(x)),-f],1);c=np.linalg.lstsq(B,y,rcond=None)[0];e=((y-B@c)**2).sum()
                if best is None or e<best[0]: best=(e,T,D,q,c[1])
    e,T,D,q,h=best;n=len(x);s2=max(e/(n-5),sd**2);ing=D*(1-q)/2;return T,max(.005,np.sqrt(s2)/h*ing/np.sqrt(max(2,ing*24))*1.5),D,q
J=[(4605162414082930944,1),(180631313562035840,1),(1349593696384699904,2),(2051159252524205312,2),(527837878522460160,1),(4188121776841496704,2),(1994228327145665280,2),(1089815794942005376,1),(3559883269628596736,2),(542705509111001344,1),(1704665205455062400,2),(4314937317737007872,2),(1643654267301464320,1)]
o=load();g=geom(o);ix={int(i):k for k,i in enumerate(o['id'])};ana={}
for s in json.load(open('ana_all.json')): ana.setdefault(s['id'],s)
fa={s['id']:s for s in json.load(open('e4/fin_all.json'))};q1={s['id']:s for s in json.load(open('e4/q1.json'))}
ex0=fitx.expo;cur=[None]
def expo2(d):
    X=ex0(d);i=cur[0];al=good(A.get(str(i),[]));nt=set(np.floor(X[:,0]-.1).astype(int));Y=[(t+.0008,dm,.05+.12*dm,f-1) for t,f,dm in al if int(np.floor(t-.1)) not in nt]
    return np.concatenate([X,np.array(Y)]) if Y else X
final.expo=expo2
if __name__=='__main__':
    only=[int(a) for a in sys.argv[1:]];out=json.load(open('e4/final.json')) if os.path.exists('e4/final.json') else {}
    for i,j in J:
        if only and i not in only: continue
        if f'{i}_{j}' in out and not only: continue
        cur[0]=i;k=ix[i];P0=o['period'][k];L=max(g[f'd{j}'][k],.3);C=[(T,e,D,.1,s) for s,T,e,D in TS.get(i,[])]
        for x in sorted({(x['s'],round(x['at'],1)):x for x in R5 if x['id']==i and x['kind']==j if x.get('snr',0)>20}.values(),key=lambda x:x['s']) if any('kind' in x for x in R5) else [x for x in R5 if x['id']==i and x.get('snr',0)>20]:
            T,e,D,q=trapc(i,x['s'],x['at'],L);C.append((T,e,D,x['depT'],x['s']));print('   TESS',i,x['s'],'T %.3f+-%.3f D %.2f q %.1f'%(T,e,D,q))
        K=None
        if i in fa and fa[i]['K'][j-1]: K=fa[i]['K'][j-1]
        elif i in q1 and q1[i]['K'][j-1]: K=q1[i]['K'][j-1]
        if K is None:
            te=next(x for x in json.load(open('e5/plan.json')) if x['id']==i and x['kind']==j)['te'];n0=np.round((te-T0-g[f't{j}'][k])/P0);K=dict(T=te,P=P0,n0=n0,eP=o['period_error'][k],orb=1)
        t=time.time();S,dd,Y=run(i,j,K['T'],K['P'],K['n0'],K['eP'],C);p=lambda a:np.percentile(a,[15.9,50,84.1]);r=dict(id=i,j=j,orbZ=K['orb'],nT=len(C),C=[[float(y) for y in c] for c in C],T=p(S[:,0]).tolist(),P=p(S[:,1]).tolist(),D=p(np.exp(S[:,2])).tolist(),q=p(S[:,3]).tolist(),dep=np.median(dd,0).tolist(),next=nxt(S,61402,62136));out[f'{i}_{j}']=r;np.save(f'e4/smp_{i}_{j}.npy',S[::5]);json.dump(out,open('e4/final.json','w'))
        dk=[(round(a[0],2),'gri'[int(a[3])],round(a[1],2),round((a[0]-r['T'][1]+r['P'][1]/2)%r['P'][1]-r['P'][1]/2,2)) for a in Y if a[1]>5*a[2] and a[1]>.04]
        print(i,j,'P %.4f(%.4f)'%(r['P'][1],(r['P'][2]-r['P'][0])/2),'len %.2f'%r['D'][1],'dep',np.round(r['dep'],2).tolist(),'TESS',len(C),'next',[(x[3],round((x[4]-x[2])/2,3)) for x in r['next'][:3]],'dark',dk[:14],round(time.time()-t),'s',flush=True)
