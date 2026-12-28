# second witness TESS: is Gaia's beat there? up to 3 sectors, 3x3 pixels, background and slow drift out; swing at Gaia's beat against 400 other beats. -> g2t.jsonl
import json,io,zipfile,urllib.request,os,time,sys,numpy as np;  H=os.getcwd(); os.chdir('edge'); from tess import sectors,UA; os.chdir(H); from astropy.io import fits; from concurrent.futures import ThreadPoolExecutor as T
L=[json.loads(l) for l in open('s1.jsonl')]; K=json.load(open('kw.json')); C=[r for r in L if 'P' in r and r['lfap']<-6 and r['A_g']>=.01 and r['G']<17.6 and r['P']<40]
C.sort(key=lambda r:r['G']); done={json.loads(l)['id'] for l in open('g2t.jsonl')} if os.path.exists('g2t.jsonl') else set()
def SE(r):
    h=os.getcwd()
    return sectors('wd'+r['id'],r['ra'],r['dec'])
def cut(r,s):
    b=urllib.request.urlopen(urllib.request.Request(f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={r['ra']:.5f}&dec={r['dec']:.5f}&y=11&x=11&units=px&sector={s}",headers=UA),timeout=100).read()
    z=zipfile.ZipFile(io.BytesIO(b)); d=fits.open(io.BytesIO(z.read(z.namelist()[0])))[1].data; F=d['FLUX'].astype(float); t=d['TIME'].astype(float); q=d['QUALITY']; ok=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2)); F=F[ok]; t=t[ok]
    m=np.median(F,0); low=m<np.percentile(m,30); bg=np.median(F[:,low],1); f=F[:,4:7,4:7].sum((1,2))-9*bg; med=np.median(f)
    g=np.r_[True,np.diff(t)>.5].cumsum(); o=np.zeros(len(f))
    for k in np.unique(g):
        i=g==k; 
        if i.sum()<60: o[i]=np.nan; continue
        x=t[i]-t[i].mean(); X=np.stack([np.ones(len(x)),x,x*x,x**3,bg[i]-np.median(bg[i])],1); y=f[i].copy(); w=np.ones(len(y))
        for _ in range(4): c,*_=np.linalg.lstsq(X*w[:,None],y*w,rcond=None); r_=y-X@c; s_=1.48*np.median(abs(r_))+1e-9; w=1/np.sqrt(1+(r_/2/s_)**2)
        o[i]=r_; o[i][abs(r_)>4*s_]=np.nan; o[np.where(i)[0][abs(r_)>4*s_]]=np.nan
    k=np.isfinite(o); return t[k],o[k],med
def one(r):
    try:
        S=SE(r); S=[s if isinstance(s,int) else s[0] for s in S]; S=S[-3:]; tt,yy=[],[]; 
        for s in S:
            try: t,y,m=cut(r,s)
            except Exception: continue
            if len(t)>500: tt.append(t); yy.append(y/(1.48*np.median(abs(y))+1e-9)); 
        if not tt: return dict(id=r['id'],wd=r['wd'],err='no data')
        f0=r['f']; 
        def pw(f):
            p=0
            for t,y in zip(tt,yy): 
                X=np.stack([np.cos(2*np.pi*f*t),np.sin(2*np.pi*f*t)],1); c,*_=np.linalg.lstsq(X,y,rcond=None); p+=((X@c)**2).sum()/ (y@y)*len(y)
            return p
        T_=26.; p0=max(pw(f0+q/T_) for q in(-.25,0,.25)); rng=np.random.default_rng(4); fr=f0*rng.uniform(.45,2.2,900); fr=fr[(abs(fr-f0)>1.5/T_)&(abs(fr-2*f0)>1.5/T_)&(abs(fr-f0/2)>1.5/T_)][:400]; v=np.array([pw(f) for f in fr]); ph=pw(f0/2); pd=pw(2*f0)
        return dict(id=r['id'],wd=r['wd'],G=r['G'],P=r['P'],A=r['A_g'],ns=len(tt),p=round(p0,1),med=round(float(np.median(v)),1),mx=round(float(v.max()),1),rank=round(float((v>=p0).mean()),4),half=round(ph,1),dbl=round(pd,1),known=bool(K.get(r['id'],{}).get('B/vsx/vsx') and K[r['id']]['B/vsx/vsx'][2]))
    except Exception as e: return dict(id=r['id'],wd=r['wd'],err=repr(e)[:80])
W=[r for r in C if r['id'] not in done]; print(len(W),flush=True)
with T(3) as p:
    for o in p.map(one,W): open('g2t.jsonl','a').write(json.dumps(o)+'\n')
print('END')
