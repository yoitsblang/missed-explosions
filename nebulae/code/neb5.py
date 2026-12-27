# third version: star mask, direction test on single pixels (works for small shells), star-colour test against picture seams with a missing filter
import neb,look2g,hips,math,json,time,sys,os,numpy as np; from neb import patch,BL,ST,KE,fc,nd
def stars(c,m,hi=170):
    I=c.astype(np.float32).mean(2); L,n=nd.label(I>hi); d=np.zeros(I.shape,bool); big=[]
    if n:
        A=np.bincount(L.ravel())[1:]; C=np.array(nd.center_of_mass(L>0,L,range(1,n+1))).reshape(-1,2); a0=np.minimum(np.ceil(np.sqrt(A/math.pi)),25)
        for a in np.unique(a0):
            p=np.ones(I.shape,bool); q=np.round(C[a0==a]).astype(int); p[q[:,0],q[:,1]]=False; d|=nd.distance_transform_edt(p)<=(1.5+1.6*a if a<5 else 3.2*a)
        big=[(y,x,a) for (y,x),a in zip(C,a0) if a>=5]
    return I,d,big,([(y,x,a) for (y,x),a in zip(C,a0)] if n else [])
def find(c,m,r,d,thr=5.):
    I,sm,big,allst=stars(c,m); ok=m&~sm; k=len(c)//BL; g=lambda a:a.reshape(k,BL,k,BL,*a.shape[2:]).swapaxes(1,2).reshape(k,k,BL*BL,*a.shape[2:]); f=c.astype(np.float32); F=g(f); J=np.where(g(ok),F.sum(3),1e6); o=np.argsort(J,2)[:,:,:5]; V=np.take_along_axis(F,o[...,None],2).mean(2); M=g(ok).sum(2)>=5
    if M.mean()<.15: return []
    w=M.astype(np.float32); out=[]; R=V[...,0]; st=m&(I>70); q=st&(f.min(2)>=0); base=[float(np.median((f[...,j][q]+5)/(f[...,0][q]+5))) for j in (2,1)]
    for bi,nm,ch in ((0,'b',2),(1,'g',1)):
        X=V[...,ch]; kk=float(np.median(X[M]/np.maximum(R[M],3))); E=X-kk*R; e0=float(np.median(E[M])); E=np.where(M,np.clip(E-e0,-25,25),0); P=np.clip(f[...,ch]-kk*f[...,0]-e0,-60,60)
        for Rr,D,A in KE:
            wd,wa=fc(w,D,'same'),fc(w,A,'same'); Z=fc(E,D,'same')/np.maximum(wd,.1)-fc(E,A,'same')/np.maximum(wa,.1); u=(wa>.35)&(wd>.3); z=Z[u]
            if len(z)<500: continue
            z0=np.median(z); sd=max(1.4826*np.median(abs(z-z0)),.12); S=np.where(u,(Z-z0)/sd,0); mx=nd.maximum_filter(S,int(2*Rr)+3)
            for y,x in zip(*np.nonzero((S==mx)&(S>thr))): out.append((float(S[y,x]),nm,Rr,y,x,P,bi,ch))
    out.sort(key=lambda t:-t[0]); K=[]; N=len(c)
    for S,nm,Rr,y,x,P,bi,ch in out:
        if any(math.hypot(y-q['y'],x-q['x'])*BL*ST<=max(Rr*BL*ST,q['R'])+8 for q in K): continue
        cy,cx=y*BL+BL//2,x*BL+BL//2; r0,r1,r2=Rr*BL,(Rr+1.5)*BL,(Rr*1.6+4)*BL; h=int(r2)+1; ys,xs=slice(max(0,cy-h),min(N,cy+h+1)),slice(max(0,cx-h),min(N,cx+h+1)); yy,xx=np.mgrid[ys,xs]; yy=yy-cy; xx=xx-cx; q=np.hypot(yy,xx); s=((np.arctan2(yy,xx)/(2*math.pi)+.5)*6).astype(int)%6; p=P[ys,xs]; v=ok[ys,xs]
        i=[];o=[]
        for t in range(6):
            a=(s==t)&v; b=a&(q<=r0); e=a&(q>r1)&(q<=r2); i.append(np.median(p[b]) if b.sum()>=5 else np.nan); o.append(np.median(p[e]) if e.sum()>=12 else np.nan)
        i,o=np.array(i),np.array(o)
        if np.isfinite(i).sum()<4 or np.isfinite(o).sum()<5: continue
        om=np.nanmedian(o); am=float(np.nanmean(i)-om)
        if am<=0: continue
        zz=st[ys,xs]&(q<=max(r0*1.2,12)); fc_=f[ys,xs]; sc=float(np.median((fc_[...,ch][zz]+5)/(fc_[...,0][zz]+5))/base[bi]) if zz.sum()>=15 else 1.; hal=max([a*3.2*ST for (a1,a2,a) in big if math.hypot(a1-cy,a2-cx)<max(r0,6)] or [0])
        near=[(a,a1,a2) for (a1,a2,a) in allst if math.hypot(a1-cy,a2-cx)<max(5,.4*r0)]; ca=max([t[0] for t in near] or [0]); vi=v&(q<=.6*r0); vo=v&(q>.6*r0)&(q<=r0); fl=float((np.median(p[vo])-om)/max(np.median(p[vi])-om,.5)) if vi.sum()>=8 and vo.sum()>=8 else 9.; cb=0.
        if near: _,a1,a2=max(near); yy0,xx0=int(a1),int(a2); t=f[max(0,yy0-2):yy0+3,max(0,xx0-2):xx0+3].reshape(-1,3).mean(0); cb=float((t[ch]+5)/(t[0]+5)/base[bi])
        nn=len(I); yf=slice(max(0,cy-h),min(N,cy+h+1)); Iw=I[ys,xs]; mw=m[ys,xs]; A_=mw&(q>r1)&(q<=r2); B_=mw&(q<=r0*.95); la=np.percentile(Iw[A_],40) if A_.sum()>20 else 0; lb=np.percentile(Iw[B_],40) if B_.sum()>5 else 0; va=np.median(fc_[A_&(Iw<=la)],0) if A_.sum()>20 else np.zeros(3); vb=np.median(fc_[B_&(Iw<=lb)],0) if B_.sum()>5 else np.zeros(3); D_=vb-va; pk=float(Iw[(q<=5)&mw].max()) if ((q<=5)&mw).any() else 0.
        K.append(dict(y=int(y),x=int(x),ra=round(float(r[cy,cx])%360,5),dec=round(float(d[cy,cx]),5),z=round(S,1),band=nm,R=round(Rr*BL*ST,1),amp=round(am,1),lo=round(float((np.nanmin(i)-om)/am),2),ho=round(float((np.nanmax(o)-om)/am),2),sc=round(sc,2),hal=round(float(hal),1),ca=int(ca),cb=round(cb,2),fl=round(min(fl,9.),2),dR=round(float(D_[0]),1),dG=round(float(D_[1]),1),dB=round(float(D_[2]),1),pk=int(pk)))
    return K
