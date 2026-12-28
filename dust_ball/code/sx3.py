# verdict by rules S1
import json,sys,numpy as np
def fit(L,l0,w=.05):   # value, wavelength -> band minus line through both sides; robust weights equal
    a=np.array(L); l,v=a[:,0],a[:,1]; s=((l>l0-.24)&(l<l0-.10))|((l>l0+.15)&(l<l0+.31)); b=abs(l-l0)<w
    if s.sum()<5 or b.sum()<2: return None
    p=np.polyfit(l[s],v[s],1); return float(np.mean(v[b]-np.polyval(p,l[b]))),int(b.sum()),int(s.sum())
for n in sys.argv[1:]:
    D=json.load(open(f'sxb/{n}.json')); R=D['rows']; K=range(len(D['C'])); S=[[r[k] for r in R if r[k]] for k in K]
    for l0 in (3.29,):
        F=[fit(s,l0) if len(s)>15 else None for s in S]; e=[f[0] for f in F[1:] if f]
        if not F[0] or len(e)<8: print(n,'too little',F[0],len(e)); continue
        sd=1.4826*np.median(abs(np.array(e)-np.median(e))); print(f"{n:6s} band 3.29: {F[0][0]:+.4f} MJy/sr ({F[0][1]} pictures in band, {F[0][2]} beside), empty circles {len(e)}: median {np.median(e):+.4f} scatter {max(sd,np.std(e)):.4f} max {max(e):+.4f} -> {(F[0][0]-np.median(e))/max(sd,np.std(e)):+.1f}")
    a=np.array(S[0]); T=[]
    for lo in np.arange(2.45,3.8,.1):
        i=(a[:,0]>=lo)&(a[:,0]<lo+.1); E=[np.mean([q[1] for q in s if lo<=q[0]<lo+.1]) for s in S[1:] if sum(lo<=q[0]<lo+.1 for q in s)>0]
        T.append(f"{lo+.05:.2f}:{a[i,1].mean()*1000:+.0f}±{np.std(E)*1000:.0f}" if i.any() and len(E)>5 else f"{lo+.05:.2f}:-")
    print('   spectrum (kJy/sr):',' '.join(T))
