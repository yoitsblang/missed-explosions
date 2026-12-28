# full light curve from the Chile telescope: every photo of a spot minus one photo from BEFORE the event, same program (sn/chance.py); brightness set with the Legacy Surveys catalogue stars in the same picture. c4.py <name> f=refyear ...  -> lc_<name>.json, lc_<name>_<f>.png
import sys,json,csv,os,urllib.request; sys.path.insert(0,'F:/Clusters/nova/sn'); import chance as C,noir,numpy as np,math; from PIL import Image
P='../../../../missed-explosions/supernovae/'; R={r['name']:r for f in('list.csv','small_galaxies.csv') for r in csv.DictReader(open(P+f,encoding='utf8'))}
n=sys.argv[1]; r=R[n]; ra,de=float(r['ra_deg']),float(r['dec_deg']); O=f'F:/Clusters/nova/chance/lc_{n}.json'; res=json.load(open(O)) if os.path.exists(O) else []
g=f'F:/Clusters/nova/chance/cat_{n}.json'; dd=.028; dr=dd/math.cos(math.radians(de))
if not os.path.exists(g): open(g,'wb').write(urllib.request.urlopen(urllib.request.Request(f'https://www.legacysurvey.org/viewer/ls-dr10/cat.json?ralo={ra-dr:.5f}&rahi={ra+dr:.5f}&declo={de-dd:.5f}&dechi={de+dd:.5f}',headers={'User-Agent':'research script'}),timeout=90).read())
K=json.load(open(g)); md=noir.find(ra,de); L=[e for e in C.page('n_'+n,ra,de) if 30<e['x']<2018 and 30<e['y']<4066]
print(n,'catalogue',len(K['rd']),K['sourcetype'][:5],list(K['fluxes'][0]) if K['fluxes'] else '')
def zero(I,h,x,y,f):
    from math import hypot; a=C.stars(I); z=[]; 
    # catalogue place -> pixel by local affine: DECam chips are turned by 90 deg; use the header matrix
    M=np.array([[h['CD1_1'],h['CD1_2']],[h['CD2_1'],h['CD2_2']]]); iM=np.linalg.inv(M); T=[]
    for (u,v),t,fl in zip(K['rd'],K['sourcetype'],K['fluxes']):
        q=fl.get(f,0) or 0
        if t!='PSF' or q<4 or q>400: continue
        p=iM@np.array([(u-ra)*math.cos(math.radians(de)),v-de]); T.append((x+p[0],y+p[1],q))
    for X,Y,q in T:
        d=np.hypot(a[:,0]-X,a[:,1]-Y); k=d.argmin()
        if d[k]<5 and a[k,4]<25000: c=C.phot(I,a[k,0],a[k,1]); z.append(22.5-2.5*math.log10(q)+2.5*math.log10(max(c,1)))
    z=np.array(z); return (float(np.median(z)),float(1.48*np.median(abs(z-np.median(z)))),len(z)) if len(z)>2 else (float('nan'),0,len(z))
import fz
def full(e):
    A=C.cut(e,md[e['file']]['md5sum'],ra,de); p=noir.chip(md[e['file']]['md5sum'],e['h']); b,H=fz.hdus(p); return A,H[-1][0]
for a in sys.argv[2:]:
    f,y=a.split('='); y=float(y); W=[e for e in L if e['f']==f and e['file'] in md]; b=min(W,key=lambda e:(abs(e['yr']-y)>.004,-e['t'])); B,_=full(b); done={(q['f'],q['e']) for q in res}
    for e in sorted(W,key=lambda e:e['yr']):
        if e is b or (f,e['e']) in done: continue
        try:
            A,h=full(e); Z,U,V,q,M=C.diff(A[0],B[0],A[1:3],B[1:3]); fl,s,off=C.measure(Z,A[1],A[2],M); zp,sc,nz=zero(U,h,A[1],A[2],f)
            d=dict(f=f,e=e['e'],t=e['t'],yr=round(e['yr'],4),ref=round(b['yr'],3),snr=round(fl/s,1),flux=round(fl),err=round(s),off=[round(v*.263,2) for v in off],n=q['n'],zp=round(zp,3),zps=round(sc,3),nz=nz,mag=round(zp-2.5*math.log10(fl),2) if fl>5*s else None,lim=round(zp-2.5*math.log10(5*s),2)); res.append(d); print(d,flush=True); json.dump(res,open(O,'w'))
            k=30; x,yy=int(round(A[1])),int(round(A[2])); T=[]; s0=1.48*np.median(abs(Z[np.isfinite(Z)]))
            for I in(U,V,Z): c=np.nan_to_num(I[yy-k:yy+k+1,x-k:x+k+1]); T.append(np.clip((c+3*s0)/(28*s0),0,1)**.6*255)
            Image.fromarray(np.hstack([np.pad(t,2,constant_values=255) for t in T]).astype('uint8')).resize((780,260),0).save(f'F:/Clusters/nova/chance/lc_{n}_{f}_{e["yr"]:.3f}.png')
        except Exception as x: print(f,round(e['yr'],3),repr(x)[:140],flush=True)
