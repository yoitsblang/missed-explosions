# test 2 of the exam: ASAS-SN light of TIC 261380908 against the frozen prediction. written and tried on made-up data BEFORE the real data came. exam_asassn.py <csv> | sim <seed> <truth: a, b or 0>
import sys,json,csv,io,glob,numpy as np
T00,P00=59985.04294,10.935715; D=np.array([[float(x) for x in l.split(',')] for l in open('exam_prediction.csv').read().split('\n')[1:] if l]); yr=lambda t:2000+(np.asarray(t)-51544.5)/365.25; mj=lambda y:(y-2000)*365.25+51544.5
E=json.load(open('etv_6641918605435997312.json')); ph2=np.median([(l[2]-T00)/P00-l[1] for l in E['second']]); GX=np.linspace(-.3,.3,241)
def template():
    A=[np.load(f) for f in sorted(glob.glob('lc2/6641918605435997312_*.npz'))]; out=[]
    for nm in('main','second'):
        X,Y=[],[]
        for l in E[nm]:
            for z in A:
                k=abs(z['t']-l[2])<.45
                if k.sum()<20: continue
                x,y=z['t'][k]-l[2],z['y'][k].astype(float); o=abs(x)>.2
                if (o&(x<0)).sum()<4 or (o&(x>0)).sum()<4: continue
                X.append(x); Y.append(y/np.polyval(np.polyfit(x[o],y[o],1),x))
        X,Y=np.concatenate(X),np.concatenate(Y); out.append(np.array([1-np.median(Y[abs(X-g)<.008]) for g in GX]))
    return out
TP=template()
def dip(t,late):  # depth curves (main, second) at times t when all eclipses come 'late' minutes after the straight clock
    x=t-late/1440-T00; a=(x+P00/2)%P00-P00/2; b=(x-ph2*P00+P00/2)%P00-P00/2; return np.interp(a,GX,TP[0],left=0,right=0),np.interp(b,GX,TP[1],left=0,right=0)
def load(txt):
    R=[r for r in csv.DictReader(l for l in io.StringIO(txt) if not l.startswith('#')) if r['detected']=='1' and r['flux']]; ap={r['aperture'] for r in R}; ap=sorted(ap,key=lambda a:-sum(r['aperture']==a for r in R))[0]; R=[r for r in R if r['aperture']==ap]
    return np.array([float(r['bjd'])-2400000.5 for r in R]),np.array([float(r['flux']) for r in R]),np.array([float(r['flux_err']) for r in R]),np.array([r['band'] for r in R]),np.array([r['camera']+r['field'] for r in R])
