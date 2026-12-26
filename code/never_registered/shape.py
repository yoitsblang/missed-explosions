# from the alerts alone: does it look like one supernova?  Bazin curve per colour + place scatter -> shape.json
import json,os,glob,math,numpy as np
from scipy.optimize import least_squares
P='F:/Clusters/nova/unrep/'
def baz(p,t): A,t0,tr,tf=p; return A*np.exp(-(t-t0)/tf)/(1+np.exp(-(t-t0)/tr))
def night(t,f,e):
    k=np.round(t); o=[]
    for n in np.unique(k): q=k==n; w=1/e[q]**2; o.append((np.average(t[q],weights=w),np.average(f[q],weights=w),max(w.sum()**-.5,.03*abs(np.average(f[q],weights=w)))))
    return np.array(o).T
def one(o):
    J=json.load(open(P+f'd/{o}.json')); D=[x for x in J['det'] if x['magpsf']]; r=dict(n=len(D)); 
    if not D: return None
    s=np.array([1 if x['isdiffpos'] in(1,'1','t') else -1 for x in D]); r['neg']=round(float((s<0).mean()),2); t=np.array([x['mjd'] for x in D]); m=np.array([x['magpsf'] for x in D]); r['t0'],r['t1']=round(t.min(),1),round(t.max(),1)
    ra=np.array([x['ra'] for x in D]); de=np.array([x['dec'] for x in D]); c=math.cos(math.radians(de[0])); a,d=np.median(ra),np.median(de); r['ra'],r['dec']=round(float(a),6),round(float(d),6); r['sc']=round(float(np.median(np.hypot((ra-a)*c,de-d))*3600),2)
    x=D[0]; r['star']=[x.get('sgscore1'),x.get('distpsnr1'),x.get('srmag1')]; r['ref']=[float(np.median([x['distnr'] for x in D if x['distnr'] is not None] or [-1])),x.get('magnr')]; r['b']={}
    for fid,F in((1,'g'),(2,'r')):
        q=[i for i,x in enumerate(D) if x['fid']==fid and s[i]>0]
        if len(q)<4: continue
        f=10**((25-m[q])/2.5); e=f*np.array([D[i]['sigmapsf'] for i in q])/1.0857; T,Y,E=night(t[q],f,np.maximum(e,1e-3)); lim=np.array([(a,10**((25-l)/2.5)) for a,z,l in J['non'] if z==fid and l and l>18]).reshape(-1,2)
        i=int(np.argmax(Y)); z=dict(n=len(T),pk=round(25-2.5*math.log10(Y[i]),2),tp=round(float(T[i]),1),span=round(float(T[-1]-T[0]),1))
        if len(T)>=6:
            best=None
            U=lim[(lim[:,0]>T[0]-40)&(lim[:,0]<T[-1]+60)]   # nights without a detection: light must stay below the limit
            def res(p): y=baz(p,T); u=baz(p,U[:,0]) if len(U) else np.zeros(0); return np.r_[(y-Y)/E,np.clip(u-U[:,1],0,None)/(U[:,1]/3 if len(U) else 1)]
            for tr in(2,6):
                for tf in(15,40,100):
                    try: k=least_squares(res,[Y[i]*1.5,T[i]-3,tr,tf],bounds=([0,T[0]-60,.3,3],[1e6,T[-1]+60,60,600]),loss='soft_l1',max_nfev=200)
                    except Exception: continue
                    if best is None or k.cost<best.cost: best=k
            y=baz(best.x,T); z.update(chi=round(float(np.sum(((y-Y)/E)**2)/max(1,len(T)-4)),1),rms=round(float(np.std((Y-y)/Y.max())),3),tr=round(best.x[2],1),tf=round(best.x[3],1),before=bool((T<T[i]-2).sum()),after=bool((T>T[i]+5).sum()))
        r['b'][F]=z
    return r
if __name__=='__main__':
    import collections
    R=json.load(open(P+'shape.json')) if os.path.exists(P+'shape.json') else {}   # only new ones
    for f in glob.glob(P+'d/*.json'):
        o=os.path.basename(f)[:-5]
        if o in R and R[o]: continue
        try: R[o]=one(o)
        except ValueError: pass
    json.dump(R,open(P+'shape.t','w')); os.replace(P+'shape.t',P+'shape.json')
    def good(r):
        if not r or r['neg']>.1 or r['sc']>.45: return False
        B=[z for z in r['b'].values() if 'chi' in z and z['chi']<6 and z['rms']<.16 and z['tf']<250 and z['after']]; return bool(B) and sum(z['n'] for z in r['b'].values())>=8
    G=[o for o in R if good(R[o])]; json.dump(G,open(P+'good.json','w')); import lists
    print(len(R),'good',len(G),'in Garretson',sum(o in lists.G for o in G)); print('star-like (sg>0.8 within 1")',sum((R[o]['star'][0] or 0)>.8 and (R[o]['star'][1] or 9)<1 for o in G))
