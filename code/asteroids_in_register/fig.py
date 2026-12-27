# pictures for the page
import json,sys,numpy as np,datetime as dt,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as md
from ana import Z,M
O=sys.argv[1]; F=json.load(open('final.json')); P=json.load(open('paths.json')); T=json.load(open('typed.json')); B={x['name']:x for x in json.load(open('birth.json'))}; day=lambda jd:dt.datetime(2000,1,1,12)+dt.timedelta(jd-2451545.0); C1,C2,CG='#c2410c','#1d4ed8','#8a8a8a'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
# 1 Eris
f,a=plt.subplots(figsize=(9.6,4.7)); e=np.array(P['eris']); a.plot(e[:,1],e[:,2],'-',color=CG,lw=1.6,zorder=1)
off={'AT 2018ghn':(9,5),'AT 2018gkv':(9,5),'AT 2018gtd':(9,5),'AT 2018gxg':(9,5),'AT 2018ikz':(-6,-16),'AT 2018imz':(9,7),'AT 2018kio':(-4,-18)}
for x in sorted([x for x in F if 'Eris' in x['rock']],key=lambda x:x['date']):
    r,d=Z[x['n'],1:3]; a.plot(r,d,'o',color=C1,ms=8,zorder=3); o=off[x['name']]; a.annotate(x['name']+'  '+day(Z[x['n'],0]).strftime('%d %b').lstrip('0'),(r,d),xytext=o,textcoords='offset points',ha='left' if o[0]>0 else('center' if o[0]==0 else 'right'),fontsize=9)
for m in(9,10,11,12): 
    j=(dt.datetime(2018,m,1)-dt.datetime(2000,1,1,12)).days+2451545.0+.5; k=np.argmin(abs(e[:,0]-j)); a.plot(e[k,1],e[k,2],'|',color='#444',ms=9); a.annotate(dt.date(2018,m,1).strftime('1 %b'),(e[k,1],e[k,2]),xytext=(-6,-12),textcoords='offset points',ha='right',fontsize=8,color='#444')
a.invert_xaxis(); a.set_xlabel('right ascension (degrees)'); a.set_ylabel('declination (degrees)'); a.set_title('Seven "possible supernovae" of autumn 2018 on the path of the dwarf planet Eris (grey line, NASA JPL)',fontsize=11,loc='left'); a.margins(.09); plt.tight_layout(); plt.savefig(f'{O}/eris.png',dpi=130); plt.close()
# 2 two asteroids, one entry
x=[x for x in F if x['name']=='AT 2026zhk'][0]; r0,d0=Z[x['n'],1:3]; f,a=plt.subplots(figsize=(7.4,6.2))
for k,c,n in(('fitz',C1,'(4985) Fitzsimmons, 7 Aug 2026'),('sc61',C2,'(79693) 1998 SC61, 8 Aug 2026')):
    p=np.array(P[k]); E=(p[:,1]-r0)*3600*np.cos(np.radians(d0))/60; N=(p[:,2]-d0)*60; a.plot(E,N,'-',color=c,lw=2,label=n); i=np.argmin(np.hypot(E,N)); print(k,day(p[i,0]),np.hypot(E,N).min()*60); j=min(i+(20 if k=='fitz' else 4),len(E)-1); a.annotate('',(E[j],N[j]),(E[j-3],N[j-3]),arrowprops=dict(arrowstyle='-|>',color=c,lw=2))
a.plot(0,0,'o',ms=15,mfc='none',mec='k',mew=1.8); a.annotate('AT 2026zhk',(0,0),xytext=(12,10),textcoords='offset points',fontsize=11,weight='bold'); a.set_xlim(2.2,-2.2); a.set_ylim(-1.6,1.6); a.set_aspect('equal'); a.set_xlabel('east  ←   arcminutes   →  west'); a.set_ylabel('arcminutes south - north'); a.legend(loc='upper center',bbox_to_anchor=(.5,-.11),frameon=False,fontsize=9.5); a.set_title('One "supernova", two asteroids, one night apart',fontsize=11,loc='left'); plt.tight_layout(); plt.savefig(f'{O}/two.png',dpi=130); plt.close()
# 3 birthdays
f,ax=plt.subplots(1,3,figsize=(13,4.1))
for a,n in zip(ax,('SN 2023aeev','SN 2023aeej','SN 2023aefw')):
    x=[x for x in F if x['name']==n][0]; D=T[n]; t0=Z[x['n'],0]-2400000.5; L=[d for d in D if d[0]>t0+100 and d[3]>0]
    for fi,c,l in((1,'#15803d','green light'),(2,'#b91c1c','red light')): z=[d for d in L if d[1]==fi]; a.plot([day(d[0]+2400000.5) for d in z],[d[2] for d in z],'o',color=c,ms=4,label=l)
    a.plot(day(t0+2400000.5),x['mag'],'D',color='k',ms=8); a.annotate('asteroid\n'+x['rock']+'\n'+day(t0+2400000.5).strftime('%d %b %Y').lstrip('0'),(day(t0+2400000.5),x['mag']),xytext=(10,-6),textcoords='offset points',fontsize=8.5,va='top'); a.annotate('the real\nsupernova',(day(L[0][0]+2400000.5),min(d[2] for d in L)),xytext=(-10,0),textcoords='offset points',ha='right',va='top',fontsize=8.5)
    a.set_ylim(20.9,16.6); a.set_title(n,fontsize=11,loc='left'); a.xaxis.set_major_locator(md.YearLocator()); a.xaxis.set_major_formatter(md.DateFormatter('%Y')); a.set_xlim(dt.datetime(2023,3,1),dt.datetime(2026,9,1))
ax[0].set_ylabel('magnitude (up = brighter)'); ax[0].legend(frameon=False,fontsize=8.5,loc='lower left'); plt.tight_layout(); plt.savefig(f'{O}/birthdays.png',dpi=130); plt.close()
# 4 target
f,ax=plt.subplots(1,2,figsize=(11,5.6),sharex=True,sharey=True)
for a,g,t in zip(ax,('real','ctl'),('Where the asteroid was at that minute','Test: the same, two days later')):
    c=[x for x in json.load(open(f'cand_{g}.json')) if x['top'] and abs(x['mag']-x['V']+.15)<1.2]; e=np.array([x['top'][:2] for x in c]); a.plot(e[:,0],e[:,1],'.',color=C1,ms=3.5,alpha=.5); a.plot(0,0,'+',color='k',ms=14); th=np.linspace(0,7,200); a.plot(2*np.cos(th),2*np.sin(th),'-',color='k',lw=.9); n=int((np.hypot(e[:,0],e[:,1])<2).sum()); print(g,n); a.set_title(f'{t}: {n:,} within 2 arcseconds',fontsize=10.5,loc='left'); a.set_xlim(12,-12); a.set_ylim(-12,12); a.set_aspect('equal'); a.set_xlabel('east  ←   arcseconds from the asteroid   →  west')
plt.tight_layout(); plt.savefig(f'{O}/target.png',dpi=120,bbox_inches='tight')
