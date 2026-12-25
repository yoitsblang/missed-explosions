import sys,csv,pickle,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; sys.path[:0]=['F:/Clusters','F:/Clusters/nova','F:/Clusters/nova/sn']; from vis import visits; csv.field_size_limit(10**9)
O='C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/nova-scuti-2013-14/'; S='4159818011092365952'; bg,ink,soft,grid='#fcfcfb','#0b0b0b','#52514e','#e1e0d9'
plt.rcParams.update({'font.family':'DejaVu Sans','axes.edgecolor':'#c3c2b7','xtick.color':'#898781','ytick.color':'#898781','figure.facecolor':bg,'axes.facecolor':bg}); yr=lambda m:2000+(np.asarray(m,float)-51544.5)/365.25; f=lambda x:float(x) if x not in('','null') else np.nan
# 1 pictures
C=pickle.load(open('nova/cut/c.pkl','rb')); K=[('y.56536','1 September 2013, near infrared'),('r.56545','17 September 2013, red'),('y.56764','17 April 2014, near infrared')]; fg,ax=plt.subplots(1,3,figsize=(11,4.2))
for a,(k,t) in zip(ax,K):
    v,H,x,y=C[[c for c in C if k in c][0]]; g=v[np.isfinite(v)]; m=np.median(g); s=1.48*np.median(abs(g-m)); h=v.shape[0]//2; w=np.nan_to_num((v-m)/s,nan=0); a.imshow(w[:,::1],origin='lower',cmap='gray',vmin=-2,vmax=18); a.add_patch(plt.Circle((h+x-round(x),h+y-round(y)),9,fill=False,color='#eb6834',lw=1.8)); a.axis('off'); a.set_title(t,fontsize=10.5,color=ink,loc='left'); a.plot([4,44],[4,4],color='w',lw=2); a.text(24,7,'10 arcsec',color='w',ha='center',fontsize=8)
plt.tight_layout(); plt.savefig(O+'before_after.png',dpi=110); plt.close()
# 2 light curve
fg,(a,b)=plt.subplots(2,1,figsize=(10,8),sharex=True,gridspec_kw=dict(height_ratios=[1.35,1],hspace=.08)); rows=[]
for bnd,z,c,n in(('g',25.6874,'#2a78d6','Gaia G'),('rp',24.7479,'#eb6834','Gaia RP')):
    V=visits(S,bnd,z); 
    if bnd=='rp': V=V[V[:,0]<2017.8]
    a.plot(V[:,0],V[:,1],'-',color=c,lw=2,zorder=3); a.plot(V[:,0],V[:,1],'o',color=c,ms=6,mec=bg,mew=1.2,zorder=4); a.annotate(n,(V[-1,0],V[-1,1]),xytext=(8,-3),textcoords='offset points',color=soft,fontsize=9.5); rows+=[(round(v[0],4),n,round(v[1],3),int(v[2])) for v in V]
