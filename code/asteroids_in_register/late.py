import json,re,numpy as np,datetime as dt,collections
from ana import M,Z
from sel import good
O=json.load(open('cand_real.json'))+json.load(open('cand_rest.json'))
A={x['n']:x for x in O if good(x,2.5)}
L=[]
for i,m in enumerate(M):
    y=int(m[4][:4]); ys=[2000+int(a) for a in re.findall(r'(?:ZTF|ATLAS|GOTO|PS|WFST|Gaia|BGEM)(\d\d)(?=[a-z])',m[6])]
    d0=dt.date.fromisoformat(m[4][:10]); lag=(dt.date.fromisoformat(m[7])-d0).days
    if ys and max(ys)>y and lag>200: L.append((i,m,lag,max(ys)))
if __name__=='__main__':
    q=np.radians(Z[:,1]); w=np.radians(Z[:,2]); ep=np.radians(23.4393); lat=np.abs(np.degrees(np.arcsin(np.sin(w)*np.cos(ep)-np.cos(w)*np.sin(ep)*np.sin(q))))
    src=np.array([m[2] for m in M]); I=np.array([l[0] for l in L]); b=[0,2,5,10,15,20,30,45,90]
    print(collections.Counter((m[2],bool(m[1])) for _,m,_,_ in L).most_common(12)); print('asteroid',sum(i in A for i in I))
    for s in('Pan-STARRS','ZTF','ATLAS'):
        k=I[src[I]==s]; a=np.flatnonzero(src==s); h=np.histogram(lat[k],b)[0]; H=np.histogram(lat[a],b)[0]; print(s,len(k),'late',h,'all',H,'per 1000',np.round(1000*h/np.maximum(H,1),1))
        print('   mags',np.percentile(Z[k,3],[5,25,50,75,95]) if len(k) else '')
        print('   lag',np.percentile([l[2] for l in L if l[1][2]==s],[5,25,50,75,95]) if len(k) else '')
        print('   year of filing',sorted(collections.Counter(l[1][7][:4] for l in L if l[1][2]==s).items()))
    # typed
    T=[l for l in L if l[1][1]]; print(len(T)); 
    for l in T: print(l[1][0],l[1][1],l[1][2],l[1][4][:16],l[1][7],Z[l[0],3],round(lat[l[0]],1),l[1][6],'AST '+A[l[0]]['rock'] if l[0] in A else '')
