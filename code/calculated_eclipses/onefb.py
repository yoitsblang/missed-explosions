# same as onefa, but the TESS depth must also fit the ZTF depth (factor .5 to 2) and the dip must be clean (depth over 6 rms)
import json,os,numpy as np
from ana import *; from tess import *; from tcen import cen
o=load();g=geom(o);ix={i:k for k,i in enumerate(o['id'])};R=json.load(open('one.json'));A=[];B=[]
def ok(c,dz,lv): 
    if not c or min(c['cover'])<=.4 or not .01<c['dep']<1 or c['dep']<=4*c['rms']: return False
    if lv>=1 and not .5<c['dep']/dz<2: return False
    return lv<2 or c['dep']>6*c['rms']
for i,r in R.items():
    k=ix[int(i)]
    for h in r['H']:
        if h[0]=='ERR' or not os.path.exists(f'tc/{i}_{h[0]}.npz'): continue
        dz=np.median([1-10**(-.4*e[2]) for e in r['E'] if e[1]==h[4]]);z=np.load(f'tc/{i}_{h[0]}.npz');t,f,_=lcurve(z['t'],z['F'],z['q']);du=max(g[f'd{h[4]}'][k],.2);w=max(.6,2.5*h[3]);A.append((i,h,[ok(h[5],dz,l) for l in(0,1,2)],dz));real=h[5]['T'] if ok(h[5],dz,0) else None
        for x in(-9,-7.5,-6,-4.5,-3,3,4.5,6,7.5,9):
            T=h[2]+x*max(1,(w+du)/2.5)
            if T<t[0]+1 or T>t[-1]-1 or (real and abs(T-real)<w+1.5*du): continue
            c=cen(t,f,T,w,du)
            if c: B.append((i,h[0],round(T,1),[ok(c,dz,l) for l in(0,1,2)],round(c['dep'],3)))
for l in(0,1,2): a=sum(x[2][l] for x in A);b=sum(x[3][l] for x in B);print('level',l,'right time',a,'of',len(A),'| wrong times',b,'of',len(B),'-> expected by luck',round(b/len(B)*len(A),1))
S={}
for i,h,q,dz in A:
    if q[2]: S.setdefault(i,[]).append((h[0],round(h[5]['T'],2),h[4],round(h[5]['dep'],3),round(float(dz),3)))
json.dump(S,open('onegood.json','w'));print(len(S),'stars pass level 2');[print(i,v) for i,v in S.items()]
print([x for x in B if x[3][2]])
