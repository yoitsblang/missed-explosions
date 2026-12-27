import numpy as np,json,csv,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import cal3 as c
O='../../';plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
f,ax=plt.subplots(1,3,figsize=(13.5,4.3));w=30;res={}
for w,col in((14,'#1d4ed8'),(30,'#c2410c')):
    i=c.W==w;F=c.feat(i);Y=c.y[i];fo=c.fold[i];q=np.zeros(len(Y));q0=q.copy();B=np.stack([np.ones(len(Y)),c.L(c.p0[i])],1)
    for k in range(5): q[fo==k]=1/(1+np.exp(-F[fo==k]@c.logit(F[fo!=k],Y[fo!=k])));q0[fo==k]=1/(1+np.exp(-B[fo==k]@c.logit(B[fo!=k],Y[fo!=k])))
    if w==14: q=np.minimum(q,.75)
    b=np.linspace(0,1,11);x=[];y=[]
    for a,e in zip(b[:-1],b[1:]):
        k=(q>=a)&(q<e)
        if k.sum()>100: x.append(q[k].mean());y.append(Y[k].mean())
    ax[0].plot(x,y,'o-',color=col,ms=5,label=f'next {w} days ({len(Y):,} forecasts)');T=c.T[i];g=(q0-Y)**2-(q-Y)**2;U=[t for t in np.unique(T) if (T==t).sum()>30];ax[1].plot([2022+(t-59580)/365.25 for t in U],[100*g[T==t].mean()/((q0[T==t]-Y[T==t])**2).mean() for t in U],'o',color=col,ms=4.5,label=f'next {w} days')
ax[0].plot([0,1],[0,1],color='#999',lw=1,zorder=0);ax[0].set_xlabel('what the forecast said');ax[0].set_ylabel('how often it happened');ax[0].set_title('Past forecasts: odds that hold',loc='left',fontsize=11);ax[0].legend(frameon=False,fontsize=9)
ax[1].axhline(0,color='#999',lw=1);ax[1].set_ylabel('better than the average rate, %');ax[1].set_title('Every past month on its own',loc='left',fontsize=11);ax[1].legend(frameon=False,fontsize=9,loc='upper right');ax[1].set_ylim(-8,17)
R=[float(r['p_30d']) for r in csv.DictReader(open(O+'forecast_2026-12-27.csv',encoding='utf8'))];ax[2].hist(R,np.arange(0,1.01,.05),color='#475569');ax[2].set_xlabel('chance of an outburst, 28 Dec 2026 to 27 Jan 2027');ax[2].set_ylabel('stars');ax[2].set_title(f'The forecast: {len(R):,} stars',loc='left',fontsize=11)
plt.tight_layout();plt.savefig(O+'backtest.png',dpi=130)
