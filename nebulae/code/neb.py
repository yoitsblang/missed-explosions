# blue or green glow between the stars in the DECaPS2 colour map (HiPS order 8, 1.6"/px): takes the faintest third of every 4x4 block, so stars drop out
import sys,math,time,json,os,csv; sys.path.insert(0,'.'); import numpy as np, hips; from hips import face,spread
from scipy import ndimage as nd
from scipy.signal import fftconvolve as fc
hips.BASE='/DECaPS/DR2/CDS_P_DECaPS_DR2_color'; ST=1.6; O=8; BL=4
def patch(ra0,dec0,w=.5,mar=100/3600):
    n=int((w+2*mar)*3600/ST)//BL*BL; g=(np.arange(n)-(n-1)/2)*ST/3600; dx,dy=np.meshgrid(-g,-g); d=dec0+dy; r=ra0+dx/np.cos(np.radians(d)); F,X,Y=face(r.ravel(),np.clip(d.ravel(),-90,90),O+9)
    P=(F<<(2*O))+spread(X>>9)+(spread(Y>>9)<<1); u=np.unique(P); hips.pre(O,u); out=np.zeros((len(P),4),np.uint8)
    for p in u:
        a=hips.tile(O,int(p)); s=P==p
        if a is not None: out[s]=a[X[s]&511,Y[s]&511]
    out=out.reshape(n,n,4); return out[...,:3],out[...,3]>0,r,d
def disc(R):
    k=int(math.ceil(R)); y,x=np.mgrid[-k:k+1,-k:k+1]; a=(np.hypot(x,y)<=R+.2).astype(np.float32); return a/a.sum()
def ann(a,b):
    k=int(math.ceil(b)); y,x=np.mgrid[-k:k+1,-k:k+1]; q=np.hypot(x,y); a=((q>a)&(q<=b)).astype(np.float32); return a/a.sum()
RS=(1.2,2.2,3.6,5.5,8.)
KE=[(R,disc(R),ann(R+1.5,R*1.6+4)) for R in RS]
def floor_(c,m):
    n=len(c)//BL; f=c.astype(np.float32).reshape(n,BL,n,BL,3).transpose(0,2,1,3,4).reshape(n,n,BL*BL,3); I=f.sum(3); o=np.argsort(I,2)[:,:,:6]; V=np.take_along_axis(f,o[...,None],2).mean(2); M=m.reshape(n,BL,n,BL).transpose(0,2,1,3).reshape(n,n,-1).all(2); S=(c.max(2)>=250).reshape(n,BL,n,BL).transpose(0,2,1,3).reshape(n,n,-1).mean(2); return V,M,S
def find(c,m,r,d,thr=5.):
    V,M,S=floor_(c,m); n=len(V)
    if M.mean()<.3: return []
    R,G,B=V[...,0],V[...,1],V[...,2]; out=[]; good=M.copy(); W=nd.uniform_filter(M.astype(np.float32),25)
    for nm,X in (('b',B),('g',G)):
        k=float(np.median(X[M]/np.maximum(R[M],3))); E=X-k*R; med=float(np.median(E[M])); E=np.where(M,E-med,0); E=np.clip(E,-25,25); w=M.astype(np.float32)
        for Rr,D,A in KE:
            a=fc(E,D,'same')/np.maximum(fc(w,D,'same'),.3); b=fc(E,A,'same')/np.maximum(fc(w,A,'same'),.3); Z=a-b; ok=(fc(w,A,'same')>.8)&(fc(w,D,'same')>.95); q=Z[ok]
            if len(q)<500: continue
            sd=max(1.4826*np.median(abs(q-np.median(q))),.15); Z=np.where(ok,(Z-np.median(q))/sd,0); mx=nd.maximum_filter(Z,int(2*Rr)+3)
            for y,x in zip(*np.nonzero((Z==mx)&(Z>thr))): out.append((float(Z[y,x]),nm,Rr*BL*ST,y,x,float(a[y,x]-b[y,x]),float(S[max(0,y-2):y+3,max(0,x-2):x+3].mean())))
    out.sort(reverse=True); K=[]
    for o in out:
        if all(math.hypot(o[3]-k[3],o[4]-k[4])*BL*ST>max(o[2],k[2])+8 for k in K): K.append(o)
    s=BL//2; return [dict(ra=round(float(r[o[3]*BL+s,o[4]*BL+s])%360,5),dec=round(float(d[o[3]*BL+s,o[4]*BL+s]),5),z=round(o[0],1),band=o[1],R=round(o[2],1),amp=round(o[5],1),sat=round(o[6],2)) for o in K]
if __name__=='__main__':
    K=[k for k in json.load(open('known.json')) if 5<abs(k[5])<10.2 and 9<=k[3]<=90 and k[2]<-25 and (k[4]<6 or k[4]>236)]; print(len(K),'known'); f=open('bench.csv','w'); hit={5:0,6:0,8:0}; N=0
    for k in K:
        c,m,r,d=patch(k[1],k[2],w=.2); 
        if m[len(m)//2-20:len(m)//2+20,len(m)//2-20:len(m)//2+20].mean()<.95: continue
        N+=1; L=find(c,m,r,d); Q=[z for z in L if math.hypot((z['ra']-k[1])*math.cos(math.radians(k[2])),z['dec']-k[2])*3600<max(12,k[3]*.6)]; v=max([z['z'] for z in Q],default=0)
        for t in hit: hit[t]+=v>=t
        f.write(','.join(map(str,(k[0],k[1],k[2],k[3],k[4],k[5],v,Q[0]['band'] if Q else '',Q[0]['R'] if Q else '')))+'\n'); f.flush()
    print('in the map',N,'found at z>=',hit); rng=np.random.default_rng(1); F={5:0,6:0,8:0}; T=time.time(); n=0; import look2g
    while n<30:
        l,b=rng.uniform(240,360),rng.choice([-1,1])*rng.uniform(5.3,9.7); a,dd=look2g.eq(l,b); c,m,r,d=patch(a,dd)
        if m.mean()<.9: continue
        n+=1; L=find(c,m,r,d)
        for t in F: F[t]+=sum(z['z']>=t for z in L)
    print('random patches',n,'spots per patch',{t:round(F[t]/n,2) for t in F},'s per patch',round((time.time()-T)/n,2),hips.stat)
