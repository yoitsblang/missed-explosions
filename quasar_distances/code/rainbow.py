# every lensed (and control) quasar as one row, sorted by PUBLISHED redshift; brightness over its own smooth light. rainbow.py out.jpg
import sys,os,json,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap; from zq import *
from scipy.ndimage import gaussian_filter1d
S=[]
for c in json.load(open('spx/ctl.json')): S.append((c['id'],c['z'],'single'))
for k,v in json.load(open('tpl/nozl.json')).items(): S.append(('n_'+k.replace('+','p').replace('-','m'),1.90 if k=='J0339-6121' else v[2],'lens'))
for t in 'l0158 1.29,l0047 1.66,l0435 1.689,l0818 3.115,l0903 3.605,l1131 .658,l1155 2.89,l1226 1.12,l1332 1.445,l1353 1.629,l1406 2.13,l1030 1.54,l1654 1.74,l0142 2.72'.split(','): S.append((t.split()[0],float(t.split()[1]),'lens'))
for l in open('tpl/f1.txt'): 
    if l.strip(): S.append((l.split()[0],float(l.split()[3]),'lens'))
D=json.load(open('tpl/t6.json'))
for p in 'AB':
    for i,q in enumerate(D[p]): S.append(('t6%s%02d'%(p,i),q[3],'lens'))
if os.path.exists('tpl/tw.json'):
    for q in json.load(open('tpl/tw.json')):
        if q[3]: S.append(('tw_'+q[0].replace('+','p').replace('-','m'),q[3],'lens'))
E=np.exp(np.linspace(np.log(.76),np.log(4.98),240)); C=(E[1:]*E[:-1])**.5; rows=[]
def row(n,z):
    x,f,e,r,b=load(n); k,s=clean(x,f,e,r); x,f,e=x[k],f[k],e[k]*s
    if len(x)<80: return None
    B=cont(x,8); w=1/e; good=np.ones(len(x),bool)
    for _ in range(6): c,*_=np.linalg.lstsq(B[good]*w[good,None],f[good]*w[good],rcond=None); m=B@c; d=(f-m)/e; good=(d<1.6)&(d>-3)           # line tops are left out of the smooth light, no redshift used
    m=np.maximum(m,.25*np.median(m)); q=(f-m)/m; v=(m/e)**2; out=np.full(len(C),np.nan)
    for i,c0 in enumerate(C): g=np.exp(-.5*(np.log(x/c0)/.011)**2)*(abs(np.log(x/c0))<.03)*v; out[i]=(g*q).sum()/g.sum() if g.sum()>0 else np.nan
    sn=np.median(m/e)*np.sqrt(len(x)/len(C)); return out,sn
for n,z,k in S:
    if not os.path.exists(f'spx/{n}.json'): continue
    try: t=row(n,z)
    except Exception as ex: print(n,repr(ex)[:60]); continue
    if t and t[1]>4: rows.append((z,n,k,t[0],t[1]))
rows.sort(key=lambda t:t[0]); print('rows',len(rows),'of',len(S)); A=np.array([r[3] for r in rows]); Z=np.array([r[0] for r in rows]); np.savez('spx/rainbow.npz',A=A,Z=Z,C=C,n=[r[1] for r in rows],k=[r[2] for r in rows])
BG='#0b0d12'; plt.rcParams.update({'font.family':'Segoe UI','font.size':12,'text.color':'#e8eaf0','axes.labelcolor':'#c9ced8','xtick.color':'#c9ced8','ytick.color':'#c9ced8'})
cm=LinearSegmentedColormap.from_list('x',['#0b0d12','#14264d','#257de0','#8fd0ff','#fff3d0','#ffb347']); cm.set_bad('#0b0d12')
A2=np.where(np.isfinite(A),A,0); 
fig,a=plt.subplots(figsize=(12,13),facecolor=BG); a.set_facecolor(BG); a.imshow(np.clip(A2,0,.9)**.8,aspect='auto',origin='lower',extent=[np.log(E[0]),np.log(E[-1]),0,len(rows)],cmap=cm,interpolation='bilinear')
X=[.8,1,1.5,2,3,4,5]; a.set_xticks(np.log(X)); a.set_xticklabels(['%g'%v for v in X]); a.set_xlim(np.log(E[0]),np.log(E[-1]))
T=[.5,1,1.5,2,2.5,3,3.5]; a.set_yticks([np.searchsorted(Z,t) for t in T]); a.set_yticklabels(['%g'%t for t in T]); a.set_ylabel('Redshift of the quasar, from published spectra (farther = higher up)'); a.set_xlabel('Colour of the light when it arrives, micrometres'); [s.set_visible(False) for s in a.spines.values()]; a.tick_params(length=0)
fig.tight_layout(); fig.savefig(sys.argv[1],dpi=110,facecolor=BG,pil_kwargs=dict(quality=91))
