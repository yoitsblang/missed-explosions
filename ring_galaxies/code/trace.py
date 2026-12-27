# follow a faint ring freely (radius = smooth curve of the angle), then ask how often empty sky or other galaxies give the same
import sys,json,numpy as np; from astropy.io import fits
f=sys.argv[1]; rlo,rhi=float(sys.argv[2]),float(sys.argv[3]); D=fits.getdata(f).astype(float); P=.262; n=D.shape[1]; NA,DR=36,.8; NR=int(48/DR)
S=0
for k in (0,1): v=D[k][D[k]!=0]; m=np.median(v); s=1.4826*np.median(abs(v-m)); S=S+(D[k]-m)/s/2**.5
def polar(cx,cy):
    h=int(48/P)+2; a,b=int(round(cy)),int(round(cx)); 
    if a-h<0 or b-h<0 or a+h>=n or b+h>=n: return None
    s=S[a-h:a+h+1,b-h:b+h+1]; Y,X=np.mgrid[-h:h+1,-h:h+1]; x,y=(X-(cx-b))*P,(Y-(cy-a))*P; R=np.hypot(x,y); M=np.zeros(s.shape,bool)
    for q in np.arange(2,48,1.):
        m=(R>=q)&(R<q+1); w=s[m]; md=np.median(w); M[m]=w>md+4*max(1,1.4826*np.median(abs(w-md)))
    K=M.copy()
    for i in range(-2,3):
        for j in range(-2,3): K|=np.roll(np.roll(M,i,0),j,1)
    A=((np.degrees(np.arctan2(y,x))+360)%360//(360/NA)).astype(int)%NA; J=(R/DR).astype(int); ok=(J<NR)&~K; idx=(A*NR+J)[ok]; N=np.bincount(idx,minlength=NA*NR).reshape(NA,NR); T=np.bincount(idx,s[ok],NA*NR).reshape(NA,NR); return T,N
th=np.radians((np.arange(NA)+.5)*360/NA); B=np.array([np.ones(NA),np.cos(th),np.sin(th),np.cos(2*th),np.sin(2*th),np.cos(3*th),np.sin(3*th)]); LIM=np.array([0,.15,.15,.3,.3,.1,.1])
def score(p,T,N,full=False):
    r=p[0]*(1+p[1:]@B[1:]); C=np.concatenate([np.zeros((NA,1)),np.cumsum(T,1)],1); Q=np.concatenate([np.zeros((NA,1)),np.cumsum(N,1)],1); i=np.arange(NA)
    def seg(a,b): a=np.clip((r*a/DR).round().astype(int),0,NR-1); b=np.clip((r*b/DR).round().astype(int),a+1,NR); return C[i,b]-C[i,a],Q[i,b]-Q[i,a]
    (t1,n1),(t0,n0),(t2,n2)=seg(.92,1.08),seg(.55,.8),seg(1.22,1.45)
    g=lambda x:x.reshape(12,3).sum(1); t1,n1,t0,n0,t2,n2=map(g,(t1,n1,t0,n0,t2,n2)); m1,m0,m2=t1/np.maximum(n1,1),t0/np.maximum(n0,1),t2/np.maximum(n2,1); a,b=m1-m0,m1-m2; z=np.minimum(a,b); z=np.where((n1<15)|(n0<15)|(n2<15),0,z); v=np.clip(z,-1,.8).mean()
    return (v,a,b,r,n1,n0,n2) if full else v
def fit(T,N,rng,it=2600):
    best=(-9,None)
    for i in range(it):
        if i<900: p=np.r_[rng.uniform(rlo,rhi),rng.uniform(-1,1,6)*LIM[1:]]
        else: w=.25 if i<1900 else .06; p=best[1]+rng.normal(size=7)*w*np.r_[4,LIM[1:]]; p[0]=np.clip(p[0],rlo,rhi); p[1:]=np.clip(p[1:],-LIM[1:],LIM[1:])
        v=score(p,T,N)
        if v>best[0]: best=(v,p)
    return best
rng=np.random.default_rng(3); c=(n-1)/2; T,N=polar(c,c); bs=max((fit(T,N,rng) for _ in range(3)),key=lambda z:z[0]); v,a,b,r,n1,n0,n2=score(bs[1],T,N,True)
print('RING score %.3f'%v,'radius per 10 deg:',np.round(r,1)); e=lambda x,y:np.sqrt(1/x+1/y)*1.5; print('over gap (sigma)',np.round(a/e(n1,n0),1)); print('over outside (sigma)',np.round(b/e(n1,n2),1)); print('mean r %.1f min %.1f max %.1f'%(r.mean(),r.min(),r.max()))
json.dump(dict(score=v,r=r.tolist()),open(f.replace('.fits','_ring.json'),'w'))
# controls 1: empty and ordinary places; controls 2: on the peaks of other bright galaxies/stars in the field
G=[]
while len(G)<80:
    x,y=rng.uniform(190,n-190,2)
    if np.hypot(x-c,y-c)*P<70: continue
    q=polar(x,y)
    if q: G.append(fit(*q,rng)[0])
G=np.sort(G); print('80 random places: median %.3f, best five'%np.median(G),np.round(G[-5:],3),' at least as good:',int((G>=v).sum()))
L=S[190:n-190,190:n-190]; H=[]; Z=L.copy()
while len(H)<40:
    a0,b0=np.unravel_index(Z.argmax(),Z.shape); pk=Z[a0,b0]
    if pk<15: break
    Z[max(0,a0-40):a0+41,max(0,b0-40):b0+41]=-9; x,y=b0+190,a0+190
    if np.hypot(x-c,y-c)*P<30: continue
    q=polar(x,y); H.append((fit(*q,rng)[0],x,y))
H.sort(); print(len(H),'bright objects: median %.3f best three'%np.median([h[0] for h in H]),[(round(h[0],3),h[1],h[2]) for h in H[-3:]],' at least as good:',sum(h[0]>=v for h in H))