def norm(t,f,e,cam):  # each camera and field: divide by its own median in 80-day pieces (eclipse times left out by +-0.35 d), throw out 5 sigma, errors from the real scatter
    y=np.full(len(t),np.nan); s=np.full(len(t),np.nan); a=abs((t-T00+P00/2)%P00-P00/2); b=abs((t-T00-ph2*P00+P00/2)%P00-P00/2); out=(a>.35)&(b>.35)
    for c in np.unique(cam):
        k=cam==c; q=(t//80).astype(int)
        for u in np.unique(q[k]):
            i=k&(q==u); o=i&out
            if o.sum()<8: continue
            m=np.median(f[o]); y[i]=f[i]/m; sd=1.48*np.median(abs(f[o]/m-1)); s[i]=np.hypot(max(sd,.004),0)
    g=np.isfinite(y)&(s<.06); g&=~(out&(abs(y-1)>5*s))&(y>.5)&(y<1.3); return g,y,s
def fit(t,y,s,band,k):
    L=np.arange(-120,121,1.); r=[]; k=np.where(k)[0]
    def chi(late,k):
        a,b=dip(t[k],late); m,w=1-y[k],1/s[k]; c=0; dp=[]
        for q in np.unique(band[k]):
            j=band[k]==q; X=np.stack([a[j],b[j]],1)*w[j][:,None]; z=m[j]*w[j]; n=X.T@X+np.diag([25.,25.]); d=np.linalg.solve(n,X.T@z+np.array([25.,25.])); c+=((z-X@d)**2).sum()+25*((d-1)**2).sum(); dp.append((str(q),d.round(2).tolist()))
        return c,dp
    near=k[(dip(t[k],0)[0]+dip(t[k],0)[1]>0)|(np.minimum(abs((t[k]-T00+P00/2)%P00-P00/2),abs((t[k]-T00-ph2*P00+P00/2)%P00-P00/2))<.25)]
    if len(near)<15: return None
    def best(k): C=np.array([chi(l,k)[0] for l in L]); i=int(C.argmin()); return L[i],C,i
    l,C,i=best(near); red=max(1,C[i]/len(near)); ok=L[C<C[i]+red]; err=max(.8,(ok.max()-ok.min()+1)/2); nt=np.floor(t[near]); U=np.unique(nt); rng=np.random.default_rng(1); B=[]
    for _ in range(30): B.append(best(np.concatenate([near[nt==u] for u in rng.choice(U,len(U))]))[0])
    B=np.array(B); bs=1.48*np.median(abs(B-np.median(B))); w=dip(t[near],l); w=(w[0]+w[1])/s[near]**2; yy=yr(t[near]); pr=[((np.interp(yy,D[:,0],D[:,c])*w).sum()/w.sum(),(np.interp(yy,D[:,0],D[:,c+1])*w).sum()/w.sum()) for c in(1,3)]
    return dict(n=len(near),nights=len(U),mean=float((yy*w).sum()/w.sum()),late=float(l),err=float(np.hypot(max(err,bs),0)),bs=float(bs),pred_all=pr[0],pred_noold=pr[1],depth=chi(l,near)[1],red=float(red))
def run(t,f,e,band,cam):
    g,y,s=norm(t,f,e,cam); t,y,s,band=t[g],y[g],s[g],band[g]; Y=yr(t); print('good points',len(t),'years %.1f to %.1f'%(Y.min(),Y.max()),{str(b):int((band==b).sum()) for b in np.unique(band)}); R=[]
    for lab,a,b in(('to 2015',2010,2016),('2016 to mid 2018',2016,2018.5),('mid 2018 to 2020',2018.5,2021),('2021 to 2023',2021,2024),('2024 to 2026',2024,2028)):
        r=fit(t,y,s,band,(Y>=a)&(Y<b)); R.append(r)
        if r is None: print('  %-17s too few points'%lab); continue
        q=lambda p:(r['late']-p[0])/np.hypot(r['err'],p[1]); print('  %-17s mean %.1f, %d points %d nights: late %+.0f +- %.1f min | all data %+.1f (%.1f errors off) | without old %+.1f (%.1f) | plain pair 0 (%.1f)'%(lab,r['mean'],r['n'],r['nights'],r['late'],r['err'],r['pred_all'][0],q(r['pred_all']),r['pred_noold'][0],q(r['pred_noold']),r['late']/r['err']),'depth',r['depth'],'red %.1f'%r['red'])
    e_=[r for r in R[:2] if r]
    if len(e_)==2:
        off=lambda r,c:abs(r['late']-r[c][0])/np.hypot(r['err'],r[c][1]); S=any(all(off(r,c)<=2 for r in e_) for c in('pred_all','pred_noold')) and any(abs(r['late'])>3*r['err'] for r in e_); X=any(all(off(r,c)>3 for c in('pred_all','pred_noold')) for r in e_) or all(abs(r['late'])<=2*r['err'] and r['err']<=6 for r in e_); print('VERDICT BY THE RULE:','SURVIVES' if S else('FAILS' if X else 'NO ANSWER'))
    else: print('VERDICT BY THE RULE: NO ANSWER (an early group is missing)')
if __name__=='__main__':
    if sys.argv[1]!='sim': run(*load(open(sys.argv[1],encoding='utf8').read()))
    else:
        rng=np.random.default_rng(int(sys.argv[2])); tr=sys.argv[3]; n=rng.integers(1,366*13,1500); n=np.unique(n); t=np.concatenate([mj(2014.0)+u+rng.uniform(.05,.35)+np.arange(3)*.0012 for u in n]); t=t[(yr(t)%1>.15)&(yr(t)%1<.95)&(yr(t)<2026.95)]; band=np.where(yr(t)<2018.4,'V','g'); cam=np.where(yr(t)<2018.4,'be',np.where(rng.random(len(t))<.5,'bh','bE')).astype(str)
        late=np.interp(yr(t),D[:,0],D[:,1 if tr=='a' else 3])*(tr!='0'); a=np.zeros(len(t)); 
        for u in np.unique(late.round(1)): k=late.round(1)==u; p,q=dip(t[k],u); a[k]=1.08*p+.9*q
        f=(1-a)*(1+rng.normal(0,.015,len(t)))*30; run(t,f,f*.01,band,cam)
