# race.py cal|run i n
import os,sys
for v in('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[v]='1'
import json,random,numpy as np; os.chdir('../lens'); sys.path.insert(0,'.'); from zq import *
m,i,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=json.load(open('../zaudit/'+{'cal':'list.json','run':'list.json','r':'listr.json','b2':'list2.json'}[m])); B=[j for j in L if j['set']=='B']; out=[]
def gains(k):
    x,f,e,r,b=load(k); c,s=clean(x,f,e,r); x,f,e,r=x[c],f[c],e[c]*s,r[c]; Z,C,c0=scan(x,f,e,r); sc=max(1,C.min()/(len(x)-20)); return x,f,e,r,Z,(c0-C)/sc,sc,c0
def best(g,z0,w):
    x,f,e,r,Z,D,sc,c0=g; u=np.log1p(z0); ZG=np.exp(np.linspace(u-w,u+w,int(round(w/.00125))*2+1))-1; _,C,c0=scan(x,f,e,r,ZG); q=((c0-C)/sc); return float(q.max()),float(ZG[q.argmax()])
for j in [j for j in L if j['set']=={'cal':'A','run':'B','r':'R','b2':'B2'}[m]][i::n]:
    if not os.path.exists(f"spx/{j['id']}.json"): continue
    try: g=gains(j['id'])
    except Exception as ex: print(j['id'],type(ex).__name__); continue
    if len(g[0])<100: continue
    p,zp=best(g,j['z'],.03)
    if m=='cal':
        rnd=random.Random(j['id']); alt=[a['zq'] for a in rnd.sample(B,60) if abs(np.log((1+a['zq'])/(1+j['z'])))>.15][:10]; out.append(dict(id=j['id'],G=j['G'],p=p,alt=[(a,)+best(g,a,.03) for a in alt]))
    else: a,za=best(g,j['zq'],.03); out.append(dict(id=j['id'],G=j['G'],zp=j['z'],zq=j['zq'],p=p,zpb=zp,a=a,za=za,W=a-p))
json.dump(out,open(f'../zaudit/race_{m}_{i}.json','w'))
