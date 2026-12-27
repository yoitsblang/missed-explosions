# second telescope for the odd asteroids: ZTF brightness through Fink, same law, compared with matched ordinary asteroids
import numpy as np,json,urllib.request,os,time
from s2a import fit
O=np.load('s2_all.npy');n0,e0,n2,e2=O[:,4],O[:,5],O[:,8],O[:,9];h1,h2,p=O[:,16],O[:,18],O[:,20];C=[]
for sg in(-1,1):
    k=(sg*(n0-2)>5*e0)&(sg*(n0-2)>.5)&(sg*(n2-2)>5*e2)&(sg*(n2-2)>.5)&(sg*(h1-2)>.5)&(sg*(h2-2)>.5)&(sg*(p-2)>.5);C+=[(int(a),sg) for a in O[k,0]]
rng=np.random.default_rng(3);bad={c[0] for c in C};D=[]
x=lambda o:np.array([o[2],o[3],o[22]])
ok=np.array([o for o in O if o[0] not in bad and abs(o[8]-2)<2*o[9] and o[9]<.4])
for c,_ in list(C):
    o=O[O[:,0]==c][0];d=np.abs(ok[:,[2,3,22]]-x(o))/[.1,.1,.4];j=np.argsort(d.sum(1))[0];D.append((int(ok[j,0]),0));ok=np.delete(ok,j,0)
def get(n):
    f=f'fk/{n}.json'
    if os.path.exists(f): return json.load(open(f))
    for k in range(3):
        try:
            q=json.dumps({'n_or_d':str(n),'withEphem':True,'output-format':'json'}).encode()
            d=json.load(urllib.request.urlopen(urllib.request.Request('https://api.ztf.fink-portal.org/api/v1/sso',data=q,headers={'Content-Type':'application/json','User-Agent':'research script'}),timeout=100));d=[{k:z.get(k) for k in('i:jd','i:magpsf','i:fid','i:sigmapsf','i:ssdistnr','Dhelio','Dobs','Phase','px_ec','py_ec')} for z in d];json.dump(d,open(f,'w'));return d
        except Exception as e: print(n,'R',str(e)[:100]);time.sleep(5)
R=[]
for c,sg in C+D:
    d=get(c)
    if not d or len(d)<25: print(c,sg,'too few',len(d or []));continue
    t,m,b,r,dl,ph=[np.array([np.nan if z.get(k) is None else z.get(k) for z in d],float) for k in('i:jd','i:magpsf','i:fid','Dhelio','Dobs','Phase')]
    lam=np.arctan2([z.get('py_ec') or np.nan for z in d],[z.get('px_ec') or np.nan for z in d]);g=np.isfinite(m*r*dl*ph)&(ph>3)&(b<3);
    if g.sum()<20: print(c,sg,'few',g.sum());continue
    y=(m-5*np.log10(r*dl))[g];f=b[g]-1.5;lr=np.log10(r[g]);
    # filter colour first, then the same law
    from numpy.linalg import lstsq
    X0=np.stack([np.ones(g.sum()),f,ph[g],lr-lr.mean()],1);w=np.ones(g.sum())
    for _ in range(15): co=lstsq(X0*w[:,None],y*w,rcond=None)[0];z=np.abs(y-X0@co)/.15;w=np.sqrt(np.where(z>1,1/z,1))
    y=y-co[1]*f;o=O[O[:,0]==c][0];q=[c,sg,int(g.sum()),r[g].min(),r[g].max(),o[8],o[9],o[12],o[13]]
    for tm in(0,1,2):
        a,e,s=fit(lr-lr.mean(),ph[g],lam[g],y,tm);q+=[2-a[2],e[2],s]
    R.append(q)
R=np.array(R);np.save('s2f.npy',R)
for q in R[np.argsort(-R[:,1],kind='stable')]: print(f'{int(q[0]):6d} {int(q[1]):+d} n{int(q[2]):4d} r {q[3]:.2f}-{q[4]:.2f} Gaia n2 {q[5]:.2f}±{q[6]:.2f} n4 {q[7]:.2f}±{q[8]:.2f} | ZTF n0 {q[9]:.2f}±{q[10]:.2f} n2 {q[12]:.2f}±{q[13]:.2f} n4 {q[15]:.2f}±{q[16]:.2f} scatter {q[11]:.2f}')
