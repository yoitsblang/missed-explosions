# observed nights from the telescope's own exposure list, not from alerts -> ob2.json
import csv,glob,json,os,numpy as np,collections
from ob import load,bursts
J=[];F=[];L=[]
for f in sorted(glob.glob('exp/*.csv')):
    a=np.genfromtxt(f,delimiter=',',skip_header=1,usecols=(0,1,2,3,4))
    if a.ndim<2: continue
    a=a[(a[:,1]<3)&(a[:,4]==1)];J.append(a[:,0]-2400000.5);F.append(a[:,2].astype(int));L.append(a[:,3])
J=np.concatenate(J);F=np.concatenate(F);L=np.concatenate(L);i=np.argsort(J);J,F,L=J[i],F[i],L[i]
if __name__=='__main__':
    print(len(J),'public g/r exposures',J[0],J[-1],'fields',len(set(F)))
    by=collections.defaultdict(list)
    for k,f in enumerate(F): by[f].append(k)
    by={f:np.array(v) for f,v in by.items()};R={};st=[]
    for p in glob.glob('lc/*.json'):
        o=os.path.basename(p)[:-5];P,N=load(o);r=bursts(P,N)
        if not r: continue
        t=np.array([x[0] for x in P]);k=np.searchsorted(J,t);k0=np.clip(k,0,len(J)-1);k1=np.clip(k-1,0,len(J)-1);kk=np.where(np.abs(J[k0]-t)<np.abs(J[k1]-t),k0,k1);g=np.abs(J[kk]-t)<1.5e-4
        inr=(t<J[-1]);c=collections.Counter(F[kk[g]].tolist());n=g.sum();fs=[f for f,v in c.items() if v>=3 and v>=.04*n];st.append((g[inr].mean() if inr.any() else np.nan,len(fs)))
        if not fs: continue
        e=np.concatenate([by[f] for f in fs]);e=e[L[e]>r['thr']+.3];nt=np.unique(J[e].astype(int))
        own=np.unique(t.astype(int));non=[(int(a),) for a,_,l in N if l>r['thr']]
        # own quiet nights and the moment each became known (first later alert)
        al=np.sort(t);kn=[]
        for a,_,l in N:
            if l>r['thr']:
                q=np.searchsorted(al,a)
                if q<len(al) and al[q]-a<31: kn.append((int(a),float(al[q])))
        R[o]=dict(thr=r['thr'],pk=r['pk'],E=r['E'],nt=nt.tolist(),al=own.tolist(),kn=sorted(set(kn)),fs=[int(f) for f in fs])
    json.dump(R,open('ob2.json','w'));s=np.array(st);print(len(R),'stars; share of alerts matched to an exposure',np.nanpercentile(s[:,0],[5,25,50]).round(3),'fields per star',np.bincount(s[:,1].astype(int)))
    n=[len([x for x in r['nt'] if 60900<=x<61265]) for r in R.values()];print('nights a year',np.percentile(n,[5,25,50,75,95]))
