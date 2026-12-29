# is "bigger ring = darker" built in? made-up galaxies with one constant dark share, same rings, brightness errors as large as needed to give the real scatter
import json,math,numpy as np; from scipy.special import gammainc; from scipy.stats import spearmanr; from dark_c import Dc
O=json.load(open('spx/dark3.json')); ME=np.array([o['ME'] for o in O]); LH=np.array([o['LH'] for o in O]); z=np.array([o['zl'] for o in O]); Rk=np.array([o['Rk'] for o in O]); a=np.where(z<.5,10**.60,10**.42); rng=np.random.default_rng(3)
def f(M): Re=a*(M/5e10)**.75; return Rk/Re,1-M*gammainc(8,7.669*(Rk/Re)**.25)/ME
def solve(sh):       # starlight mass that gives dark share sh inside the ring
    lo=np.full(len(ME),1e8); hi=np.full(len(ME),1e14)
    for _ in range(80): m=np.sqrt(lo*hi); g=f(m)[1]>sh; lo=np.where(g,m,lo); hi=np.where(g,hi,m)
    return m
for ml in (.75,1.25):
    x,y=f(LH*ml); r0=spearmanr(x,y)[0]; M=solve(np.median(y)); best=None
    for s in (.05,.08,.1,.12,.15,.18,.2,.25):
        W=[np.std(np.log10(1-np.clip(f(M*10**rng.normal(0,s,len(M)))[1],-9,.99))) for _ in range(200)]; d=abs(np.mean(W)-np.std(np.log10(1-y)))
        if best is None or d<best[0]: best=(d,s)
    s=best[1]; R=[]; S=[]
    for _ in range(4000): X,Y=f(M*10**rng.normal(0,s,len(M))); R.append(spearmanr(X,Y)[0]); q=np.argsort(X); h=len(q)//3; S.append(np.median(Y[q[-h:]])-np.median(Y[q[:h]]))
    q=np.argsort(x); h=len(q)//3; print('M/L %.2f real correlation %.2f, step small to big %.2f | constant dark share, brightness error %.2f dex: correlation %.2f +- %.2f, step %.2f +- %.2f; as strong as real %d of 4000'%(ml,r0,np.median(y[q[-h:]])-np.median(y[q[:h]]),s,np.mean(R),np.std(R),np.mean(S),np.std(S),(np.array(R)>=r0).sum()))
print('ring radius kpc',np.percentile(Rk,[0,16,50,84,100]).round(1),'ring/size',np.percentile(f(LH*.75)[0],[0,16,50,84,100]).round(2),'ME',np.percentile(np.log10(ME),[0,50,100]).round(2))
print('--- clean axis: ring radius in kpc (no brightness in it)')
for ml in (.75,1.25):
    x,y=f(LH*ml); r=spearmanr(Rk,y); M=solve(np.median(y)); R=[spearmanr(Rk,f(M*10**rng.normal(0,.25,len(M)))[1])[0] for _ in range(4000)]; q=np.argsort(Rk); h=len(q)//3
    print('M/L %.2f: correlation %.2f p %.3f | constant share gives %.2f +- %.2f, as strong %d of 4000 | small rings %.2f, big rings %.2f'%(ml,r[0],r[1],np.mean(R),np.std(R),(np.array(R)>=r[0]).sum(),np.median(y[q[:h]]),np.median(y[q[-h:]])))
    for nm in ('control','new'): k=np.array([o['kind']==nm for o in O]); print('    ',nm,'%.2f p %.3f'%spearmanr(Rk[k],y[k]))
