# the giant behind the iron curtain: DESI + SPHEREx + 2MASS + WISE in one picture
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,sys,numpy as np,poster as P,fit; sys.path.insert(0,'DATA/lens'); from PIL import Image; from scipy.ndimage import gaussian_filter1d
M=os.getcwd(); os.chdir('DATA/lens'); import zq
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; plt.rcParams['font.family']='Segoe UI'
Z=3.09; BG='#0b0d12'; os.chdir(M); t=P.T(131); f,w=fit.spec(t); m=w>0; X=10**fit.G
os.chdir('DATA/lens'); x,g,e,r,b=zq.load('mf_'+t); k,s=zq.clean(x,g,e,r); x,g,e=x[k],g[k],e[k]*s; os.chdir(M)
u=f*1e-17*X**2/2.998e18*1e29                 # DESI flux to microjansky
fig=plt.figure(figsize=(15,9.2),facecolor=BG); a=fig.add_axes([.065,.115,.905,.62],facecolor=BG); xs=X[m]/1e4; us=gaussian_filter1d(u[m],4)
for i in range(0,len(xs)-3,3): a.fill_between(xs[i:i+4],0,us[i:i+4],color=np.array(P.col(xs[i]*1e4))/255,alpha=.55,lw=0)
a.plot(xs,us,c='#f0f2f8',lw=1.2)
a.errorbar(x,g,e,fmt='o',ms=4.5,c='#f47230',ecolor='#a85a34',elinewidth=.9,alpha=.9,lw=0)
B=[np.interp(l,*(lambda o:(x[o],g[o]))(np.argsort(x))) for l in x]
mag=[(1.235,15.87,1594),(1.662,15.48,1024),(2.159,15.11,666.7),(3.353,14.24,309.5),(4.603,13.59,171.8)]; a.plot([q[0] for q in mag],[10**(-.4*q[1])*q[2]*1e6 for q in mag],'D',ms=9,mfc='none',mec='#00b894',mew=2)
a.set_xscale('log'); a.set_xlim(.36,5.2); a.set_ylim(0,1480); a.set_xticks([.4,.5,.6,.8,1,1.5,2,3,4,5]); a.set_xticklabels(['0.4','0.5','0.6','0.8','1','1.5','2','3','4','5']); a.minorticks_off(); a.tick_params(colors='#aab2c5',labelsize=12); a.set_xlabel('colour of the light: wavelength in micrometres (visible light ends near 0.75)',color='#aab2c5',fontsize=13); a.set_ylabel('brightness (microjansky)',color='#aab2c5',fontsize=13); [s.set_color('#3a4050') for s in a.spines.values()]
def lab(l,y,s,dy=70): a.annotate(s,(l*(1+Z),y),(l*(1+Z),y+dy),color='#e8ebf2',fontsize=13,ha='center',va='bottom',arrowprops=dict(arrowstyle='-',color='#8a93a8',lw=1))
lab(.1230,130,'hydrogen\n(Lyman alpha)',90); lab(.4862,985,'hydrogen\n(H-beta)',70); lab(.6565,1190,'hydrogen\n(H-alpha)',50)
a.annotate('',(.86,545),(1.135,545),arrowprops=dict(arrowstyle='<->',color='#ff8f7a',lw=1.6)); a.text(.985,565,'light swallowed\nby iron gas',color='#ff9f8c',fontsize=13,ha='center',va='bottom')
a.annotate('edge of magnesium:\nhere the light breaks through',(1.135,480),(1.30,190),color='#e8ebf2',fontsize=13,arrowprops=dict(arrowstyle='-',color='#8a93a8',lw=1))
a.text(.365,1385,'coloured: DESI     orange: NASA\'s SPHEREx     green: 2MASS and WISE',color='#aab2c5',fontsize=12.5,va='top')
b=fig.add_axes([.80,.755,.128,.128*15/9.2]); b.imshow(np.asarray(P.sky(t).resize((720,720),Image.LANCZOS))); b.set_xticks([]); b.set_yticks([]); [s.set_color('#3a4050') for s in b.spines.values()]
fig.text(.03,.945,'The giant behind the iron curtain',color='#f0f2f8',fontsize=30,weight='bold')
fig.text(.03,.785,"Quasar J135457.62+314851.4. DESI's public table calls it a galaxy, whose light travelled 7.6 billion years.\nIn truth it travelled about 11.4 billion years, and the quasar shines like roughly 100 trillion Suns.\nIn visible light it looks like a faint dot (right), because a wall of iron gas in front of it swallows the blue side.\nIn the infrared the wall ends.",color='#aab2c5',fontsize=14,linespacing=1.45)
fig.text(.03,.022,'Spectra: DESI Data Release 1 (CC BY 4.0) and NASA SPHEREx. Picture: DESI Legacy Imaging Surveys. Measured by Brandon Lang with Claude, an AI by Anthropic, 29 December 2026. Not peer reviewed.',color='#7c8498',fontsize=10.5)
plt.savefig('sh/giant.png',dpi=110,facecolor=BG)
