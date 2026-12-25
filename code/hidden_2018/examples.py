import json,numpy as np,math,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
P='F:/Clusters/nova/holes/'; R='C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/hidden_2018/'; N=json.load(open(P+'hnames.json')); U={u['oid']:u for u in json.load(open(P+'sel.json'))}
L=['ZTF18aasnyal','ZTF18abcedbj','ZTF18aarpvva','ZTF18aajrduw','ZTF18aapcpez','ZTF18aaltxke']; L=[o for o in L if o in N]; mon=['','January','February','March','April','May','June','July','August','September','October','November','December']; dt=lambda s:f'{mon[int(s[5:7])]} {s[:4]}'
f,A=plt.subplots(len(L),4,figsize=(13,3.05*len(L)),gridspec_kw=dict(width_ratios=[1,1,1,1.7]))
for r,o in zip(A,L):
    z=np.load(P+f'zp/{o}.npz'); a,b=z['ref'],z['new']; i=z['info']; M=z['cd']; u=U[o]
    # turn to north up, east left
    from scipy.ndimage import map_coordinates
    g=np.linspace(-15,15,121); X,Y=np.meshgrid(-g,g); Q=np.linalg.solve(M,np.array([X.ravel(),Y.ravel()])/3600); T=lambda m:map_coordinates(m,[20+Q[1],20+Q[0]],order=1,mode='nearest').reshape(X.shape); a,b=T(a),T(b); lo,hi=np.percentile(b,20)-1.5*b[b<np.percentile(b,60)].std(),max(np.percentile(a,99.5),np.percentile(b,99.5))
    for ax,m,t in((r[0],a,f'ZTF master, {dt(str(i[2]))} to {dt(str(i[3]))}'),(r[1],b,f'ZTF, middle of {i[6]} photos, {str(i[4])[:4]} or later')): ax.imshow(np.arcsinh((m-lo)/(hi-lo)*4),cmap='gray_r',origin='lower',extent=[15,-15,-15,15]); ax.set_title(t,fontsize=9.5)
    r[2].imshow(np.asarray(Image.open(P+f'pic/{o}.jpg').convert('RGB'))[20:140,20:140],extent=[15,-15,-15,15]); r[2].set_title('the galaxy in colour',fontsize=9.5)
    for ax in r[:3]:
        ax.set_xticks([]); ax.set_yticks([]); c='#e63946' if ax is not r[2] else 'yellow'
        for x0,y0,x1,y1 in((2,0,5,0),(-2,0,-5,0),(0,2,0,5),(0,-2,0,-5)): ax.plot([x0,x1],[y0,y1],color=c,lw=1.6)
        ax.set_xlim(15,-15); ax.set_ylim(-15,15)
    r[0].set_ylabel(N[o],fontsize=14,fontweight='bold',rotation=0,labelpad=22)
    J=json.load(open(P+f'sl/{o}.json')); ax=r[3]; y=[]
    for q in J.values():
        s=math.hypot((q['ra']-u['ra'])*math.cos(math.radians(u['dec'])),q['dec']-u['dec'])*3600
        if s>.7: continue
        l=np.array(q['lc']); l=l[l[:,0]<59020]; ax.plot((l[:,0]-58119)/365.25+2018,l[:,1],'.',ms=5,color={'zg':'#2a9d50','zr':'#d1495b','zi':'#8a6d3b'}[q['f']],alpha=.7); y+=list(l[:,1])
    ax.set_xlim(2018,2020.4); ax.set_xticks([2018,2019,2020]); ax.set_ylim(max(y)+.3,min(y)-.3); ax.set_title('brightness (up = brighter; green and red light)',fontsize=9.5); [ax.spines[s].set_visible(False) for s in('top','right')]
plt.tight_layout(); plt.savefig(P+'t.png',dpi=85); Image.open(P+'t.png').convert('RGB').save(R+'examples.jpg',quality=88); print([(o,N[o]) for o in L])
