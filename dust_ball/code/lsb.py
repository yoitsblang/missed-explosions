import csv,json,math,os,sys,time,io,urllib.request,urllib.parse,numpy as np; from astropy.io import fits
f=float; L=list(csv.DictReader(open('scan/neb5.csv'))); O='lsb.jsonl'; done={json.loads(l)['k'] for l in open(O)} if os.path.exists(O) else set()
def ok(z):
    m=max(f(z['dG']),f(z['dB'])); return f(z['z'])>=8 and f(z['R'])>=14 and f(z['pk'])<235 and m>=5 and .3<=f(z['dR'])/m<=1.2 and f(z['lo'])>.4 and f(z['ho'])<.45 and f(z['hal'])==0
G=sorted([z for z in L if ok(z)],key=lambda z:-f(z['z'])); K=[]
for z in G:
    if not any(math.hypot((f(z['ra'])-f(q['ra']))*math.cos(math.radians(f(z['dec']))),f(z['dec'])-f(q['dec']))*3600<f(q['R']) for q in K): K.append(z)
print(len(G),'->',len(K),flush=True); N=700; y,x=np.mgrid[:N,:N]
def get(ra,de,h):
    u='https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=h,width=N,height=N,fov=.1944,projection='TAN',coordsys='icrs',ra=ra,dec=de,format='fits'))
    for k in range(3):
        try: return np.squeeze(fits.getdata(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=100).read()))).astype(float)
        except Exception as e: time.sleep(5)
    return None
for z in K:
    k=z['ra']+','+z['dec']
    if k in done: continue
    ra,de=f(z['ra']),f(z['dec']); R=f(z['R'])*1.05; r=dict(k=k,z=f(z['z']),R=f(z['R']),dR=f(z['dR']),dG=f(z['dG']),dB=f(z['dB']),pk=f(z['pk'])); E={}
    P=np.random.default_rng(1).uniform(80+R,N-80-R,(300,2)); P=P[np.hypot(P[:,0]-N/2,P[:,1]-N/2)>R*2+50]
    for n,h in(('b','CDS/P/DSS2/blue'),('r','CDS/P/DSS2/red')):
        d=get(ra,de,h)
        if d is None: r[n]='fault'; continue
        m=np.nanmedian(d); s=1.48*np.nanmedian(abs(d-m)); M=~np.isfinite(d)|(np.nan_to_num(d,nan=9e9)>m+2.5*s)
        for _ in range(2): M=M|np.roll(M,1,0)|np.roll(M,-1,0)|np.roll(M,1,1)|np.roll(M,-1,1)
        def ex(cx,cy):
            w=int(R*1.7+45); a,b,c,e=max(0,int(cy)-w),int(cy)+w,max(0,int(cx)-w),int(cx)+w; D,Q=d[a:b,c:e],M[a:b,c:e]; q=np.hypot(x[a:b,c:e]-cx,y[a:b,c:e]-cy); i=(q<R)&~Q; o=(q>R*1.6)&(q<R*1.6+30)&~Q
            return D[i].mean()-D[o].mean() if i.sum()>40 and o.sum()>150 else np.nan
        e0=ex((N-1)/2,(N-1)/2); v=np.array([ex(*p) for p in P]); v0=np.nanmedian(v); sd=1.48*np.nanmedian(abs(v-v0)); r[n]=round(float((e0-v0)/sd),1); E[n]=(e0,v)
    if len(E)==2: r['frac']=round(float(np.nanmean((E['b'][1]>=E['b'][0])&(E['r'][1]>=E['r'][0]))),4)
    open(O,'a').write(json.dumps(r)+'\n')
    if len(E)==2 and r['b']>0 and r['r']>0 and math.hypot(r['b'],r['r'])>6 and r['frac']<=.01: print('PASS',r,flush=True)
print('END')