Z=np.array([(f(r['mjd']),f(r['mag'])) for r in csv.DictReader(open('F:/Clusters/nova/N1_ztf.csv')) if r['filtercode']=='zr' and int(r['catflags'])==0]); q=np.floor(yr(Z[:,0])); ZT=[(np.median(yr(Z[q==k,0])),np.median(Z[q==k,1]),(q==k).sum()) for k in np.unique(q) if (q==k).sum()>4]; ZT=np.array(ZT); a.plot(ZT[:,0],ZT[:,1],'s',color='#1baf7a',ms=7,mec=bg,mew=1.2,zorder=4); a.annotate('ZTF red (yearly)',(ZT[-1,0],ZT[-1,1]),xytext=(8,-3),textcoords='offset points',color=soft,fontsize=9.5); rows+=[(round(v[0],3),'ZTF r, yearly median',round(v[1],3),int(v[2])) for v in ZT]
for m,l,n in((56536.23,18.6,'empty (y)'),(56545.27,21.6,'empty (r)')): a.annotate('',(yr(m),l+.55),(yr(m),l),arrowprops=dict(arrowstyle='-|>',color=ink)); a.plot([yr(m)-.05,yr(m)+.05],[l,l],color=ink,lw=1.6); a.text(yr(m)-.09,l+.1,n,ha='right',fontsize=9,color=soft); rows.append((round(float(yr(m)),4),'Pan-STARRS '+n[7]+', nothing there, limit about',l,1))
a.axvspan(yr(56545.27),yr(56747.9),color='#eda100',alpha=.18,lw=0); a.text(yr(56646),16.3,'it blew up\nin here',ha='center',fontsize=9,color=soft); a.set_ylim(22.4,14.2); a.set_ylabel('brightness (magnitude)',color=soft)
R=list(csv.DictReader(open('F:/Clusters/nova/N1_neo.csv'))); M=np.array([(f(r['mjd']),f(r['w1mpro']),f(r['w2mpro'])) for r in R]); M=M[np.argsort(M[:,0])]; q=(M[:,0]//60).astype(int)
for j,c,n in((1,'#4a3aa7','WISE 3.4 µm'),(2,'#e34948','WISE 4.6 µm')):
    T=np.array([(yr(M[q==k,0].mean()),np.nanmedian(M[q==k,j]),(q==k).sum()) for k in np.unique(q)]); b.plot(T[:,0],T[:,1],'-',color=c,lw=2); b.plot(T[:,0],T[:,1],'o',color=c,ms=6.5,mec=bg,mew=1.2); b.annotate(n,(T[-1,0],T[-1,1]),xytext=(8,-3),textcoords='offset points',color=soft,fontsize=9.5); rows+=[(round(v[0],4),n.replace('µm','um'),round(v[1],3),int(v[2])) for v in T]
b.axvspan(yr(56545.27),yr(56747.9),color='#eda100',alpha=.18,lw=0); b.set_ylim(12.7,6.3); b.set_ylabel('heat light (magnitude)',color=soft); b.set_xlim(2012.9,2022.6)
for x in(a,b): x.grid(color=grid,lw=.8); [x.spines[k].set_visible(False) for k in('top','right')]; x.set_axisbelow(True)
a.set_title('A star explosion in Scutum, 2013-14, with no report we could find',loc='left',fontsize=13,color=ink); plt.savefig(O+'light_curve.png',dpi=110,bbox_inches='tight'); plt.close()
w=csv.writer(open(O+'light_curve.csv','w',newline='')); w.writerow(['year','band','magnitude','measurements']); w.writerows(sorted(rows))
# 3 spectra next to two known novae
from xp import arr,pwl
G=np.arange(6,54,.25); w=np.arange(620,1080,.25); u=pwl('rp',w); o=np.argsort(u); W=np.interp(G,u[o],w[o],np.nan,np.nan); fg,a=plt.subplots(figsize=(10,5))
for k,(s,n,lo,hi,c) in enumerate(((S,'the new one, 2014.7-2015.8',2014,2015.9,'#eb6834'),('4156754278144128','',0,0,''),('4064156754278144128','V5933 Sgr (known nova), 2015.4-2017.3',2015.38,2017.3,'#2a78d6'),('4064033918272409088','V5866 Sgr (known nova), 2015.0-2015.5',2014,2015.5,'#1baf7a'))):
    if not c: continue
    Y=[]
    for r in csv.DictReader(open(f'F:/Clusters/pn/exp/{s}.csv')):
        if not r['rp_flux'] or not r['rp_obs_time'] or not lo<=2010+float(r['rp_obs_time'])/365.25<hi: continue
        p,F=arr(r['rp_pseudo_wavelength']),arr(r['rp_flux']); q=np.argsort(p); g=np.isfinite(F[q]); 
        if g.sum()>30: Y.append(np.interp(G,p[q][g],F[q][g],np.nan,np.nan))
    d=np.nanmedian(Y,0); off={0:0,2:1.15,3:2.3}[k]; a.plot(W,d/np.nanmax(d[(W>630)&(W<900)])+off,color=c,lw=2); a.text(1052,off+.12,'',fontsize=9); a.text(669,off+.86,n+f' ({len(Y)} spectra)',color=soft,fontsize=9)
for n,l in(('hydrogen',656.3),('oxygen or calcium',731),('oxygen',844.6)): a.axvline(l,color=grid,lw=1.2,zorder=0); a.text(l+2,3.42,n,fontsize=9,color=soft)
a.set_xlim(630,1050); a.set_ylim(-.05,3.6); a.set_yticks([]); a.set_xlabel('colour of the light (nanometres)',color=soft); [a.spines[k].set_visible(False) for k in('top','right','left')]; a.set_title('Its light is glowing gas, like the two known novae',loc='left',fontsize=13,color=ink); plt.tight_layout(); plt.savefig(O+'spectra.png',dpi=110)
