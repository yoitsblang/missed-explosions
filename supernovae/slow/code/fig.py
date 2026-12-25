import sys; sys.path[:0]=['F:/Clusters/nova/sn','F:/Clusters/nova/sn/slow']; from nums import visits; from spec import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image; import csv
B,O,I,M_='#2a78d6','#eb6834','#222222','#777777'; plt.rcParams.update({'font.family':'Segoe UI','font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#999','text.color':I,'axes.labelcolor':I,'xtick.color':'#555','ytick.color':'#555'})
D='F:/Clusters/nova/sn/slow/'; A,H=visits('4779395527741126272'),visits('1019051600243651712'); Y=lambda t:2010+t/365.25
f=plt.figure(figsize=(12,13.2)); gs=f.add_gridspec(3,3,height_ratios=[3.3,1.7,3.6],hspace=.38,wspace=.12)
a=f.add_subplot(gs[0,:]); a.plot(Y(H[:,0]),H[:,1],'o-',color=O,lw=2,ms=6,mec='w'); a.plot(Y(A[:,0]),A[:,1],'o-',color=B,lw=2,ms=7,mec='w')
a.text(2017.42,20.0,'iPTF14hls',color=I,va='center'); a.text(2016.02,19.6,'the new one',color=I,va='center',ha='right',fontweight='bold')
for t,m in((2013.92,20.95),(2014.056,20.95),(2016.976,20.95)): a.plot([t],[m],marker='v',color=B,ms=9,mfc='w',mew=1.8); 
a.text(2013.74,20.68,'nothing on photos',color=M_,fontsize=11); a.text(2016.80,20.68,'nothing on photo',color=M_,fontsize=11); a.axvline(2016.098,color='#bbb',lw=1,ls=':'); a.text(2016.115,17.35,'photo from Chile',color=M_,fontsize=11); a.axvline(2014.853,color='#bbb',lw=1,ls=':'); a.text(2014.87,18.95,'photos from Australia',color=M_,fontsize=11)
c=np.array([2015.7,2016.5]); 
a.set_ylim(21.2,17.15); a.set_xlim(2013.7,2017.95); a.set_ylabel('brightness (Gaia G, magnitudes)'); a.grid(alpha=.25); a.set_title('Two supernovae that would not fade, seen by the same satellite',loc='left',fontsize=15,fontweight='bold'); a.set_xticks(range(2014,2018))
import math; b=f.add_subplot(gs[1,:]); F=[2000+(float(r['mjd'])-51544.5)/365.25 for r in csv.DictReader(open(D+'breaker/frames.csv'))]; Q=[2000+(float(r['mjd'])-51544.5)/365.25 for r in csv.DictReader(open(D+'neo.csv')) if math.hypot((float(r['ra'])-64.6798)*3600*math.cos(math.radians(53.545)),(float(r['dec'])+53.54494)*3600)<2]
kF=np.round((np.array(F)-2014.2)*2); kQ=np.round((np.array(Q)-2014.2)*2); T=[]
for j in np.unique(kF):
    n,t_=int((kF==j).sum()),np.median(np.array(F)[kF==j]); d_=int((kQ==j).sum()); T.append((round(t_,2),d_,n)); b.bar(t_,100*d_/n,width=.3,color=B); b.plot([t_-.15,t_+.15],[0,0],color='#999',lw=2)
    if d_>5: b.text(t_,100*d_/n+2,f'{d_}/{n}',ha='center',fontsize=11,color=M_)
print(T); b.set_ylim(0,92); b.set_xlim(2013.7,2024.8); b.set_ylabel('% of exposures'); b.grid(axis='y',alpha=.25); b.set_axisbelow(True); b.set_title('Infrared glow at the spot: how often the WISE satellite saw it, half year by half year',loc='left',fontsize=13); b.set_xticks(range(2014,2025,2))
g2=gs[2,:].subgridspec(1,2,wspace=.14); ax=[f.add_subplot(g2[0]),f.add_subplot(g2[1])]
P=[('4779395527741126272',[(2014.7,2015.05),(2015.5,2015.75),(2015.95,2016.3)],B,'the new one'),('1019051600243651712',[(2014.6,2015.0),(2015.6,2016.0),(2016.2,2016.4)],O,'iPTF14hls')]
for x,(i,E,col,nm) in zip(ax,P):
    o=spec(i)
    for n,(u,v) in enumerate(E):
        for bnd,(lo,hi) in dict(bp=(400,640),rp=(650,950)).items():
            S=[s for s in o[bnd] if u<=s[0]<=v]; s=np.nansum([q[2]*q[1] for q in S],0)/sum(q[1] for q in S); wl_=W[bnd]; m=np.isfinite(wl_)&np.isfinite(s)&(wl_>lo)&(wl_<hi); x.plot(wl_[m],s[m]/np.median(s[m])-n*1.25,color=col,lw=1.9)
        x.text(958,-n*1.25+.28,{2014.7:'late 2014',2015.5:'mid 2015',2015.95:'early 2016',2014.6:'late 2014',2015.6:'late 2015',2016.2:'spring 2016'}[u],ha='left',fontsize=11,color=M_)
    for xx,nn in((545,'iron'),(679,'hydrogen'),(887,'calcium')): x.axvline(xx,color='#bbb',lw=1,ls=':',zorder=0); x.text(xx,2.42,nn,ha='center',color=M_,fontsize=11)
    x.set_ylim(-3.1,2.65); x.set_xlim(385,1065); x.set_xticks(range(400,1000,100)); x.set_yticks([]); x.spines['left'].set_visible(False); x.set_xlabel('wavelength (nm)'); x.set_title('Colours of the light: '+nm,loc='left',fontsize=13,pad=14)
plt.savefig(D+'slow.png',dpi=95,bbox_inches='tight',facecolor='w')
