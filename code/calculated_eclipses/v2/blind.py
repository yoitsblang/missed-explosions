# blind test, see blind_rules.md.  blind.py past -> share of dark looks that give an alert;  blind.py test -> the test
import sys,json,csv,glob,collections,numpy as np
sys.path.insert(0,'../../pred/v2')
from score2 import *
from pubfc import second
P='../../../'
def expo():
    J=[];F=[];B=[]
    for f in sorted(glob.glob('../../pred/exp/*.csv')):
        a=np.genfromtxt(f,delimiter=',',skip_header=1,usecols=(0,1,2,3,4))
        if a.ndim<2: continue
        a=a[(a[:,1]<3)&(a[:,4]==1)];J.append(a[:,0]-2400000.5);B.append(a[:,1].astype(int));F.append(a[:,2].astype(int))
    J,B,F=map(np.concatenate,(J,B,F));i=np.argsort(J);return J[i],B[i],F[i]
W=json.load(open('web.json'));SIG=.12 if 'clean' in sys.argv else 9
def lc(i,w):
    try: return json.load(open(f"../{'lc' if w=='calc' else 'lce3'}/{i}.json"))
    except FileNotFoundError: return None
def star(i,w):
    d=lc(i,w)
    if not d: return None
    med={};fl={1:set(),2:set()};pts=[]
    for f,n in(('zg',1),('zr',2)):
        o=[(int(k),v) for k,v in d.items() if v['f']==f and v['n']>=20]
        if not o: continue
        med[n]=float(np.median(np.concatenate([v['m'] for _,v in o])));fl[n]={k//10**12 for k,_ in o}
        for k,v in o: pts+=[(t,n,m-np.median(v['m'])) for t,m in zip(v['t'],v['m'])]
    # negative alerts: share of the light that is missing
    al=[(a[1],a[2],10**(-.4*(a[3]-med[a[2]]))) for a in W[i]['al'] if a[2] in med and str(a[5])=='-1' and a[4]<SIG]
    return med,fl,sorted(pts),sorted(al)
def missing(al,t,f,tol):
    x=[a[2] for a in al if a[1]==f and abs(a[0]-t)<tol];return max(x) if x else 0.
if __name__=='__main__':
    X=expo();C=read(P+'calculated_eclipses/forecast.csv');S=read(P+'second_witness/second_witness.csv');K=read(P+'calculated_eclipses/stars.csv')
    if sys.argv[1]=='past':
        n=k=0;ex=pt=0;bad=[]
        for i,w in W.items():
            s=star(i,w['w'])
            if not s: continue
            med,fl,pts,al=s;T=np.array([p[0] for p in pts])
            dep={}
            for r in K:
                if r['gaia_dr4']==i: dep={1:float(r['depth_g_pct'])/100,2:float(r['depth_r_pct'])/100};E=[(float(r['mid_bjd_tdb'])-2400000.5,float(r['period_d']),float(r['length_h'])/24)]
            for r in S:
                if r['gaia_dr4']==i: dep={1:float(r['depth_pct'])/100,2:float(r['depth_pct'])/100};E=[(float(r['tess_mid_bjd'])-2400000.5,float(r['new_period_d']),float(r['length_h'])/24)]
            for t,f,m in pts:
                if t>60969 or f not in dep: continue
                loss=1-10**(-.4*m)
                ip=np.searchsorted(X[0],t);pub=any(abs(X[0][j]-t)<.012 and X[1][j]==f and X[2][j] in fl[f] for j in range(max(0,ip-60),min(len(X[0]),ip+60)))
                if pub and any(abs((t-a+p/2)%p-p/2)<L/2 for a,p,L in E) and loss>=.5*dep[f]+.01: n+=1;q=missing(al,t,f,.01)>=.5*dep[f];k+=q;0 if q else bad.append((i,round(t,2),f,round(loss,3)))
            for f in(1,2):
                m=(X[1]==f)&np.isin(X[2],list(fl[f]))&(X[0]>58250)&(X[0]<60900);e=X[0][m][::7]
                if len(T) and len(e): j=np.clip(np.searchsorted(T,e),1,len(T)-1);ex+=len(e);pt+=int((np.minimum(abs(T[j]-e),abs(T[j-1]-e))<.01).sum())
        print('dark ZTF points of the past',n,'with an alert',k,round(k/n,3),'| pictures in the list',ex,'with a ZTF point',pt,round(pt/ex,3));print(bad[:12]);json.dump(k/n*pt/ex,open('share_clean.json' if SIG<1 else 'share.json','w'))
    else:
        c=json.load(open('share_clean.json' if SIG<1 else 'share.json'));print('share of dark looks that give an alert',round(c,3));FC={'calc':read('blind/forecast.csv'),'seco':second(60975,61402)};ALL=[]
        for w,F in FC.items():
            rng=np.random.default_rng(3);sk={};Q=[];out=[0,0];late=[];stars=set();N=4000;common=np.clip(rng.normal(.95,.10,N),.5,1.4)
            H=collections.defaultdict(list);[H[e['gaia_dr4']].append(e) for e in F]
            for i,E in H.items():
                s=star(i,w)
                if not s: print('no light curve',i);continue
                med,fl,_,al=s
                for f in(1,2):
                    if f not in med: continue
                    m=(X[1]==f)&np.isin(X[2],list(fl[f]))&(X[0]>60975);tt=np.unique(X[0][m]);dl={e['eclipse']:1-10**(-.4*float(e['depth_%s_mag'%'_gr'[f]])) for e in E};inside=np.zeros(len(tt),bool)
                    for e in E:
                        key=(i,e['eclipse']);
                        if key not in sk: sk[key]=(rng.standard_normal(N),common*np.clip(rng.normal(1,.175,N),.4,1.6),rng.uniform(0,.85,N))
                        z,kf,q=sk[key];mid,err,half,full=(float(e[k]) for k in('mid_mjd_utc','err_d','half_depth_length_d','length_h'));full/=24;err=max(err,.002);a,b=float(e['window_start_mjd']),float(e['window_end_mjd']);near=(abs(tt-mid)<4*err+full);inside|=(tt>=a-full/2)&(tt<=b+full/2)
                        for t in tt[near]:
                            sky=(kf*trapezoid(t-mid-z*err,2*half/(1+q),q)>=.5)&(rng.random(N)<c);y=missing(al,t,f,.0006)>=.5*dl[e['eclipse']];Q.append((sky,y,float(e['random_date_chance'])*c,i,round(t,2),round(float(sky.mean()),2),a<=t<=b,f,mid));stars.add(i)
                        for x in al:
                            if x[0]>61340.1 and x[1]==f and a<=x[0]<=b: late.append((i,round(x[0],2),f,round(x[2],2),e['mid_ut'],round(24*(x[0]-mid),1)))
                    d=min(dl.values());o=tt[~inside];out[0]+=sum(missing(al,t,f,.0006)>=.5*d for t in o);out[1]+=len(o)
            sky=sum(q[0].astype(float) for q in Q);y=np.array([q[1] for q in Q],float);p=np.array([q[0].mean() for q in Q]);r=np.array([q[2] for q in Q]);lo,hi=np.percentile(sky,[2.5,97.5]);inn=[q for q in Q if q[6]];rate=np.mean([q[1] for q in inn])
            print(f"\n{w}: {len(H)} stars, {len(stars)} with a picture near a date, {len({(q[3],q[8]) for q in Q})} eclipses; looks {len(Q)}: dark {int(y.sum())}, expected {p.sum():.1f} (95 % range {lo:.0f} to {hi:.0f}); squared error {np.mean((p-y)**2):.4f}, opponent {np.mean((r-y)**2):.4f}; inside windows dark {rate:.3f} of {len(inn)}, outside {out[0]} of {out[1]} = {out[0]/out[1]:.5f}")
            print('  eclipses with a dark look',len({(q[3],q[8]) for q in Q if q[1]}),'stars',len({q[3] for q in Q if q[1]}));print('  sure but not dark:',[(q[3],q[4],q[7],q[5]) for q in Q if q[5]>.75*c+.05 and not q[1]][:30]);print('  after the list of pictures ends (alerts only):',late);ALL+=Q
            json.dump([(q[3],q[8],q[4],q[7],q[5],bool(q[1]),bool(q[6])) for q in Q],open(f'blind_{w}{"_clean" if SIG<1 else ""}.json','w'),default=float)
