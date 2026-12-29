import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import pickle,datetime as dt,numpy as np; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy.ndimage import gaussian_filter1d as gf
D=pickle.load(open('DATA/tns.pkl','rb')); a=dt.date(2016,1,1).toordinal(); b=dt.date(2026,12,20).toordinal(); n=np.zeros(b-a+1); f=np.zeros(b-a+1)
for r in D:
    try: d=dt.date.fromisoformat(r[5][:10]).toordinal(); m=float(r[6])
    except Exception: continue
    if a<=d<=b: n[d-a]+=1; f[d-a]+=m>19.5
np.save('DATA/n.npy',np.c_[n,f]); print('lights',n.sum(),'faint',f.sum())
T=np.arange(len(n))+a; JD0=dt.date(2000,1,6).toordinal()+.76; ph=((T+.3-JD0)/29.530589)%1
base=gf(n,20); 
for i in range(10): w=(ph>=i/10)&(ph<(i+1)/10); print(round(i/10,1),(n[w].sum()/base[w].sum()).round(3),(f[w].sum()/gf(f,20)[w].sum()).round(3))
y=np.log1p(gf(n,1.0)); y0=np.log1p(base)
BG='#07080d'; fig=plt.figure(figsize=(26,13),facecolor=BG)
for j,(per,off) in enumerate(((365.2422,0),(29.530589*12,0))):
    ax=fig.add_subplot(1,2,j+1,projection='polar'); ax.set_facecolor(BG); th=2*np.pi*((T-a)%per)/per; R=2.2+(T-a)/365.2422
    v=np.clip((gf(n,1.2)/np.maximum(gf(n,30),1)),0,2.0); wdt=.92
    ax.bar(th,wdt,width=2*np.pi/per*1.08,bottom=R,color=plt.get_cmap('inferno')(np.clip(v/1.9,0,1)),lw=0); ax.set_theta_zero_location('N'); ax.set_theta_direction(-1); ax.set_axis_off()
plt.savefig('DATA/m1.png',dpi=55,facecolor=BG)
