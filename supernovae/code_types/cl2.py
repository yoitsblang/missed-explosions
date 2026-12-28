# second version: every spectrum = a x (known supernova, shifted) + b x (galaxy light, same shift). Supernova templates only from -15 to +120 days of the official discovery date.
from cl import *; import datetime
def yr(s): d=datetime.datetime.fromisoformat(s[:19]); return d.year+(d.timetuple().tm_yday-1+d.hour/24)/365.25
def lev(f): return float(np.nanmedian(f[(WL>500)&(WL<800)]))
def known(ids=None,zmax=.2):
    TZ={x['id']:x for x in json.load(open(HERE+'typed_z.json'))}; C=[]
    for c in json.load(open(HERE+'controls.json')):
        x=TZ[c['id']]
        if ids is not None and c['id'] not in ids: continue
        if 'z' not in x or not x.get('disc') or x['z']>zmax or x['z']<.0005 or not os.path.exists(XP+c['id']+'.csv'): continue
        t0=yr(x['disc']); C.append(dict(id=c['id'],type='II' if c['type']=='IIn' else c['type'],raw=c['type'],z=x['z'],t0=t0,mn=c['mn'],name=c['name'],L=load(c['id'])))
    return C
def split(L,t0,lo=-15,hi=120):   # near the explosion / far from it (galaxy)
    n=[s for s in L if lo<=(s[0]-t0)*365.25<=hi]; g=[s for s in L if (s[0]-t0)*365.25<-40 or (s[0]-t0)*365.25>400]; return n,g
def gal(g):   # stack of galaxy light if it is really there
    if not g: return None
    f,e=comb([(s[2],s[3]) for s in g]); m=lev(f); k=np.nanmedian(e[(WL>500)&(WL<800)]); return (f,e) if m>7*k else None
def rest(d,g,z):
    sh=np.log1p(z)/.004; n=len(WL); u=np.arange(-NZ,n); G=np.interp(u+sh,np.arange(n),g.astype(float),0,0)>.99; return np.interp(u+sh,np.arange(n),d,0,0)*G,G.astype(float)
_g=[]
def galaxies():   # cores of ordinary galaxies with a known distance (SDSS), all Gaia visits stacked
    if _g: return _g
    for x in json.load(open(HERE+'galaxies.json')):
        if not os.path.exists(XP+x['id']+'.csv'): continue
        L=load(x['id'])
        if not L: continue
        p=prep(*comb([(s[2],s[3]) for s in L]))
        if p and p[3]>10: _g.append((x['id'],rest(p[0],p[2],x['z'])[0],x['z'],L,round(p[3],1),x['sub']))
    return _g
def bank(C):
    D=[];G=[];I=[];B=[];BI=[]
    for c in C:
        n,g=split(c['L'],c['t0']); h=gal(g)
        if h is not None:
            p=prep(*h)
            if p and p[3]>10: B.append(rest(p[0],p[2],c['z'])[0]); BI.append(c['id'])
        for t,k,f,e in n:
            if h is not None: 
                f,e=f-h[0],np.hypot(e,h[1])
                if not lev(f)>.5*lev(h[0]): continue
            p=prep(f,e)
            if not p or p[3]<7: continue
            a,b=rest(p[0],p[2],c['z']); D.append(a); G.append(b); I.append((c['id'],c['type'],c['z'],(t-c['t0'])*365.25,p[3]))
    for q in galaxies(): B.append(q[1]); BI.append(q[0])
    return dict(D=np.array(D),G=np.array(G),I=I,B=np.array(B),BI=BI)
