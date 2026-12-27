# low nights inside the calculated windows, against shifted windows of the same stars
import json,sys,numpy as np
from geo import *
T0=57936.375
def nights(d,ming=20):
    A={}
    for f in('zg','zr','zi'):
        T=[];M=[];S=[]
        for v in d.values():
            if v['f']!=f or v['n']<ming: continue
            t=np.array(v['t']);m=np.array(v['m']);md=np.median(m);T.append(t);M.append(m-md);S.append(np.maximum(np.array(v['e']),.008))
        if not T: continue
        T=np.concatenate(T);M=np.concatenate(M);S=np.concatenate(S);j=np.argsort(T);T,M,S=T[j],M[j],S[j]
        n=np.floor(T-.0);u=np.unique(n);R=[]
        for x in u:
            i=n==x;R.append((T[i].mean(),np.median(M[i]),i.sum(),np.min(M[i]),np.median(S[i])))
        R=np.array(R);b=np.array([np.median(R[max(0,k-20):k+21,1]) for k in range(len(R))]);r=R[:,1]-b;s=1.4826*np.median(np.abs(r))+.003
        lo=(r>np.maximum(5*s,.04))&(r>5*R[:,4]/np.sqrt(R[:,2]))&(R[:,3]-b>np.maximum(3*s,.025));A[f]=dict(t=R[:,0],r=r,s=s,lo=lo,n=R[:,2])
    # contradiction by the other filter in the same night
    for f in A:
        for k in np.where(A[f]['lo'])[0]:
            for h in A:
                if h==f: continue
                j=np.abs(A[h]['t']-A[f]['t'][k])<.15
                if j.any() and np.min(A[h]['r'][j])<.35*A[f]['r'][k]: A[f]['lo'][k]=False
    return A
def allpts(A):
    t=np.concatenate([a['t'] for a in A.values()]);l=np.concatenate([a['lo'] for a in A.values()]);r=np.concatenate([a['r'] for a in A.values()]);f=np.concatenate([[k]*len(a['t']) for k,a in A.items()]);j=np.argsort(t);return t[j],l[j],r[j],f[j]
def inw(t,P,tc,s0,sP,dur):
    n=np.round((t-tc)/P);w=2*np.sqrt(s0**2+(n*sP)**2)+dur/2+.3;return (np.abs(t-tc-n*P)<w),t-tc-n*P,n
if __name__=='__main__':
    o=load();g=geom(o);ix={i:k for k,i in enumerate(o['id'])};L=json.load(open(sys.argv[1]));S=[];import os
    for i in L:
        if not os.path.exists(f'lc/{i}.json'): continue
        d=json.load(open(f'lc/{i}.json'))
        if not d: continue
        A=nights(d)
        if not A: continue
        t,l,r,f=allpts(A)
        if len(t)<100: continue
        k=ix[i];P=o['period'][k];w=[inw(t,P,T0+g[f't{j}'][k],g['st'][k],o['period_error'][k],g[f'd{j}'][k]) for j in(1,2)];W=w[0][0]|w[1][0]
        sh=[]
        for x in np.linspace(.06,.94,45):
            q=[inw(t,P,T0+g[f't{j}'][k]+x*P,g['st'][k],o['period_error'][k],g[f'd{j}'][k])[0] for j in(1,2)];Q=(q[0]|q[1])&~W;sh.append(((Q&l).sum(),Q.sum()))
        sh=np.array(sh);S.append(dict(id=i,P=P,p=max(g['p1'][k],g['p2'][k]),nt=len(t),nl=int(l.sum()),inw=int(W.sum()),low=int((W&l).sum()),sh=sh.sum(0).tolist(),sh1=[int(x) for x in sh[:,0]],shn=[int(x) for x in sh[:,1]],ev=[(round(float(a),2),str(b),round(float(c),3),round(float(d1),2),round(float(d2),2)) for a,b,c,d1,d2 in zip(t[l],f[l],r[l],w[0][1][l],w[1][1][l])] if l.sum()<60 else []))
    json.dump(S,open(sys.argv[1].replace('pick','ana'),'w'))
    print(len(S),'stars with light curves')
    for cut,nm in((1e9,'all'),(.02,'under 2% low nights'),(.01,'under 1%')):
        U=[s for s in S if s['nl']<=cut*s['nt']];a=sum(s['low'] for s in U);b=sum(s['inw'] for s in U);c=sum(s['sh'][0] for s in U);d=sum(s['sh'][1] for s in U);print(nm,len(U),'stars: inside',a,'of',b,f'= {a/max(1,b):.4f}','shifted',c,'of',d,f'= {c/max(1,d):.5f}','expected by chance',round(b*c/max(1,d),1),'stars with a low night inside',sum(s['low']>0 for s in U))
