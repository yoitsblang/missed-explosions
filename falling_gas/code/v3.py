import os,sys
if os.path.exists("STOP"): sys.exit("paused: STOP file")
# third version: the count. v3.py tag [skip]
from ana2 import *
import numpy as np
def passes(o): return o['mgd']>=.15 and o['T']>o['mx'] and (((o['he'] or 0)>=5) or ((o['hy'] or 0)>=5 and (o['he'] or 0)>=2.5))
def one(tags,skip=0):
    P=[load(t) for t in tags]; T,F,V=(np.concatenate([p[i] for p in P])[skip:] for i in range(3)); B=np.load('bright.npy'); z={int(a):float(b) for a,b in zip(B['TARGETID'],B['Z'])}; z=np.array([z[int(t)] for t in T]); return T,F,V,z
def falsepass(r,iv,v,s,z0):      # the frozen rule at each control place
    F={k:[] for k in SETS}; 
    for f in FAL:
        q=meas(r,iv,v,s,z0,f)
        for k in SETS:
            if q[k][0] is not None: F[k].append(q[k][0])
    sc={k:max(1.,1.4826*np.median(np.abs(F[k]))) if len(F[k])>=20 else None for k in SETS}; mx=max([0]+[0]); n=0
    fs=[]
    for f in FAL: q=meas(r,iv,v,s,z0,f); fs.append(sum(max(0.,q[k][0]/sc[k])**2 for k in SETS if q[k][0] is not None and sc[k])**.5)
    mx=max(fs); hit=[]
    for f in CTL:
        q=meas(r,iv,v,s,z0,f); a={k:(q[k][0]/sc[k] if q[k][0] is not None and sc[k] else 0) for k in SETS}; t=(max(0,a['He'])**2+max(0,a['H'])**2)**.5
        if t>mx and (a['He']>=5 or (a['H']>=5 and a['He']>=2.5)): hit.append(float(f))
    return hit,len(CTL)
def group(T,F,V,z,inj=None):
    f,v,zz=rest(F,V,z)
    if inj is not None:      # fake absorbers: magnesium depth .35, helium .12 and .04, hydrogen .06 .03 .02, width 1,200 km/s
        X=RG[None,:]; s=1200/2.355/C
        for i,vv in enumerate(inj):
            if vv==0: continue
            t=1.
            for l,d in ((2796.35,.35),(2803.53,.35),(3889.75,.12),(3188.67,.04),(4862.68,.06),(4341.68,.03),(4102.89,.02)): t=t*(1-d*np.exp(-.5*((RG-np.log(l)-np.log1p(vv/C))/s)**2))
            f[i]*=t
    y,w,m,W,ok,A=model(f,v); Z,tg=zero(f,v,zz); r=y/np.maximum(m,.05)-1; iv=np.where(m>.05,w*m**2,0); r=np.where(iv>0,r,0)
    sn=np.array([np.median(np.sqrt(b[(RG>np.log(2950))&(RG<np.log(3150))])) for b in v*np.maximum(f,0)**2]); out=[]; pr={}
    good=np.isfinite(Z[:,1])&(sn>=8)
    for i in np.where(good)[0]:
        b=mg(r[i],iv[i],Z[i,1])
        if b[0]<8 or b[3]<.15: continue
        t=test(r[i],iv[i],b[1],b[2],Z[i,1]); h,nf=falsepass(r[i],iv[i],b[1],b[2],Z[i,1])
        o=dict(t=int(T[i]),z=float(zz[i]),line=str(tg[i]),zs=float(Z[i,0]),dz=float(Z[i,1]),sn=float(sn[i]),mgS=b[0],v=b[1],w=b[2]*DV*2.355,mgd=b[3],T=t[0],mx=t[1],he=t[2][0],hy=t[2][1],hed=t[3][0],hyd=t[3][1],fa=h,nf=nf,inj=None if inj is None else float(inj[i])); out.append(o); pr[int(T[i])]=(r[i].astype('f4'),iv[i].astype('f4'),y[i].astype('f4'),m[i].astype('f4'))
    return dict(all=len(T),zero=int(np.isfinite(Z[:,1]).sum()),good=int(good.sum()),inj_good=None if inj is None else [int((good&(inj>0)).sum()),int((good&(inj<0)).sum())]),out,pr
if __name__=='__main__':
    import pickle; t0=time.time(); part=sys.argv[1]; g=int(sys.argv[2]); NG=int(sys.argv[3]); tags=sys.argv[4].split(','); skip=int(sys.argv[5]) if len(sys.argv)>5 else 0
    T,F,V,z=one(tags,skip); o=np.argsort(z); k=o[len(o)*g//NG:len(o)*(g+1)//NG]; T,F,V,z=T[k],F[k],V[k],z[k]; inj=None
    if part=='inj':
        rng=np.random.default_rng(7+g); inj=np.zeros(len(T)); q=rng.choice(len(T),min(400,len(T)//5),replace=False); inj[q]=rng.uniform(600,5000,len(q))*np.where(np.arange(len(q))%2,1,-1)
    st,out,pr=group(T,F,V,z,inj); st['z']=[float(z[0]),float(z[-1])]; json.dump(dict(st=st,out=out),open(f'r_{part}_{g}.json','w'),default=float); pickle.dump(pr if part=='real' else {},open(f'r_{part}_{g}.pkl','wb')); P=[a for a in out if passes(a)]; print(part,g,st,'Mg troughs',len(out),'red',sum(a['v']>0 for a in out),'pass',len(P),'red',sum(a['v']>0 for a in P),'false',sum(len(a['fa']) for a in out),'of',sum(a['nf'] for a in out),round(time.time()-t0),'s')