def fit(d,e,g,T,drop=None):
    w=np.where(g,1/e**2,0); n=len(d); M,G,B=T['D'],T['G'],T['B']; kb=np.array([i!=drop for i in T['BI']]); B=B[kb]; RR=np.full((len(M),NZ),-9.); AA=np.zeros((len(M),NZ)); g0=-9.
    for s in range(NZ):
        a=M[:,NZ-s:NZ-s+n]; m=G[:,NZ-s:NZ-s+n]; b=B[:,NZ-s:NZ-s+n]; bw=(b*w).T; lap=(m*(w>0)).sum(1)/g.sum(); aa=(a*a)@w; ad=a@(w*d); dd=np.maximum(m@(w*d*d),1e-30); ab=a@bw; bb=np.maximum(m@(b*b*w).T,1e-30); bd=m@(b*w*d).T
        g0=max(g0,float(((np.maximum(b@(w*d),0)**2)/np.maximum((b*b)@w,1e-30)).max()/max((w*d*d).sum(),1e-30)))
        A=aa[:,None]; Y=ad[:,None]; det=np.maximum(A*bb-ab**2,1e-9*A*bb+1e-30); x=(Y*bb-bd*ab)/det; y=(A*bd-ab*Y)/det
        x1=np.clip(np.where(y<0,Y/np.maximum(A,1e-30),x),0,1.5); y1=np.clip(np.where(x<0,bd/bb,y),0,1.5); ex=(2*x1*Y+2*y1*bd-x1**2*A-y1**2*bb-2*x1*y1*ab)/dd[:,None]; j=ex.argmax(1); r=ex[np.arange(len(M)),j]*np.where(lap>.72,1,0)-.15*(1-np.clip(lap,0,1)); RR[:,s]=r; AA[:,s]=x1[np.arange(len(M)),j]
    return RR,AA,g0
def classify2(L,T,t0=None,skip=None,noise=0,rng=None,host=None):
    if t0 is not None:
        n,g=split(L,t0); h=gal(g)
    else: n,h=L,host
    S=[]
    for t,k,f,e in n:
        if h is not None:
            f,e=f-h[0],np.hypot(e,h[1])
            if not lev(f)>.3*lev(h[0]): continue
        if noise: s=lev(f)/noise*np.ones(len(f)); f=f+rng.normal(0,s); e=np.hypot(e,s)
        p=prep(f,e)
        if p and p[3]>=3: S.append((t,k)+p)
    if not S: return None
    use=sorted(S,key=lambda s:-s[5])[:3]; W=0; g0=0; ev=[i[0] for i in T['I']]; idx=defaultdict(list)
    for q,i in enumerate(ev):
        if i!=skip: idx[i].append(q)
    SR={i:np.zeros(NZ) for i in idx}; SA={i:np.zeros(NZ) for i in idx}; ty0={i[0]:i[1] for i in T['I']}
    for t,k,d,e,g,sn in use:   # one common shift for all spectra of the event
        R,A,gg=fit(d,e,g,T,skip); wt=min(sn,30.); W+=wt; g0+=wt*gg
        for i,q in idx.items(): j=R[q].argmax(0); SR[i]+=wt*R[q][j,np.arange(NZ)]; SA[i]+=wt*A[q][j,np.arange(NZ)]
    E={i:(SR[i].max(),np.expm1(SR[i].argmax()*.004)*W,SA[i][SR[i].argmax()],ty0[i]) for i in idx}
    Q=sorted(((v[0]/W,v[1]/W,v[2]/W,v[3]) for v in E.values()),key=lambda v:-v[0]); ty={}
    for k in('Ia','II','Ibc'): u=[q for q in Q if q[3]==k][:3]; ty[k]=(float(np.mean([q[0] for q in u])),float(np.median([q[1] for q in u])),float(np.std([q[1] for q in u])))
    o=sorted(ty,key=lambda k:-ty[k][0]); return dict(type=o[0],second=o[1],r=round(ty[o[0]][0],3),margin=round(ty[o[0]][0]-ty[o[1]][0],3),gain=round(ty[o[0]][0]-g0/W,3),gal=round(g0/W,3),z=round(ty[o[0]][1],3),zs=round(ty[o[0]][2],3),a=round(float(np.mean([q[2] for q in Q[:3]])),2),sn=round(use[0][5],1),nsp=len(use),allr={k:round(v[0],3) for k,v in ty.items()})
