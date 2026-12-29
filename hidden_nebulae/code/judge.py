# robust date check from the stored shots
import json,glob,os,numpy as np; from two import BW
def est(R,l0,band):   # R rows [t,lam,flux,err]; one date group
    s=l0/BW[band]/2.5066; g=np.exp(-.5*((R[:,1]-l0)/s)**2); on=g>.45; off=(g<.08)&(abs(R[:,1]/l0-1)<(.09 if band=='D3' else .035))
    if on.sum()<1 or off.sum()<3: return None
    c=np.median(R[off,2]); sd=max(1.4826*np.median(abs(R[off,2]-c)),np.median(R[off,3])); a=(R[on,2]-c)/g[on]; e=sd/g[on]
    i=np.argsort(a); k=i[0] if len(a)==2 else i[len(a)//2]; return dict(A=round(float(a[k]),4),e=round(float(e[k]),4),n=int(on.sum()),c=round(float(c),3))
def judge(rows):
    out={}
    for band,l0 in (('D3',1.875),('D5',4.052)):
        R=np.array([r[1:5] for r in rows if r[0]==band]); 
        if not len(R): continue
        o=np.argsort(R[:,0]); R=R[o]; cut=np.nonzero(np.diff(R[:,0])>30)[0]+1
        for G in np.split(R,cut):
            q=est(G,l0,band)
            if q: t=float(np.median(G[:,0])); k=next((k for k in out if abs(k-t)<30),t); out.setdefault(k,{})[band]=q
    return out
def verdict(o):
    z=lambda q,b:q[b]['A']/q[b]['e'] if b in q else 0
    g={k:(z(q,'D3')+z(q,'D5'))/2**.5 for k,q in o.items()}; good=[k for k in o if g[k]>3 and z(o[k],'D3')>1 and z(o[k],'D5')>1 or ('D3' not in o[k] and z(o[k],'D5')>4)]; P=[o[k]['D3']['A'] for k in o if 'D3' in o[k]]; B=[o[k]['D5']['A'] for k in o if 'D5' in o[k]]
    v='STEADY' if good and max(good)-min(good)>60 else 'ONE DATE' if good else '-'; r=np.median(B)/max(np.median(P),1e-3) if P and B else 0; return v,round(float(r),2),round(float(sum(max(x,0)**2 for x in g.values())**.5),1)
if __name__=='__main__':
    D={json.loads(l)['name']:json.loads(l) for l in open('dates.jsonl')}; print(len(D)); L=[]
    for n,c in D.items():
        if not os.path.exists(f'ex/{n}.json'): continue
        o=judge(json.load(open(f'ex/{n}.json'))['rows']); v,r,s=verdict(o); L.append((s,n,v,r,c,o))
    from collections import Counter; print(Counter(l[2] for l in L)); 
    for s,n,v,r,c,o in sorted(L,key=lambda l:-l[0]):
        if v!='-': print(v,n,'l %.1f'%0,'S %.1f ratio %.2f'%(s,r),'cube',c['zp'],c['zb'],'cont',c['cb'],'|',{round(k):{b:(x['A'],x['e'],x['n']) for b,x in q.items()} for k,q in o.items()},'nearest %d"'%c['nd'])
