# every band in the forest (rest 930-1190 A) of all pairs: explained by a wind slower than 0.24c, or not?
from cand import *; import json
h=np.load('hits4.npz'); H=h['H']; busy=busyset(); I,Q,E_,U,B=sets(); C=np.load('cal.npz')['C']; g=np.where(S[I,4]<55000,0,1); pos={int(i):n for n,i in enumerate(I)}; by={}
for t in H:
    if 930<=t[10]<=1190: by.setdefault(int(t[0]),[]).append(t)
O=[];ex={};side=0;tot=0;nociv=0
for i,L in by.items():
    n=pos[i]; q,e,u,m,lam=prep(i,Q[n],E_[n],U[n],C[g[n]]); X,G,T,SG=box(q,e,u,m,lam)
    for t in L:
        tot+=1; k=int(t[5]); a=int(t[6]); w=WD[k]; sg=np.sign(t[7]); A=np.average(q[a:a+w][u[a:a+w]],weights=1/(e[a:a+w][u[a:a+w]]**2+.0009))
        if A*sg<.4*abs(t[7]): side+=1; continue          # not a change of its own, only the shoulder of a neighbor
        best=(0,'',0,0); miss=False
        for x in range(1,len(LV)):
            r=t[10]/LV[x]; b=beta(r)
            if r>1.01 or b>.24: continue
            o=a+w//2+int(round((np.log(LN['CIV'])-np.log(LV[x]))/db))      # the bin where C IV must have changed
            for kk in range(4):
                ww=WD[kk]; s=SG[kk][0]
                for j in range(o-ww//2-2,o-ww//2+3):
                    if 0<=j<M and np.isfinite(X[kk,j]) and np.isfinite(s[j]) and X[kk,j]*sg>.03 and X[kk,j]*sg/s[j]>best[0]: best=(X[kk,j]*sg/s[j],NAM[x],b,X[kk,j])
            seg=u[max(o-6,0):o+7]; miss|=(~seg).sum()>4 and NAM[x] in ("NV","Lya","OVI")
        if best[0]>=3: ex[best[1]]=ex.get(best[1],0)+1; continue
        if miss: nociv+=1; continue
        O.append(dict(i=i,quiet=i not in busy,z=round(float(t[1]),3),bal=float(t[2]),sn=round(float(t[3]),1),w=int(w),lam=round(float(t[10]),1),x=round(float(t[7]),2),A=round(float(A),2),s=round(float(t[9]),1),b=round(float(beta(t[10]/LN['CIV'])),3),slow=[best[1],round(float(best[0]),1)]))
print('bands',tot,'shoulders',side,'explained by a slower wind',sum(ex.values()),ex,'C IV place without data',nociv,'unexplained',len(O),'in quiet',sum(o['quiet'] for o in O)); json.dump(O,open('unexpl.json','w'))
for o in sorted(O,key=lambda o:-abs(o['s'])): print(o['i'],'quiet' if o['quiet'] else 'BUSY',o['z'],'bal',o['bal'],'sn',o['sn'],'w',o['w'],'at',o['lam'],o['x'],o['A'],o['s'],'-> C IV',o['b'],'slow',o['slow'])
