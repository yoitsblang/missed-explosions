# subtract later pictures from pictures taken at the flare: one sharp dot = a new star.  diff.one(name,ra,dec,filter,field or None,tp) -> dict, pictures -> df/<name>.npz
import sys,os,json,time,csv,io,math,numpy as np; sys.path.append('F:/Clusters/nova/sn'); from ztfpic import cut,op,B
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.optimize import curve_fit
P='F:/Clusters/nova/holes/'; os.makedirs(P+'df',exist_ok=True)
def meta(a,d,fl,lo,hi,fd):
    s=op(f"{B}search/ztf/products/sci?POS={a},{d}&WHERE=filtercode='{fl}'+AND+seeing<3.2+AND+obsjd>{lo+2400000.5}+AND+obsjd<{hi+2400000.5}"+(f"+AND+field={fd}" if fd else '')+"&COLUMNS=field,ccdid,qid,filtercode,filefracday,obsjd,obsdate,maglimit,seeing&ct=csv",60); return list(csv.DictReader(io.StringIO(s.decode()))) if s else []
def grab(S,a,d,n):
    I=[]
    for z in sorted(S,key=lambda z:-float(z['maglimit']))[:n]:
        k=z['filefracday']; x=cut(f"sci/{k[:4]}/{k[4:8]}/{k[8:]}/ztf_{k}_{int(z['field']):06d}_{z['filtercode']}_c{int(z['ccdid']):02d}_o_q{z['qid']}_sciimg.fits",a,d)
        if x: I.append((x,z['obsdate'][:10],float(z['seeing'])))
    return I
def plane(I,M,U,V):
    L=[]
    for (h,m,x,y,M2),dt,se in I:
        T=np.linalg.solve(M2,M); W=np.tensordot(T,np.array([U,V]),1); L.append((map_coordinates(m,[y+W[1],x+W[0]],order=3,mode='nearest')-np.median(m))*10**(-.4*(float(h['MAGZP'])-25)))
    return np.median(L,0),float(np.median([i[2] for i in I]))
def g2(X,A,x,y,s,c): return (A*np.exp(-((X[0]-x)**2+(X[1]-y)**2)/2/s**2)+c).ravel()
def one(n,a,d,fl,fd,tp,k=4):
    f=P+f'df/{n}.json'
    if os.path.exists(f): return json.load(open(f))
    for fd2,x0,x1,y1 in((fd,5,9,1100),(None,9,16,1600),(None,14,40,2600)):   # one question for both dates, sorted out here
        A=meta(a,d,fl,tp-x0,tp+y1,fd2); j=lambda z:float(z['obsjd'])-2400000.5; E=[z for z in A if j(z)<tp+x1]; Lt=[z for z in A if j(z)>tp+420]
        if len(E)>=2 and len(Lt)>=3: break
    if len(E)<2 or len(Lt)<3: r=dict(k='too few pictures',e=len(E),l=len(Lt)); json.dump(r,open(f,'w')); return r
    a1=grab(E,a,d,k); se=np.median([i[2] for i in a1]) if a1 else 2; Lt=sorted(Lt,key=lambda z:abs(float(z['seeing'])-se))[:max(k*4,12)]; a2=grab(Lt,a,d,k+1)
    if len(a1)<2 or len(a2)<3: return dict(k='download failed')
    M=a1[0][0][4]; g=np.arange(-20,21); U,V=np.meshgrid(g,g); p1,s1=plane(a1,M,U,V); p2,s2=plane(a2,M,U,V); px=math.sqrt(abs(np.linalg.det(M)))*3600
    if s1<s2: p1c,p2c=gaussian_filter(p1,math.sqrt(s2**2-s1**2)/2.355/px),p2
    else: p1c,p2c=p1,gaussian_filter(p2,math.sqrt(s1**2-s2**2)/2.355/px)
    D=p1c-p2c; far=(U**2+V**2>8**2); sm=gaussian_filter(D,1); rms=1.48*np.median(abs(sm[far]-np.median(sm[far]))); c=U**2+V**2<=5**2; i=np.argmax(np.where(c,sm,-9e9)); r=dict(k='ok',sn=round(float(sm.flat[i]/rms),1),ne=len(a1),nl=len(a2),de=[x[1] for x in a1],dl=[x[1] for x in a2],s1=s1,s2=s2,neg=round(float(-np.min(np.where(c,sm,9e9))/rms),1))
    def cen(Z,x0,y0):
        w=(U-x0)**2+(V-y0)**2<=4.5**2
        try: p,_=curve_fit(lambda X,A,x,y,s,q:A*np.exp(-((X[0]-x)**2+(X[1]-y)**2)/2/s**2)+q,(U[w],V[w]),Z[w],p0=(Z[w].max(),x0,y0,1.1,0),maxfev=3000); return p
        except Exception: return None
    q=cen(D,U.flat[i],V.flat[i]); h=cen(p2c,0,0)
    if q is not None: o=M@np.array([q[1],q[2]])*3600; r.update(e=round(float(o[0]),2),n=round(float(o[1]),2),fw=round(abs(float(q[3]))*2.355*px,2),flux=round(float(q[0]*2*math.pi*q[3]**2),1)); r['mag']=round(25-2.5*math.log10(max(r['flux'],1e-3)),2)
    if q is not None and h is not None: o2=M@np.array([q[1]-h[1],q[2]-h[2]])*3600; r['core']=round(float(math.hypot(*o2)),2); r['err']=round(max(.08,.45*max(s1,s2)/max(r['sn'],1)),2)
    np.savez(P+f'df/{n}.npz',a=p1c,b=p2c,d=D,cd=M); json.dump(r,open(f,'w')); return r
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor as TP
    O={o['id']:o for o in json.load(open(P+'sr/pool.json'))}; R=json.load(open(P+'sr/shape.json')); t0=time.time(); C=[i for i in json.load(open(P+'sr/cand.json')) if not os.path.exists(P+f'df/{i}.json')]; BR=json.load(open(P+'sr/brt.json')); C=[i for i in C if i in BR and not any(b[0]<10.5 for b in BR[i])]; EY=json.load(open(P+'sr/eye.json')); import brt; C=[i for i in C if EY.get(i,'ok')=='ok' and not (O[i]['T']==6 and brt.ghost(BR[i]))]; C.sort(key=lambda i:(i not in EY,any(b[0]<12 for b in BR[i]),O[i]['T'],-(R[i].get('sn') or 0))); print('to do',len(C),flush=True)   # nothing within 40" of a star brighter than 10.5: its glare makes false flares
    def f(i):
        if time.time()-t0>float(sys.argv[1]): return
        r=R[i]
        try: x=one(i,O[i]['ra'],O[i]['dec'],r['f'],r['field'],r['tp'])
        except Exception as e: x=repr(e)[:150]
        print(i,x if isinstance(x,str) else {k:x.get(k) for k in('k','sn','neg','fw','mag','core','err','ne','nl')},r['mp'],round(time.time()-t0),'s',flush=True)
    with TP(2) as p: list(p.map(f,C))
    print('END',flush=True)
