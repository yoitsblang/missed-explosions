# figures and tables for the page "galaxies that flared twice"   (run in xs/)
import json,csv,zipfile,sys,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
sys.path[:0]=['.','..']; import irplot as P; from mtest import read
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans'}); D='../tw_out/'; PIC='../../unrep/pic/'; yr=lambda t:2018+(np.asarray(t)-58119)/365.25
z=zipfile.ZipFile('../lit/anil/unknown_sources.zip'); N={n.split('/')[-1][:-4]:n for n in z.namelist() if n.endswith('.csv') and '__MACOSX' not in n}; NE=json.load(open('ir/neo.json'))
G,Rr,I1,I2='#2a9d50','#d1495b','#e0913a','#7b3f9e'
def anil(o,quiet,step,emax=30):
    H,t,y,e,fl=read(z,N[o]); O={}
    for b in 'gr':
        m=(fl==b+'.ztf')&np.isfinite(y)&(e>0)&(e<emax); T,Y,E=t[m],y[m],e[m]; q=quiet(T); c=np.average(Y[q],weights=E[q]**-2.); k=np.floor(T/step); O[b]=np.array([(T[k==i].mean(),np.average(Y[k==i],weights=E[k==i]**-2.)-c,max((E[k==i]**-2.).sum()**-.5,.8),(k==i).sum()) for i in np.unique(k)])
    return O
def big(o,key,quiet,neo,out,title,ymax,late=None,notes=()):
    F=plt.figure(figsize=(13,6.6)); gs=F.add_gridspec(2,2,width_ratios=[1,3.7],height_ratios=[1.25,1],wspace=.17,hspace=.12,left=.012,right=.985,top=.92,bottom=.07); a=F.add_subplot(gs[0,0]); a.imshow(Image.open(PIC+o+'.jpg')); a.plot([62,73],[80,80],'w-',lw=1.5); a.plot([80,80],[62,73],'w-',lw=1.5); a.axis('off'); a.set_title('the galaxy, 40″ wide',fontsize=10)
    A=F.add_subplot(gs[0,1]); B=F.add_subplot(gs[1,1],sharex=A); L=anil(o,quiet,6)
    for b,c,l in(('r',Rr,'red light'),('g',G,'green light')): v=L[b]; v=v[v[:,2]<9]; A.errorbar(yr(v[:,0]),v[:,1],v[:,2],fmt='o',ms=3.4,lw=.7,color=c,label=l)
    if late:
        Z=P.ztf(late,15,quiet=quiet)
        for b,c in(('r',Rr),('g',G)): v=Z[b][0]; v=v[(v[:,0]>60590)&(v[:,3]>2)&(v[:,2]<8)]; A.errorbar(yr(v[:,0]),v[:,1],v[:,2],fmt='o',ms=4.2,lw=.7,color=c,mfc='white')
    A.axhline(0,color='#888',lw=.7); A.set_ylim(-14,ymax); A.set_ylabel('extra visible\nlight (µJy)'); A.legend(frameon=False,fontsize=10,loc='upper left',ncol=2); A.tick_params(labelbottom=False); F.suptitle(title,x=.02,ha='left',fontsize=12.5,fontweight='bold')
    for x,y,s in notes: A.text(x,y,s,fontsize=9.5,ha='center',color='#333')
    q=np.array([(x[0],x[3],x[4],x[5],x[6]) for x in neo if x[3] and x[5]],float); p=yr(q[:,0])<2019.4
    for j,c,l in((1,I1,'infrared, 3.4 µm'),(3,I2,'infrared, 4.6 µm')): B.errorbar(yr(q[:,0]),(q[:,j]-np.median(q[p,j]))/1000,q[:,j+1]/1000,fmt='o-',ms=5,lw=1,color=c,label=l)
    B.axhline(0,color='#888',lw=.7); B.set_ylabel('extra infrared\nlight (mJy)'); B.legend(frameon=False,fontsize=10,loc='upper left',ncol=2); B.set_xlim(2014,2026.1); B.set_xticks(range(2014,2027)); [x.spines[s].set_visible(False) for x in(A,B) for s in('top','right')]
    F.savefig(D+out,dpi=95,pil_kwargs=dict(quality=89)); plt.close(F)
    w=csv.writer(open(D+out.replace('.jpg','.csv'),'w',newline='')); w.writerow(('mjd','band','extra_light_microjansky','error','source'))
    Z=P.ztf(late or o,1,quiet=quiet)
    for b in 'gr':
        for t,y,e,n in Z[b][0]: w.writerow((round(t,2),b,round(y,1),round(e,1),'ZTF public data release, one night'))
    for x in q: w.writerow((round(x[0],1),'W1 3.4um',round(x[1]-np.median(q[p,1]),1),x[2],'NEOWISE, one visit')); w.writerow((round(x[0],1),'W2 4.6um',round(x[3]-np.median(q[p,3]),1),x[4],'NEOWISE, one visit'))
if __name__=='__main__':
    qa=lambda t:(t<58600)|((t>59250)&(t<59660))|((t>60130)&(t<60480)); big('ZTF19abqyosy',None,qa,NE['J065257.81+564141.7'],'ZTF19abqyosy.jpg','ZTF19abqyosy: two flares in the same galaxy centre, each followed by a glow of warm dust',86,'J065257.81+564141.7',((2019.85,62,'August 2019'),(2022.75,79,'May to August 2022'),(2025.2,44,'winter 2024/25:\nweak and slow')))
    qb=lambda t:(t<58900)|(t>60250); big('ZTF20acfxdip',None,qb,json.load(open('../echo/v/ZTF20acfxdip.json')),'ZTF20acfxdip.jpg','ZTF20acfxdip: two smooth flares, 25 months apart, each with a small infrared glow',55)
    S=[('ZTF19aalbqbg',(2019.17,2020.34),'none registered'),('ZTF19aawsrra',(2019.45,2024.38),'none registered'),('ZTF21aagupbq',(2021.09,2022.72),'none registered'),('ZTF20acimzuq',(2020.81,2022.30),'none registered'),('ZTF18abdgwvs',(2018.50,2020.76),'2nd: AT 2020uyk'),('ZTF18abxjinz',(2019.16,2022.72),'2nd: AT 2022ucv'),('ZTF19aafmytc',(2019.07,2021.44),'1st: AT 2019agc'),('ZTF19adcbhxn',(2019.96,2021.34),'1st: AT 2019zmi')]
    F,X=plt.subplots(4,2,figsize=(13,11.5))
    for a,(o,(u,v),s) in zip(X.flat,S):
        tu,tv=[58119+(k-2018)*365.25 for k in(u,v)]; L=anil(o,lambda t:((t<tu-70)|((t>tu+330)&(t<tv-70))|(t>tv+330)),4,20)
        for b,c in(('r',Rr),('g',G)): w=L[b]; w=w[w[:,2]<9]; a.errorbar(yr(w[:,0]),w[:,1],w[:,2],fmt='o',ms=3,lw=.6,color=c)
        a.axhline(0,color='#888',lw=.6); mx=max(np.percentile(L[b][:,1],99.6) for b in 'gr'); a.set_ylim(-.25*mx,1.35*mx); a.set_xlim(2018,2025); a.set_title(o+'   '+s,loc='left',fontsize=11,fontweight='bold'); a.set_ylabel('extra light (µJy)',fontsize=9.5); [a.spines[k].set_visible(False) for k in('top','right')]
    plt.tight_layout(); F.savefig(D+'pairs.jpg',dpi=90,pil_kwargs=dict(quality=88))
