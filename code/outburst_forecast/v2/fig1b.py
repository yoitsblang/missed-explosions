import numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt,datetime as dt
Z=np.load('final.npz');plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'text.color':'#191919','axes.labelcolor':'#666666','xtick.color':'#666666','ytick.color':'#666666','axes.edgecolor':'#cccccc','font.family':'Segoe UI'})
f,ax=plt.subplots(1,2,figsize=(11,4.4),dpi=200);C={14:'#257de0',30:'#f47230'}
ax[0].plot([0,1],[0,1],color='#bbbbbb',lw=1,zorder=0);ax[0].text(.5,.36,'grey line: perfect',color='#666666',ha='left',va='top',fontsize=9)
for w in(14,30):
    q,r,Y,t=[Z[f'{n}{w}'] for n in('q','r','Y','T')];P=[(q[k].mean(),Y[k].mean(),k.sum()) for a in np.arange(0,1,.1) for k in[(q>=a)&(q<a+.1)] if k.sum()>=200];x,y,n=np.array(P).T;ax[0].plot(x,y,'o',ms=8,color=C[w],mec='white',mew=1.2,label=f'{w} days')
    ds=[a for a in sorted(set(t)) if (t==a).sum()>=150];g=[100*(1-((q-Y)[t==a]**2).sum()/((r-Y)[t==a]**2).sum()) for a in ds];X=[dt.date(1858,11,17)+dt.timedelta(int(a)) for a in ds];ax[1].plot(X,g,'o',ms=7,color=C[w],mec='white',mew=1.2,label=f'{w} days');print(w,len(ds),np.sum(np.array(g)>0),min(g),max(g))
ax[0].set_xlabel('chance given by the forecast');ax[0].set_ylabel('share that really happened');ax[0].set_xlim(0,1);ax[0].set_ylim(0,1);ax[0].set_title('The chances hold',loc='left',fontsize=12);ax[0].legend(frameon=False,loc='upper left')
ax[1].axhline(0,color='#999999',lw=1);ax[1].set_ylabel('error smaller than that of the\naverage rate, per cent');ax[1].set_title('Better than the average rate at nearly every past date',loc='left',fontsize=12);ax[1].grid(axis='y',color='#e6e6e6',lw=.8);ax[1].set_axisbelow(True);ax[1].legend(frameon=False,loc='upper right',ncol=2)
ax[1].set_xticks([dt.date(y,1,1) for y in range(2023,2027)],[str(y) for y in range(2023,2027)]);ax[1].set_xlabel('date of the forecast');lo,hi=ax[1].get_ylim();ax[1].set_ylim(lo,hi+3);plt.tight_layout(w_pad=3);plt.savefig('backtest_1b.png')
