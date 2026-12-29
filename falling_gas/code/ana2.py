from ana import *
W2=(2.05,3.1,4.6,6.2,9.2,12.3,18.5); FAL=np.concatenate([np.linspace(.010,.035,30),-np.linspace(.010,.035,30)]); CTL=np.concatenate([np.linspace(.038,.06,10),-np.linspace(.038,.06,10)])
SETS=dict(He=((3889.75,1.),(3188.67,.35)),H=((4862.68,1.),(4341.68,.5),(4102.89,.3)))
def mg(r,iv,z0,vmax=8000):      # strongest magnesium trough
    J=int(vmax/DV); sh=np.arange(-J,J+1); best=(0,)
    for s in W2:
        h=np.arange(-int(3.5*s)-1,int(3.5*s)+2); g=np.exp(-.5*(h/s)**2); N=np.convolve(-r*iv,g,'same'); Q=np.convolve(iv,g*g,'same'); S=0;q=0;dep=0
        for l in (2796.35,2803.53): k=int(round((np.log(l)-G0+z0/C)/D))+sh; k=np.clip(k,0,M-1); S=S+N[k]; q=q+Q[k]
        t=np.where(q>0,S/np.sqrt(np.maximum(q,1e-12)),0); d=np.where(q>0,S/np.maximum(q,1e-12),0); t=np.where((d>.1)&(abs(sh*DV)>300),t,0); j=t.argmax()
        if t[j]>best[0]: best=(float(t[j]),float(sh[j]*DV),s,float(d[j]))
    return best
def amp(r,iv,l,v,s,z0):         # depth of a line at fixed speed and width, own straight baseline
    c=(np.log(l)-G0+z0/C+np.log1p(v/C))/D; a,b=int(c-6*s-8),int(c+6*s+9)
    if a<0 or b>M: return None
    x=np.arange(a,b)-c; w=iv[a:b]; y=r[a:b]
    if (w>0).mean()<.7: return None
    g=np.exp(-.5*(x/s)**2); A=np.stack([-g,np.ones_like(x),x/s],1); B=(A*w[:,None]).T@A
    try: I=np.linalg.inv(B)
    except np.linalg.LinAlgError: return None
    p=I@((A*w[:,None]).T@y); return p[0],I[0,0]
def meas(r,iv,v,s,z0,shift=0.):
    o={}
    for nm,ls in SETS.items():
        n=q=0.
        for l,a in ls:
            t=amp(r,iv,l*(1+shift),v,s,z0)
            if t and t[1]>0: n+=a*t[0]/t[1]; q+=a*a/t[1]
        o[nm]=(n/q**.5,n/q) if q>0 else (None,None)
    return o
def test(r,iv,v,s,z0):
    t=meas(r,iv,v,s,z0); F={k:np.array([x for x in ((meas(r,iv,v,s,z0,f)[k][0]) for f in FAL) if x is not None]) for k in SETS}; sc={}; 
    for k in SETS: sc[k]=max(1.,1.4826*np.median(abs(F[k]))) if len(F[k])>=20 else None
    def comb(o): return sum(max(0.,o[k][0]/sc[k])**2 for k in SETS if o[k][0] is not None and sc[k])**.5
    fs=[comb(meas(r,iv,v,s,z0,f)) for f in FAL]; T=comb(t); mx=max(fs) if fs else 0; ct=[comb(meas(r,iv,v,s,z0,f)) for f in CTL]
    return T,mx,[t[k][0]/sc[k] if t[k][0] is not None and sc[k] else None for k in SETS],[t[k][1] for k in SETS],sum(c>=5 and c>mx for c in ct),len(ct)
def run(tag,lim=None):
    T,F,V=load(tag); B=np.load('bright.npy'); z={int(a):float(b) for a,b in zip(B['TARGETID'],B['Z'])}; z=np.array([z[int(t)] for t in T])
    if lim: T,F,V,z=T[:lim],F[:lim],V[:lim],z[:lim]
    f,v,zz=rest(F,V,z); y,w,m,W,ok,A=model(f,v); Z,tg=zero(f,v,zz); out=[]; st=dict(all=len(T),zero=int(np.isfinite(Z[:,1]).sum()))
    r=y/np.maximum(m,.05)-1; iv=np.where(m>.05,w*m**2,0); r=np.where(iv>0,r,0)
    sn=np.array([np.median(np.sqrt(b[(RG>np.log(2950))&(RG<np.log(3150))])) for b in v*np.maximum(f,0)**2]); st['sn8']=int(((sn>=8)&np.isfinite(Z[:,1])).sum())
    for i in range(len(T)):
        if not np.isfinite(Z[i,1]) or sn[i]<8: continue
        b=mg(r[i],iv[i],Z[i,1])
        if b[0]<8: continue
        t=test(r[i],iv[i],b[1],b[2],Z[i,1]); out.append(dict(t=int(T[i]),z=float(zz[i]),line=str(tg[i]),zs=float(Z[i,0]),dz=float(Z[i,1]),sn=float(sn[i]),mgS=b[0],v=b[1],w=b[2]*DV*2.355,mgd=b[3],T=t[0],mx=t[1],he=t[2][0],hy=t[2][1],hed=t[3][0],hyd=t[3][1],fa=t[4],nf=t[5]))
    st['mg']=len(out); return st,out,(T,y,w,m,r,iv,Z,zz,sn)
if __name__=='__main__':
    t0=time.time(); st,out,_=run(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else None); json.dump(dict(st=st,out=out),open(f'o_{sys.argv[1]}.json','w'),default=float); print(st,round(time.time()-t0),'s')
    P=[o for o in out if o['T']>=5 and o['T']>o['mx']]; print('Mg red',sum(o['v']>0 for o in out),'blue',sum(o['v']<0 for o in out),'| pass',len(P),'red',sum(o['v']>0 for o in P),'blue',sum(o['v']<0 for o in P),'| false alarms',sum(o['fa'] for o in out),'of',sum(o['nf'] for o in out))
    for o in sorted(P,key=lambda o:-o['T'])[:45]: print(o['t'],'z %.3f %s %.0f'%(o['z'],o['line'],o['zs']),'v %.0f w %.0f Mg %.0f d%.2f | T %.1f mx %.1f He %s H %s depth %s %s'%(o['v'],o['w'],o['mgS'],o['mgd'],o['T'],o['mx'],o['he'] and round(o['he'],1),o['hy'] and round(o['hy'],1),o['hed'] and round(o['hed'],3),o['hyd'] and round(o['hyd'],3)))
