import sys,csv,json; from drift import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
O=sys.argv[1]; one=np.ones(len(A)); T=Y-2023; QM=np.array([(Q==q)*R for q in range(64)]).T
cx=rob(np.column_stack([one,QM,T,R*T]),X,8); cy=rob(np.column_stack([one,QM,T,R*T]),N,8); X1=X-QM@cx[1:65]; N1=N-QM@cy[1:65]
_,ID=np.unique(np.round(ra*2000)+1e7*np.round(de*2000),return_inverse=True); rng=np.random.default_rng(3); out=[]
def f(y,k):                                  # y = a + b R + d*T*(1+R)  -> d
    return rob(np.column_stack([one[k],R[k],T[k]*(1+R[k])]),y[k],8)[-1]*1000
for lo in range(0,360,30):
    k=np.where((ra>=lo)&(ra<lo+30))[0]; u=np.unique(ID[k]); 
    if len(u)<15: continue
    ix={i:k[ID[k]==i] for i in u}; B=[[],[]]
    for _ in range(40):
        j=np.concatenate([ix[i] for i in rng.choice(u,len(u))]); B[0].append(f(X1,j)); B[1].append(f(N1,j))
    w=np.array([1.]*len(k)); out.append((lo,len(u),len(k),f(X1,k),np.std(B[0]),-pa[k].mean(),f(N1,k),np.std(B[1]),-pd[k].mean())); print('RA %3d-%3d quasars %4d alerts %6d | E %+5.1f ± %.1f stars %+5.1f | N %+5.1f ± %.1f stars %+5.1f'%(lo,lo+30,*out[-1][1:]),flush=True)
a=np.array(out); z=np.concatenate([(a[:,3]-a[:,5])/np.hypot(a[:,4],.7),(a[:,6]-a[:,8])/np.hypot(a[:,7],.7)]); print('chi',round(float((z**2).mean()),2),'corr E %.3f N %.3f'%(np.corrcoef(a[:,3],a[:,5])[0,1],np.corrcoef(a[:,6],a[:,8])[0,1]))
g=csv.writer(open(O+'/drift.csv','w',newline='',encoding='utf8')); g.writerow('ra_from_deg ra_to_deg quasars alerts drift_east_mas_per_year error minus_star_motion_east drift_north_mas_per_year error_north minus_star_motion_north'.split()); [g.writerow([r[0],r[0]+30,r[1],r[2]]+[round(float(v),2) for v in r[3:]]) for r in out]
F,ax=plt.subplots(1,2,figsize=(13,4.9))
for x,i,t in zip(ax,(3,6),('East-west','North-south')):
    c=a[:,0]/15+1; x.plot(c,a[:,i+2],'-',color='#e09f3e',lw=2.5,label='average motion of the stars there, turned around (Gaia)',zorder=1); x.errorbar(c,a[:,i],a[:,i+1],fmt='o',color='#22577a',ms=7,capsize=3,label='slide of the quasars in ZTF alerts',zorder=2); x.axhline(0,color='#999',lw=.7); x.set_title(t+' slide',fontsize=12); x.set_xlabel('right ascension (hours): once around the sky'); x.set_xticks(range(0,25,4)); x.grid(alpha=.25)
ax[0].set_ylabel('thousandths of an arcsecond per year\n(+ = east)'); ax[1].set_ylabel('(+ = north)'); ax[0].legend(fontsize=9,loc='upper left'); ax[0].set_ylim(-11,13); ax[1].set_ylim(-3,13); plt.tight_layout(); plt.savefig(O+'/drift.png',dpi=110)
