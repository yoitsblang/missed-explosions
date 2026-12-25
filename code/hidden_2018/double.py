import json,numpy as np,math,urllib.request,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image; from scipy.ndimage import map_coordinates
P='F:/Clusters/nova/holes/'; R='C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/hidden_2018/'; o='ZTF18abvbdan'; a0,d0=next((u['ra'],u['dec']) for u in json.load(open(P+'sel.json')) if u['oid']==o)
import os
f=P+'sl/gaia18bjh.json'
if not os.path.exists(f):
    j=json.load(urllib.request.urlopen(urllib.request.Request('https://db.ztf.snad.space/api/v3/data/latest/circle/full/json?ra=326.4805&dec=-12.306339&radius_arcsec=2',headers={'User-Agent':'research script'}),timeout=25)); json.dump([[v['meta']['filter'],[[p['mjd'],p['mag'],p['magerr']] for p in v['lc']]] for v in j.values()],open(f,'w'))
z=np.load(P+f'zp/{o}.npz'); g=np.linspace(-18,18,145); X,Y=np.meshgrid(-g,g); Q=np.linalg.solve(z['cd'],np.array([X.ravel(),Y.ravel()])/3600); T=lambda m:map_coordinates(m,[20+Q[1],20+Q[0]],order=1,mode='nearest').reshape(X.shape); a,b=T(z['ref']),T(z['new'])
F,A=plt.subplots(1,4,figsize=(15,3.9),gridspec_kw=dict(width_ratios=[1,1,1,1.6])); lo,hi=np.percentile(b,5),np.percentile(a,99.7)
for ax,m,t in((A[0],a,'ZTF master, May to September 2018'),(A[1],b,'ZTF, middle of 7 photos, 2020 or later')): ax.imshow(np.arcsinh((m-lo)/(hi-lo)*3),cmap='gray_r',origin='lower',extent=[18,-18,-18,18]); ax.set_title(t,fontsize=10)
A[2].imshow(a-b,cmap='gray_r',origin='lower',extent=[18,-18,-18,18],vmin=-.12*(a-b).max(),vmax=(a-b).max()); A[2].set_title('first minus second',fontsize=10)
for ax in A[:3]:
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlim(18,-18); ax.set_ylim(-18,18)
    for x,y,n,c,dy in((0,0,'H26','#e63946',4),(-7.24,-8.4,'Gaia18bjh','#1d5fbf',-5.6)): ax.add_patch(plt.Circle((x,y),2.6,fill=False,color=c,lw=1.6)); ax.text(x,y+dy,n,color=c,ha='center',va='center',fontsize=10,fontweight='bold')
ax=A[3]; J=json.load(open(P+f'sl/{o}.json')); 
for v in J.values(): l=np.array(v['lc']); l=l[(l[:,0]<58119+300)]; ax.plot(l[:,0]-58119,l[:,1],'o' if v['f']=='zg' else 's',ms=5,color='#e63946',mfc='#e63946' if v['f']=='zg' else 'none')
for q,l in json.load(open(f)): l=np.array(l); l=l[l[:,0]<58119+300]; ax.plot(l[:,0]-58119,l[:,1],'o' if q=='zg' else 's',ms=5,color='#1d5fbf',mfc='#1d5fbf' if q=='zg' else 'none')
ax.plot([],[],'o',color='#e63946',label='H26'); ax.plot([],[],'o',color='#1d5fbf',label='Gaia18bjh'); ax.legend(frameon=False,fontsize=10); ax.set_ylim(21.3,17.4); ax.set_xticks([120,151,181,212,243,273]); ax.set_xticklabels(['May','June','July','Aug','Sept','Oct']); ax.set_xlim(128,290); ax.set_title('brightness in 2018 (full: green light, open: red light)',fontsize=10); [ax.spines[s].set_visible(False) for s in('top','right')]
plt.tight_layout(); plt.savefig(P+'t.png',dpi=85); Image.open(P+'t.png').convert('RGB').save(R+'two_at_once.jpg',quality=90)
d=a-b; from scipy.ndimage import maximum_filter
i=np.argwhere((d==maximum_filter(d,15))&(d>.15*d.max())); print([(round(-g[x]*-1,1) if 0 else round(float(-g[x]),1),round(float(g[y]),1),round(float(d[y,x]),2)) for y,x in i])
