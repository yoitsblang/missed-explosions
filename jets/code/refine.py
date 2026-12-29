import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,numpy as np; from second import load; from tmpl import norm; from mgtest import FAR,W
a=json.load(open('cand_sv.json')); T=json.load(open('mgtest.json')); Z={}
for n,zf,zt,F,N in T:
    f,w=load(f"sdssv/fits/{a[n]['sid']}.fits"); g,wn,_=norm(f,w); dep=-g; best=None
    L=[l for m,l in FAR if m in F and F[m][0]/F[m][1]>=3]
    if len(L)<2: Z[n]=(zf,None,0); continue
    zz=zf+np.arange(-.004,.004,.00005); S=[]
    for z in zz:
        num=den=0
        for l in L:
            i=np.where(abs(W-l*(1+z))<9)[0]; p=np.exp(-.5*((W[i]-l*(1+z))/1.6)**2); num+=(dep[i]*wn[i]*p).sum(); den+=(wn[i]*p*p).sum()
        S.append(num/np.sqrt(den))
    k=int(np.argmax(S)); Z[n]=(zf,round(float(zz[k]),5),round(float(S[k]),1))
d=[(1+v[1])/(1+v[0])-1 for v in Z.values() if v[1]]; print(Z); print('median shift km/s',np.median(d)*299792,'scatter',np.std(d)*299792); json.dump(Z,open('refined.json','w'))
