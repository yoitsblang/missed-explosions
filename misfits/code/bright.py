# in plain sight: J1110+3428, sky + DESI + SPHEREx
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,sys,io,urllib.request,numpy as np,poster as P,fit; sys.path.insert(0,'DATA/lens'); from PIL import Image; from scipy.ndimage import gaussian_filter1d
M=os.getcwd(); os.chdir('DATA/lens'); import zq
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; plt.rcParams['font.family']='Segoe UI'
Z=2.605; BG='#0b0d12'; os.chdir(M); t=P.T(186); f,w=fit.spec(t); m=w>0; X=10**fit.G
os.chdir('DATA/lens'); x,g,e,r,b=zq.load('mf_'+t); k,s=zq.clean(x,g,e,r); x,g,e=x[k],g[k],e[k]; os.chdir(M)
F='pic/wide186.jpg'
if not os.path.exists(F): open(F,'wb').write(urllib.request.urlopen(urllib.request.Request('https://www.legacysurvey.org/viewer/cutout.jpg?ra=167.524717&dec=34.46909&layer=ls-dr9&pixscale=0.262&size=700',headers={'User-Agent':'research script'}),timeout=90).read())
fig=plt.figure(figsize=(15,11.2),facecolor=BG)
b=fig.add_axes([.03,.475,.335,.335*15/11.2]); b.imshow(np.asarray(Image.open(F).convert('RGB'))); b.set_xticks([]); b.set_yticks([]); [q.set_color('#3a4050') for q in b.spines.values()]
b.annotate('',(362,338),(430,270),arrowprops=dict(arrowstyle='->',color='#ffffff',lw=1.8))
def ax(r):
    a=fig.add_axes(r,facecolor=BG); a.tick_params(colors='#aab2c5',labelsize=12); [q.set_color('#3a4050') for q in a.spines.values()]; return a
a=ax([.06,.09,.555,.345]); xs=X[m]; us=gaussian_filter1d(f[m],2.2)
for i in range(0,len(xs)-3,3): a.fill_between(xs[i:i+4]/10,0,us[i:i+4],color=np.array(P.col(xs[i]))/255,alpha=.6,lw=0)
a.plot(xs/10,us,c='#f0f2f8',lw=1.1); a.set_xlim(360,980); a.set_ylim(0,57); a.set_xlabel('colour (nanometres), seen by DESI',color='#aab2c5',fontsize=13); a.set_yticks([])
def lab(a,l,y,s,dy,ha='center',dx=0): a.annotate(s,(l,y),(l+dx,y+dy),color='#e8ebf2',fontsize=12.5,ha=ha,va='bottom',arrowprops=dict(arrowstyle='-',color='#8a93a8',lw=1))
lab(a,438.5,43,'hydrogen\n(Lyman alpha)',4); lab(a,690,48,'carbon',4); lab(a,951,13,'magnesium\nabsorbs',-12,'center',-32); lab(a,526,31,'carbon absorbs: gas\nthrown out at 18,000 km/s',14.5,'center',42)
a.annotate('',(361,31),(432,31),arrowprops=dict(arrowstyle='<->',color='#9fb4ff',lw=1.5)); a.text(395,32,'gas clouds on\nthe way to us',color='#b9c8ff',fontsize=12,ha='center',va='bottom')
c=ax([.66,.09,.31,.345]); i=x>3.8; c.errorbar(x[i],g[i]/1e3,e[i]/1e3,fmt='o',ms=4,c='#f47230',ecolor='#a85a34',elinewidth=.9); y=np.linspace(3.85,5,300); c.plot(y,(2386.7+316.6*(y-4.5)+967.6*np.exp(-.5*((y-4.611)/.043)**2))/1e3,c='#f0f2f8',lw=1.6); c.set_ylim(1.4,3.95); c.set_xlim(3.82,5.02); c.set_xlabel('colour (micrometres), seen by SPHEREx',color='#aab2c5',fontsize=13); c.set_ylabel('brightness (millijansky)',color='#aab2c5',fontsize=12); c.text(4.70,3.55,'hydrogen\n(Paschen beta)',color='#e8ebf2',fontsize=12.5,va='center')
fig.text(.03,.955,'Hidden in plain sight',color='#f0f2f8',fontsize=32,weight='bold')
fig.text(.40,.90,"Quasar J111005.93+342808.7",color='#f0f2f8',fontsize=19,weight='bold')
fig.text(.40,.872,"A dot of magnitude 17 in Ursa Major (arrow), within reach\nof a camera on an amateur telescope. DESI's public table calls it a galaxy,\n9.7 billion years of light travel away.\n\nThe light itself says something else. Two telescopes see its\nhydrogen, one in violet-blue light and one in the infrared, and both\ngive the same distance: 11.0 billion years.\n\nTo look this bright from there, it has to shine like roughly\n200 to 400 trillion Suns. That puts it among the most powerful\nlasting lights known in the universe. No list of quasars\nthat I could find has it.",color='#cfd6e4',fontsize=15,va='top',linespacing=1.5)
fig.text(.03,.018,'Spectra: DESI Data Release 1 (CC BY 4.0) and NASA SPHEREx. Picture: DESI Legacy Imaging Surveys, 3 arcminutes wide. Measured by Brandon Lang with Claude, an AI by Anthropic, 29 December 2026. Not peer reviewed.',color='#7c8498',fontsize=10.3)
plt.savefig('sh/bright.png',dpi=110,facecolor=BG)
