# E4 question 1 (rules: E4_protocol.md): alerts of missing light added to the low nights of the one-orbit candidates; E1's rule for a repeat; 12 shifted controls
import json,numpy as np,sys
from ana import *
from e4_fin import kind
SH=(.12,.18,.24,.31,.37,.43,.57,.63,.69,.76,.82,.88)
def good(A):
    R=[];seen=set()
    for a in A:
        if a[5] not in(-1,'-1') or a[4] is None or a[4]>.12 or a[7] is None or a[7]>1.5 or a[6] is None: continue
        q=(round(a[1],4),a[2])
        if q in seen: continue
        seen.add(q);f0=10**(-.4*a[6])+10**(-.4*a[3]);R.append((a[1],a[2],float(a[6]+2.5*np.log10(f0))))
    return R
def nights(R):
    D={}
    for t,f,d in R: D.setdefault((int(np.floor(t-.1)),f),[]).append((t,d))
    return [(float(np.mean([x[0] for x in v])),'gri'[f-1],round(float(np.median([x[1] for x in v])),3),'alert') for (n,f),v in sorted(D.items())]
def grade(ev,q,P):
    G={}
    for z in q['idx']: G.setdefault(int(round((ev[z][0]-q['T'])/q['P'])),[]).append((int(np.floor(ev[z][0]-.1)),ev[z][1][-1]))
    return 'A' if len(G)>=3 or all(len({a for a,b in v})>1 or len({b for a,b in v})>1 for v in G.values()) else 'B'
def agree(ev,q):
    # rule 5: depths of the orbits within a factor 2.5 in the same colour
    G={}
    for z in q['idx']: G.setdefault(ev[z][1][-1],{}).setdefault(int(round((ev[z][0]-q['T'])/q['P'])),[]).append(ev[z][2])
    return all(max(max(v) for v in c.values())/max(min(max(v) for v in c.values()),1e-3)<2.5 for c in G.values() if len(c)>1)
def win(t,o,g,k,j,sh=0.):
    P=o['period'][k];n=np.round((t-T0-g[f't{j}'][k]-sh*P)/P);return abs(t-T0-g[f't{j}'][k]-sh*P-n*P)<2*np.sqrt(g['st'][k]**2+(n*o['period_error'][k])**2)+max(g[f'd{j}'][k],.3)/2+.3
if __name__=='__main__':
    o=load();g=geom(o);ix={int(i):k for k,i in enumerate(o['id'])};one=[int(i) for i in json.load(open('e4/one.json'))];A=json.load(open('e4/al.json'));S={int(s['id']):s for s in json.load(open('e4/ana_all.json' if __import__('os').path.exists('e4/ana_all.json') else 'ana_all.json'))}
    st=dict(asked=0,with_alert=0,left_out=0);C=[]
    for i in one:
        if str(i) not in A: continue
        st['asked']+=1;k=ix[i];R=good(A[str(i)]);e0=[list(e) for e in S[i]['ev']];nt={int(x) for v in json.load(open(f'lc/{i}.json')).values() for x in np.floor(np.array(v['t'])-.1)}|{int(np.floor(e[0]-.1)) for e in e0};N=[list(e) for e in nights(R) if int(np.floor(e[0]-.1)) not in nt]
        if not N: continue
        st['with_alert']+=1;C.append((i,k,e0,N,R))
    def go(sh):
        H=[]
        for i,k,e0,N,R in C:
            P=o['period'][k]
            M=[[e[0]-sh*P]+e[1:] for e in N]   # alert times moved by a part of the period; low nights stay
            out=sum(not any(win(a[0]-sh*P,o,g,k,j) for j in(1,2)) for a in R) if sh==0 else 0
            ev=[e[:3] for e in e0]+[e[:3] for e in M];K=[kind(ev,P,o['period_error'][k],T0+g[f't{j}'][k],g['st'][k],max(g[f'd{j}'][k],.3)) for j in(1,2)]
            K=[q if q and any(z>=len(e0) for z in q['idx']) and any(z<len(e0) for z in q['idx']) else None for q in K]
            K=[q if q and agree(ev,q) else None for q in K]
            if any(K): H.append((i,k,ev,len(e0),K,out,R))
        return H
    H=go(0);keep=[h for h in H if h[5]<=3];st['left_out']=len(H)-len(keep);print(st,'repeats',len(H),'after rule 3:',len(keep));bad={h[0] for h in H if h[5]>3}
    # shifted: alerts that belong to the real repeats are taken out first (as in e4_fin.py)
    us={h[0]:set(sum([[z-h[3] for z in q['idx'] if z>=h[3]] for q in h[4] if q],[])) for h in H};C=[(i,k,e0,[n for j,n in enumerate(N) if j not in us.get(i,())],R) for i,k,e0,N,R in C];F=[]
    var={i for i,k,e0,N,R in C if sum(not any(win(a[0],o,g,k,j) for j in(1,2)) for a in R)>3}
    print('stars with more than 3 alerts outside the windows:',len(var));f1=[go(s) for s in SH];print('shifted, all:',[len(f) for f in f1],'mean',np.mean([len(f) for f in f1]).round(2));f2=[[h for h in f if h[0] not in var] for f in f1];print('shifted, without the variable stars:',[len(f) for f in f2],'mean',np.mean([len(f) for f in f2]).round(2))
    ga=lambda h:any(q and grade(h[2],q,0)=='A' for q in h[4]);print('grade A: seen',sum(ga(h) for h in keep),'shifted',[sum(ga(h) for h in f) for f in f2],'mean',np.mean([sum(ga(h) for h in f) for f in f2]).round(2))
    out=[]
    for i,k,ev,n0,K,ou,R in H:
        print('\n',i,'ra %.5f dec %.5f G %.2f P %.2f+-%.2f'%(o['ra'][k],o['dec'][k],o['gm'][k],o['period'][k],o['period_error'][k]),'LEFT OUT' if i in bad else '','outside alerts',ou,'low nights',S[i]['nl'],'of',S[i]['nt'])
        for j,q in enumerate(K):
            if q: print('   kind',j+1,'grade',grade(ev,q,0),'orbits',q['orb'],'T %.2f P %.3f+-%.3f off/err %.1f'%(q['T'],q['P'],q['eP'],q['off']/q['soff']),[(round(ev[z][0],2),ev[z][1],round(ev[z][2],2),'alert' if z>=n0 else '') for z in q['idx']],'length %.1f'%max(g[f'd{j+1}'][k],.3))
        out.append(dict(id=i,K=K,ev=ev,n0=n0,out=ou,bad=i in bad))
    json.dump(out,open('e4/q1.json','w'),default=float)
