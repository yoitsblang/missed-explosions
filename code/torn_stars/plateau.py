# late plateau: extra light 2+ years after the peak minus the level before the flare, for the candidates and for a control (flares of Anilkumar+ 2026 that their program calls SN with > 0.9)  -> plateau.json
import json,random,numpy as np,ser,sys
yr=lambda t:2018+(t-58119)/365.25; Z=json.load(open('zlist.json')); LATE=dict(ser.LATE); ser.LATE.clear()
def lev(v,m):
    q=v[m]; 
    if len(q)<5: return None
    c=np.median(q[:,1]); q=q[abs(q[:,1]-c)<5*np.maximum(q[:,2],3)]; w=1/(q[:,2]**2+1.5**2); a=(q[:,1]*w).sum()/w.sum(); return a,max(w.sum()**-.5,1.25*q[:,1].std()/len(q)**.5),len(q)
def one(o):
    R,s=ser.get(o,10); g=R.get('g'); r=R.get('r')
    if g is None or r is None: return
    ref=r if len(r) else g; w=np.array([np.average(ref[max(0,i-1):i+2,1],weights=ref[max(0,i-1):i+2,2]**-2.) for i in range(len(ref))]); ok=ref[:,2]<np.percentile(ref[:,2],80)*1.5; i=int(np.where(ok,w,-9e9).argmax()); tp,pk=ref[i,0],w[i]; O=dict(src=s,peak=round(float(pk),1),yr=round(float(yr(tp)),2))
    up=[k for k in range(i) if w[k]<.12*pk]; t0=ref[up[-1],0]-40 if up else tp-150
    for b in 'gr':
        v=R[b]; a=lev(v,v[:,0]<t0); c=lev(v,v[:,0]>tp+730)
        if a and c: O[b]=[round(float(c[0]-a[0]),1),round(float(np.hypot(a[1],c[1])),1),a[2],c[2]]
        L=[lev(v,(v[:,0]>tp+x)&(v[:,0]<tp+x+365)) for x in(730,1095,1460,1825)]
        if a: O[b+'y']=[q and round(float(q[0]-a[0]),1) for q in L]
    return O
if __name__=='__main__':
    T={}
    for o in Z:
        try: T[o]=one(o)
        except Exception as e: print(o,repr(e)[:80]); continue
        print(o,T[o],flush=True)
    A=json.load(open('../anil.json')); K=[o for o,r in A.items() if r.get('SN_prob_PRF') and float(r['SN_prob_PRF'])>.9]; random.seed(3); K=random.sample(K,min(150,len(K))); C={}
    for o in K:
        try: x=one(o)
        except Exception: continue
        if x and 'g' in x and 'r' in x: C[o]=x
    json.dump(dict(T=T,C=C),open('plateau.json','w'))
    G=np.array([[x['g'][0],x['g'][1],x['r'][0],x['r'][1],x['peak']] for x in C.values()]); print('control',len(G),'median g,r %.1f %.1f'%tuple(np.median(G[:,[0,2]],0)),'16-84 g',np.percentile(G[:,0],[2.5,16,84,97.5]).round(1),'r',np.percentile(G[:,2],[2.5,16,84,97.5]).round(1),'both>5:',((G[:,0]>5)&(G[:,2]>5)).sum(),'both>8',((G[:,0]>8)&(G[:,2]>8)).sum())
