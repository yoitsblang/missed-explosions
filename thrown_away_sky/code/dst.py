# do the nights fall on storms? dst.py <aur.npz> <lines.npz> <mjdmin> <mjdmax>
import sys,json,numpy as np,glob
from datetime import date,timedelta
D={}
o=[np.array([[float(w) for w in l.split()] for l in open(f)])[:, [0,1,2,38,39,40,50]] for f in sorted(glob.glob('omni_*.dat'))]; o=np.concatenate(o)
t=np.array([(date(int(y),1,1)-date(1858,11,17)).days for y in o[:,0]])+o[:,1]-1+o[:,2]/24; dst=o[:,5]; dst[dst>9000]=np.nan; kp=o[:,3]/10.; kp[kp>9.5]=np.nan
np.savez('omni.npz',t=t,dst=dst,kp=kp,f107=o[:,6],R=o[:,4]); t0=t[0]
def low(x):  # lowest Dst in the 24 h before x
    i=int((x-t0)*24); return np.nanmin(dst[max(i-23,0):i+1])
a=np.load(sys.argv[1]); R=np.load(sys.argv[2])['R']; lo,hi=float(sys.argv[3]),float(sys.argv[4]); P={(p[3] if False else '',p[0],p[1]):p for p in json.load(open('plates.json'))}
E={}
for p in json.load(open('plates.json')): E[int(p[0]),int(p[1])]=(float(p[6])/86400,float(p[7])/86400)
s=np.where(a['ok']&(R[:,2]>=lo)&(R[:,2]<hi))[0]; night={}
for i in s:
    m=int(R[i,2]); b=E.get((int(R[i,1]),m)); e=b[1] if b and abs(b[1]-m)<3 else m+.5
    if m not in night or a['F'][i]>night[m][1]: night[m]=(e,a['F'][i])
x=np.array([v[0] for v in night.values()]); L=np.array([low(v) for v in x]); rng=np.random.default_rng(7); sh=[]
for k in range(200): d=rng.uniform(40,400,len(x))*rng.choice([-1,1],len(x)); sh.append([low(v) if t[0]+2<v<t[-1] else np.nan for v in x+np.round(d)])
sh=np.array(sh); print('nights',len(x),'| storm (<= -50):',int((L<=-50).sum()),'= %.0f %%'%(100*(L<=-50).mean()),'| shifted: %.1f nights, most %d'%((sh<=-50).sum(1).mean(),(sh<=-50).sum(1).max())); print('median lowest Dst',np.nanmedian(L),'| shifted %.0f, lowest %.0f'%(np.median(np.nanmedian(sh,1)),np.nanmedian(sh,1).min()),'| <= -100:',int((L<=-100).sum()),'shifted %.1f most %d'%((sh<=-100).sum(1).mean(),(sh<=-100).sum(1).max()))
for m,(e,f) in sorted(night.items()): i=int((e-t0)*24); print(m,date(1858,11,17)+timedelta(m),'factor %.1f'%f,'Dst',low(e),'Kp max',np.nanmax(kp[max(i-23,0):i+1]))