good=lambda z,t=6: z['z']>=t and z['lo']>.45 and z['ho']<.4 and z['sc']<1.55 and z['hal']<16 and not (z['ca']>=2 and z['cb']>1.12 and z['fl']<.75)
gas=lambda z: max(z['dG'],z['dB'])>=4 and z['dR']<=.42*max(z['dG'],z['dB']) and not (z['pk']>=252 and z['dR']>.15*max(z['dG'],z['dB']))
if __name__=='__main__':
    K=[k for k in json.load(open('known.json')) if 5<abs(k[5])<10.2 and 14<=k[3]<=90 and k[2]<-25 and 236<k[4]<346]; T=(5,6,8); H={t:0 for t in T}; raw=0; N=0; f=open('bench4.csv','w')
    for k in K:
        c,m,r,d=patch(k[1],k[2],w=.2); h=len(m)//2
        if m[h-20:h+20,h-20:h+20].mean()<.95: continue
        N+=1; Q=[z for z in find(c,m,r,d) if math.hypot((z['ra']-k[1])*math.cos(math.radians(k[2])),z['dec']-k[2])*3600<max(12,k[3]*.6)]; raw+=bool(Q)
        for t in T: H[t]+=any(good(z,t) for z in Q)
        f.write(f"{k[0]},{k[3]},{k[4]},{k[5]},{Q[:1]}\n"); f.flush()
    print('in the map',N,'any spot',raw,'good',H,flush=True); rng=np.random.default_rng(1); F={t:0 for t in T}; n=0; t0=time.time(); S=[]
    while n<30:
        l,b=rng.uniform(240,346),rng.choice([-1,1])*rng.uniform(5.3,9.7); a,dd=look2g.eq(l,b); c,m,r,d=patch(a,dd)
        if m.mean()<.9: continue
        n+=1; L=find(c,m,r,d); S+=[z for z in L if good(z,5)]
        for t in T: F[t]+=sum(good(z,t) for z in L)
    print('spots per patch',{t:round(F[t]/n,2) for t in T},'s',round((time.time()-t0)/n,2)); json.dump(S,open('t/fp4.json','w'))
    from PIL import Image,ImageDraw
    S.sort(key=lambda z:-z['z']); im=Image.new('RGB',(8*164,7*164)); dr=ImageDraw.Draw(im)
    for i,z in enumerate(S[:56]): im.paste(Image.fromarray(hips.cut(z['ra'],z['dec'],half=65,step=1.6,o=8)[0]).resize((160,160)),(i%8*164,i//8*164)); dr.text((i%8*164+3,i//8*164+3),f"{z['band']}{z['z']} R{z['R']:.0f} a{z['amp']} {z['sc']}",fill='yellow')
    im.save('t/fp4.png'); print('END')
