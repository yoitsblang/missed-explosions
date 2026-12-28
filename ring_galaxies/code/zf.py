# S2: redshift from SPHEREx spectra by comparison with real galaxies of known redshift. zf.py  (reads sxb/<name>_s.json)
import json,os,math,sys,numpy as np
D='F:/Clusters/nova/settle/sxb/'; C=json.load(open('F:/Clusters/nova/settle/ctl8.json')); KN={f'c{i}':c[0] for i,c in enumerate(C)}; KN['pgc']=.1069
STEP=.02; LO,HI=math.log(.85),math.log(3.6); EDG=np.arange(LO,HI+STEP/2,STEP); MID=(EDG[1:]+EDG[:-1])/2; ZG=np.arange(0,.2501,.002)
def load(n):
    a=np.array([x[:3] for x in json.load(open(D+n+'_s.json'))]); a=a[np.isfinite(a).all(1)&(a[:,2]>0)]; l=np.log(a[:,0]); f,e=[],[]
    for lo,hi in zip(EDG[:-1],EDG[1:]):
        q=a[(l>=lo)&(l<hi)]
        if len(q)<2: f.append(np.nan);e.append(np.nan);continue
        m=np.median(q[:,1]); s=1.4826*np.median(abs(q[:,1]-m)); k=abs(q[:,1]-m)<=4*max(s,np.median(q[:,2])); q=q[k]
        f.append(q[:,1].mean()); e.append(max(math.sqrt((q[:,2]**2).sum())/len(q), q[:,1].std(ddof=1)/math.sqrt(len(q)) if len(q)>2 else 0))
    f,e=np.array(f),np.array(e); n0=np.nanmedian(f); f/=n0; e/=n0; return f,np.hypot(e,.015*abs(f))   # 1.5 % floor: calibration
def tmpl(names,S):   # mean rest spectrum on a fine grid, each with its own level and slope fitted out, 4 rounds
    G=np.arange(math.log(.66),math.log(3.6),.01); T=np.ones(len(G)); 
    for it in range(5):
        num=np.zeros(len(G)); den=np.zeros(len(G))
        for n in names:
            f,e=S[n]; ok=np.isfinite(f); x=MID[ok]-math.log(1+KN[n]); y=f[ok]; w=1/e[ok]**2
            if it: t=np.interp(x,G,T); A=np.c_[t,t*x]; M=A.T@(A*w[:,None]); c=np.linalg.solve(M,A.T@(y*w)); y=y/(c[0]+c[1]*x)
            v=np.interp(G,x,y,left=np.nan,right=np.nan); k=np.isfinite(v); num[k]+=v[k]; den[k]+=1
        T=np.where(den>0,num/np.maximum(den,1),np.nan); g=np.isfinite(T); T=np.interp(G,G[g],T[g])
    return G,T
def fit(n,S,G,T):
    f,e=S[n]; ok=np.isfinite(f); m=MID[ok]; y=f[ok]; w=1/e[ok]**2; ch=[]
    for z in ZG:
        x=m-math.log(1+z); t=np.interp(x,G,T); A=np.c_[t,t*m]; M=A.T@(A*w[:,None]); c=np.linalg.solve(M,A.T@(y*w)); ch.append(((y-A@c)**2*w).sum())
    ch=np.array(ch); return ZG[ch.argmin()],ch,ok.sum()-3
S={n:load(n) for n in list(KN)+['eye'] if os.path.exists(D+n+'_s.json')}; con=[n for n in KN if n in S and n!='pgc']; print('controls',con)
R={}
for n in con: G,T=tmpl([m for m in con if m!=n],S); z,ch,df=fit(n,S,G,T); R[n]=z-KN[n]; print(n,'true %.4f  found %.3f  off %+.3f  chi2/df %.1f'%(KN[n],z,z-KN[n],ch.min()/df),'OK' if abs(z-KN[n])<=.015 else 'NO')
good=sum(abs(v)<=.015 for v in R.values()); print('within 0.015:',good,'of',len(R),'-> method','WORKS' if len(R)>=6 and good>=.75*len(R) else 'DOES NOT WORK')
sc=max(.006,1.4826*np.median(abs(np.array(list(R.values()))))); print('scatter of controls %.4f (plain %.4f)'%(sc,np.std(list(R.values()))))
G,T=tmpl(con,S)
for n in ('pgc','eye'):
    if n not in S: continue
    z,ch,df=fit(n,S,G,T); k=max(1,ch.min()/df); d=(ch-ch.min())/k; at=lambda v: d[abs(ZG-v).argmin()]
    print(n,'z %.3f chi2/df %.1f'%(z,ch.min()/df),'| worse by: 0.041 %.1f, 0.048 %.1f, 0.107 %.1f, 0.131 %.1f'%(at(.041),at(.048),at(.107),at(.131)),'| range within 9: %.3f to %.3f'%(ZG[d<9].min(),ZG[d<9].max()))
json.dump(dict(G=list(G),T=list(T),R=R),open('F:/Clusters/nova/settle/zf_out.json','w'))
