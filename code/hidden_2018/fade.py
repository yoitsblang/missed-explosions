# does the light curve of the source at the hole fade during 2018 and then stay put?  fade.one(oid,ra,dec) -> dict or None
import json,os,math,numpy as np
P='F:/Clusters/nova/holes/'
def one(o,a,d,R=.7):
    f=P+f'sl/{o}.json'
    if not os.path.exists(f): return None
    J=json.load(open(f)); best=dict(kind='no curve',n=0)
    for z,v in J.items():
        s=math.hypot((v['ra']-a)*math.cos(math.radians(d)),v['dec']-d)*3600
        if s>R or not v['lc']: continue
        L=np.array(sorted(v['lc'])); e=L[L[:,0]<58500]; l=L[L[:,0]>58600]
        if len(e)<4: continue
        t0=e[0,0]; w=e[e[:,0]<t0+25]; m0=float(np.median(w[:,1])); r=dict(z=z,f=v['f'],field=v['field'],sep=round(s,2),n=len(L),ne=len(e),nl=len(l),t0=round(t0),m0=round(m0,2),nw=len(w))
        # early trend: slope of a straight line through the first 100 days
        g=e[e[:,0]<t0+100]
        if len(g)>=4 and np.ptp(g[:,0])>8:
            k,c=np.polyfit(g[:,0]-t0,g[:,1],1,w=1/np.maximum(g[:,2],.03)); cov=np.sum((g[:,0]-np.average(g[:,0]))**2/np.maximum(g[:,2],.03)**2); r['slope']=round(100*k,2); r['ss']=round(k*math.sqrt(cov),1)
        if len(l)>=5: mL=float(np.median(l[:,1])); sL=1.48*float(np.median(abs(l[:,1]-mL))); r.update(mL=round(mL,2),sL=round(sL,2),eL=round(float(np.median(l[:,2])),2),drop=round(mL-m0,2)); r['sig']=round((mL-m0)/math.hypot(sL/math.sqrt(1),float(np.median(w[:,2]))/math.sqrt(len(w))),1); r['kind']='fades' if r['drop']>.3 and r['drop']>2*sL/math.sqrt(min(len(w),4)) else 'steady'
        else: r['kind']='gone' if len(e)>=6 else 'few'
        rank={'fades':3,'gone':2.5,'steady':2,'few':1}; 
        if (rank[r['kind']],r['n'])>(rank.get(best['kind'],0),best['n']): best=r
    return best
def nights(o,z,mL=None):   # leave one night out: weakest significance and smallest brightening that remain; how many nights are clearly bright
    L=np.array(sorted(json.load(open(P+f'sl/{o}.json'))[z]['lc'])); e=L[L[:,0]<58500]; t0=e[0,0]; e=e[e[:,0]<t0+100]; d=np.floor(e[:,0]); D=np.unique(d); m=np.array([np.median(e[d==x,1]) for x in D]); S=[]
    for x in D:
        g=e[d!=x]
        if len(g)<4 or np.ptp(g[:,0])<8: S.append(0); continue
        w=np.maximum(g[:,2],.03); k,c=np.polyfit(g[:,0]-t0,g[:,1],1,w=1/w); S.append(k*math.sqrt(np.sum((g[:,0]-np.average(g[:,0]))**2/w**2)))
    ref=mL if mL is not None else float(np.max(m)); top=float(np.sort(m)[min(1,len(m)-1)]); return dict(ss1=round(min(S),1),bright=int(sum(m<ref-max(.2,.4*(ref-top)))),nn=len(D),drop1=round(ref-top,2))
if __name__=='__main__':
    import clean,known,collections
    W=clean.table(); C={o:w for o,w in W.items() if w['H'] and w['neg']>=.97 and abs(w['b'])>=10}; K=known.best([(o,w['ra'],w['dec']) for o,w in C.items()],3); F={o:one(o,w['ra'],w['dec']) for o,w in C.items()}; F={o:f for o,f in F.items() if f}
    kn=[o for o in F if any('2017-08'<=h[4][:7]<='2018-12' for h in K.get(o,[]))]; un=[o for o in F if o not in K]
    for l,S in(('known',kn),('not in lists',un)): print(l,len(S),collections.Counter(F[o]['kind'] for o in S))
    for lo,hi in((0,58120),(58120,58240),(58240,58330),(58330,58500)):
        for l,S in(('known',kn),('not in lists',un)): T=[o for o in S if lo<=(C[o]['H'][0]['end'] or 0)<hi]; print('master ends',lo,hi,l,len(T),dict(collections.Counter(F[o]['kind'] for o in T)))
    for o in kn[:12]+un[:25]: print(o,K.get(o,[('',)*6])[0][2:6],{k:C[o]['H'][0][k] for k in('mag','n','span','dn','start','end','magnr')},F[o])
