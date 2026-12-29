# model of the N2+ first negative bands: temperature of rotation and share of vibrating molecules in every storm exposure
import glob,numpy as np,json; from scipy.optimize import nnls; exec(open('band.py').read().split("print('time plate")[0].replace("R=[]\nQ=[]",""))
Te,wx,xx,wb,xb=25461.4,2207.0,16.10,2419.84,23.18; Bx=lambda v:1.9318-.0188*(v+.5); Bb=lambda v:2.0746-.024*(v+.5); G=lambda w,x,v:w*(v+.5)-x*(v+.5)**2
w=np.arange(3800,4760,.25)
def band(a,b,T,sig):   # a upper, b lower vibration; light per molecule, total = 1
    n0=Te+G(wb,xb,a)-G(wx,xx,b); N=np.arange(0,90); g=np.where(N%2==0,1.,2.) ; p=g*np.exp(-1.4388*Bb(a)*N*(N+1)/T); z=(p*(2*N+1)).sum(); y=np.zeros_like(w)
    for br in (-1,1):
        M=N+br; ok=M>=0; nu=n0+Bb(a)*N*(N+1)-Bx(b)*M*(M+1); I=p*np.where(br==-1,N,N+1)/z
        for l,i in zip(1e8/nu[ok],I[ok]): 
            if 3790<l<4770: y+=i*np.exp(-.5*((w-l)/sig)**2)/sig/2.5066
    return y
# Franck-Condon times nu^3 emission shares (Lofthus & Krupenie 1977, rounded): from v'=0,1,2
F={0:{0:.651,1:.259,2:.070},1:{0:.301,1:.223,2:.286,3:.134},2:{1:.406,2:.051,3:.225,4:.171}}
def model(T): 
    o=[]
    for a in F: y=sum(F[a][b]*(25566/ (1e8/3911.4))**0*band(a,b,T,.9 if b-a<=0 else .95) for b in F[a]); o.append(y)
    return np.array(o)
Ts=[200,300,400,500,650,800,1000,1250,1500,1800,2200,2700,3300,4000,5000,6500,8000]; Md={T:model(T) for T in Ts}
W=((g>3848)&(g<3930))|((g>4150)&(g<4300)&(abs(g-4168)>0)); res=[]
print('time plate Sun | T_rot | v1/v0 v2/v0 | N2+ light (v0+v1+v2) | fit error')
for k in sorted(E):
    s=mean(k); d=s-q*np.median(s[(g>5210)&(g<5290)])/cq; h=d[(g>3905)&(g<3918)].sum()
    if k[0].isoformat()[:10] not in('2001-03-31','2001-04-01','2004-11-08') or h<140: continue
    best=None
    i1=W&(g<4000); i2=W&(g>4000); X0=np.array([i1*1.,i1*(g-3890)/40,i2*1.,i2*(g-4225)/75]); wt=np.where(g<4000,1,2.)
    for T in Ts:
        A=np.vstack([[np.interp(g,w,y) for y in Md[T]],X0,-X0])[:,W].T*wt[W][:,None]; c,r=nnls(A,d[W]*wt[W]); 
        if best is None or r<best[0]: best=(r,T,c)
    r,T,c=best; tot=c[:3].sum(); res.append(dict(t=k[0].isoformat()[:16],plate=k[1],T=T,v1=round(c[1]/max(c[0],1),2),v2=round(c[2]/max(c[0],1),2),light=round(tot),err=round(r,1))); print(k[0].isoformat()[5:16],k[1],'|',T,'| %.2f %.2f | %.0f | %.1f'%(c[1]/max(c[0],1),c[2]/max(c[0],1),tot,r))
json.dump(res,open('n2p.json','w'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(4,2,figsize=(16,13))
for j,(tt,p) in enumerate((('2001-03-31T06:07',286),('2001-03-31T06:58',336),('2001-03-31T11:22',362),('2001-04-01T02:37',554))):
    k=[k for k in E if k[0].isoformat()[:16]==tt and k[1]==p][0]; s=mean(k); d=s-q*np.median(s[(g>5210)&(g<5290)])/cq; r=[x for x in res if x['t']==tt][0]; i1=W&(g<4000); i2=W&(g>4000); X0=np.array([i1*1.,i1*(g-3890)/40,i2*1.,i2*(g-4225)/75]); wt=np.where(g<4000,1,2.)
    A=np.vstack([[np.interp(g,w,y) for y in Md[r['T']]],X0,-X0]); c,_=nnls(A[:,W].T*wt[W][:,None],d[W]*wt[W]); m=c@A
    for a,(lo,hi) in zip(ax[j],((3845,3930),(4150,4300))): i=(g>lo)&(g<hi); a.plot(g[i],d[i],'k',lw=1); a.plot(g[i],m[i],'r',lw=1); a.set_title(f"{tt} T {r['T']} v1/v0 {r['v1']}")
fig.tight_layout(); fig.savefig('n2p.png',dpi=60)
