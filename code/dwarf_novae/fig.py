import json,csv,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt,matplotlib.dates as md,datetime as dt
R={r['ztf_id']:r for r in csv.DictReader(open('../../gemini/G19_result.csv',encoding='utf8'))};I=json.load(open('../irsa.json'));C=json.load(open('../clc.json'))
S=[('ZTF19abjpjoj','rises 5.7 magnitudes, five outbursts in eight years'),('ZTF20abjatvo','ten outbursts, short and long ones'),('ZTF19abhdrmy','about every five months'),('ZTF18adbdukf','about every 18 days'),('ZTF18aagqibq','stays bright for months'),('ZTF19aayycdr','very likely V1659 Oph, lost since 1968')]
B,O,K,G,E='#257de0','#f47230','#191919','#666666','#e6e6e6'
plt.rcParams.update({'font.family':'Segoe UI','font.size':10,'text.color':K,'axes.labelcolor':G,'xtick.color':G,'ytick.color':G})
f,ax=plt.subplots(6,1,figsize=(11,12.5),sharex=True);T=lambda m:np.array([dt.datetime(1858,11,17)+dt.timedelta(float(x)) for x in m])
for (z,t),p in zip(S,ax):
    lo=[]
    for k,(fl,fid,c) in enumerate((('zg',1,B),('zr',2,O))):
        q=[(l[1],l[2]) for l in I.get(z,[]) if l[0]==fl]+[(d[0],d[10] or d[2]) for d in C.get(z,{}).get('det',[]) if d[4]==1 and d[1]==fid and (d[10] or d[2])]
        q=[x for x in q if not (z=='ZTF18aagqibq' and x[1]<16)]  # one bad picture of 29 March 2018
        q=np.array(q,float)
        if len(q): p.plot(T(q[:,0]),q[:,1],'o',ms=3.6,mew=.4,mec='white',color=c,label=('green light','red light')[k]);lo+=list(q[:,1])
    a,b=np.percentile(lo,[0,99.5]);p.set_ylim(b+.5,a-.5);p.grid(axis='y',color=E,lw=.8);p.set_axisbelow(True)
    for s in('top','right','left'): p.spines[s].set_visible(False)
    p.spines['bottom'].set_color(E);p.tick_params(length=0);p.set_title(z,loc='left',fontsize=11,fontweight='bold',pad=5);p.annotate(t,(0,1),xytext=(100,6),xycoords='axes fraction',textcoords='offset points',color=G,fontsize=10)
ax[0].legend(loc='lower right',bbox_to_anchor=(1,1.0),ncol=2,frameon=False,handletextpad=.2,fontsize=10);ax[2].set_ylabel('brightness (magnitudes, bright is up)');ax[-1].xaxis.set_major_locator(md.YearLocator());ax[-1].xaxis.set_major_formatter(md.DateFormatter('%Y'))
f.tight_layout(h_pad=1.1);f.savefig('lightcurves.png',dpi=140,facecolor='white')
