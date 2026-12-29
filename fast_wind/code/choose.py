# picks the items of the blind reading and draws the sheets. choose.py  -> blind.json (key, not to be opened), sheets b_XX.png
import json; from cand import *; from sheet import draw; from multiprocessing import Pool
T,CX,busy=load(); isq=lambda i:int(i) not in busy; L=[]
def one(rows,top=1):          # strongest per quasar and speed
    out={}
    for t in sorted(rows,key=lambda t:-t[4]):
        k=int(t[0]); 
        if all(abs(t[10]-u[10])>.02 for u in out.get(k,[])): out.setdefault(k,[]).append(t)
    return [t for v in out.values() for t in v]
P=('NV','SiIV','GAP')
def item(kind,i,p,k,a,d,score,b,sh=0,**kw): return dict(kind=kind,i=int(i),p=int(p),k=int(k),a=int(a),d=int(d),score=round(float(score),2),b=round(float(b),4),q=isq(i),sh=int(sh),**kw)
R=one(T[(T[:,11]==0)&(T[:,10]>=.1)&(T[:,10]<.2)]); R=[t for t in R if t[4]>=(5 if isq(t[0]) else 7)]
R2=[]
for t in R+R2: L.append(item('real',t[0],t[11],t[5],t[6],SH[P[int(t[11])]],t[4],t[10]))
nr=len(L); c=[t for t in CX if t[9]==0 and .1<=t[8]<.2 and t[2]>=(5 if isq(t[0]) else 7)]; rng.shuffle(c)
for t in c[:max(nr//4,40)]: L.append(item('control',t[0],t[9],t[3],t[4],t[1],t[2],t[8]))
I,Q,E_,U,B=sets(); C=np.load('cal.npz')['C']; g=np.where(S[I,4]<55000,0,1); pos={int(i):n for n,i in enumerate(I)}
qi=[int(i) for i in I if isq(i)]; cnt=0
while cnt<30:
    i=int(rng.choice(qi)); z=DD['Z'][i]; b=rng.uniform(.1,.2) ; r=np.sqrt((1-b)/(1+b)); k=int(rng.integers(3)); n=WD[k]
    if LN['NV']*r*(1+z)<3850: continue
    c0=int(round((np.log(LN['CIV']*r*(1+z))-L0)/db-.5)); dep=float(rng.choice([.12,.18,.25,.35])); sg=int(rng.choice([-1,1])); L.append(item('fake',i,0,k,c0-n//2,SH['NV'],0,b,dep=dep*sg,c0=c0)); cnt+=1
perm=rng.permutation(len(L)); L=[L[j] for j in perm]
for n,it in enumerate(L): it['n']=n+1
json.dump(L,open('blind.json','w')); print('items',len(L),'sheets',(len(L)+35)//36)
def get(it):
    n=pos[it['i']]; q,e,u,m,lam=prep(it['i'],Q[n],E_[n],U[n],C[g[n]])
    if it['kind']=='fake':
        x=np.arange(M); w=WD[it['k']]
        for c0,dd in ((it['c0'],it['dep']),(it['c0']+SH['NV'],it['dep']*1.3)): q=q+np.log(1+dd/(1+np.exp((abs(x-c0)-w/2)/.8)))
    return q,e,u,lam
if __name__=='__main__':
    for f in glob.glob('b_*.png'): os.remove(f)
    for s in range(0,len(L),36): draw(L[s:s+36],get,f'b_{s//36+1:02d}.png')
