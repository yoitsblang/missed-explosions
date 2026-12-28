# figure + csv for the distance of Lang's Eye. eyefig.py <out folder>
import io,contextlib,sys,csv
src=open('zf.py',encoding='utf8').read()
with contextlib.redirect_stdout(io.StringIO()): exec(src.replace("json.dump(dict(G","0 and json.dump(dict(G"))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; O=sys.argv[1]
def E(z): return math.sqrt(.3*(1+z)**3+.7)
def geo(z,n=2000):
    dz=z/n; dc=299792.458/70*sum(dz/E((i+.5)*dz) for i in range(n)); lt=977.8/70*sum(dz/((1+(i+.5)*dz)*E((i+.5)*dz)) for i in range(n)); return dc/(1+z)*1000/206264.8,lt,dc
for z in(.0427,.041,.048,.08,.091,.102,.113,.131): k,lt,dc=geo(z); print(z,'kpc per arcsec %.3f'%k,'long %.0f kly short %.0f kly'%(46*k*3.2616,34*k*3.2616),'light %.2f Gyr'%lt,'comoving %.0f Mly'%(dc*3.2616))
print('Hoag outer 45 arcsec: %.0f kly'%(45*geo(.0427)[0]*3.2616))
G,T=tmpl(con,S); z,ch,df=fit('eye',S,G,T); k=max(1,ch.min()/df); d=(ch-ch.min())/k
f,e=S['eye']; ok=np.isfinite(f); m=MID[ok]; y=f[ok]; er=e[ok]; w=1/er**2; lam=np.exp(m)
def mod(z):
    t=np.interp(m-math.log(1+z),G,T); A=np.c_[t,t*m]; M=A.T@(A*w[:,None]); return A@np.linalg.solve(M,A.T@(y*w))
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#999','text.color':'#222','axes.labelcolor':'#444','xtick.color':'#555','ytick.color':'#555'})
fig=plt.figure(figsize=(11,7.6),dpi=150); gs=fig.add_gridspec(2,2,height_ratios=[1.25,1],hspace=.38,wspace=.24)
a=fig.add_subplot(gs[0,:]); a.errorbar(lam,y,er,fmt='o',ms=4,color='#555',ecolor='#bbb',lw=1,label="Lang's Eye, measured",zorder=3)
a.plot(lam,mod(.102),color='#257de0',lw=2,label='old galaxies moved to redshift 0.10',zorder=2); a.plot(lam,mod(.041),color='#f47230',lw=2,ls=(0,(4,2)),label='the same moved to 0.041 (old estimate)',zorder=1)
a.set_xlabel('wavelength (micron)'); a.set_ylabel('brightness (middle = 1)'); a.set_xticks([.8,1,1.5,2,2.5,3,3.5]); a.legend(frameon=False,loc='lower left'); a.set_title("The infrared fingerprint of Lang's Eye fits at 1.3 billion light-years, not at half that",loc='left',fontsize=12,fontweight='bold')
b=fig.add_subplot(gs[1,0]); b.plot(ZG,d,color='#257de0',lw=2); b.set_ylim(0,90); b.set_xlim(0,.2); b.axhline(9,color='#bbb',lw=1); b.text(.003,11,'limit set beforehand',ha='left',color='#777',fontsize=8.5)
for v,n in((.041,'Li 2024'),(.048,'my colours'),(.131,'GLADE+')): i=abs(ZG-v).argmin(); b.plot(ZG[i],d[i],'o',ms=8,color='#f47230'); b.annotate(f'{n} {v}',(ZG[i],d[i]),xytext=(9,3 if v==.041 else -1 if v==.048 else -7),ha='left',textcoords='offset points',fontsize=8.5,color='#444')
b.plot(z,0.8,'o',ms=8,color='#257de0'); b.annotate(f'best {z:.3f}',(z,0),xytext=(0,30),ha='center',textcoords='offset points',fontsize=9); b.set_xlabel('redshift'); b.set_ylabel('how much worse the fit is'); b.set_title('Which distance fits?',loc='left',fontsize=11)
c=fig.add_subplot(gs[1,1]); c.plot([0,.16],[0,.16],color='#bbb',lw=1); 
for n in con: c.plot(KN[n],KN[n]+R[n],'o',ms=8,color='#6a4ce2' if n!='c4' else 'none',mec='#6a4ce2')
g0=.110; c.plot(.1069,g0,'s',ms=8,color='#00b894'); c.annotate('ring galaxy\nPGC 756954',(.1069,g0),xytext=(-9,6),ha='right',textcoords='offset points',fontsize=8.5,color='#444'); c.annotate('only 10 pictures left\n(bright star beside it)',(KN['c4'],KN['c4']+R['c4']),xytext=(9,-3),textcoords='offset points',fontsize=8.5,color='#444')
c.set_xlabel('true redshift'); c.set_ylabel('found by this method'); c.set_title('The test first: galaxies with a known distance',loc='left',fontsize=11); c.set_xlim(0,.16); c.set_ylim(0,.16)
fig.savefig(O+'/eye_distance.png',bbox_inches='tight',facecolor='white')
with open(O+'/eye_distance.csv','w',newline='') as h:
    q=csv.writer(h); q.writerow(['object','true_redshift','wavelength_micron','brightness_mJy','error_mJy'])
    for n in ['eye','pgc']+con:
        for x in sorted(json.load(open(D+n+'_s.json'))): q.writerow([n,KN.get(n,''),*('%.4f'%v for v in x[:3])])
