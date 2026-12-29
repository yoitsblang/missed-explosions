import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,sys,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.collections import PolyCollection
q=np.load('lr2.npz'); BG='#0b0d12'; INK='#e9ecf3'; MUT='#8b93a7'
x=np.arange(-1.25,1.25,.001); cm=plt.get_cmap('turbo'); col=lambda v:cm(.08+.84*(v-x[0])/(x[-1]-x[0]))
R=(('people','People','214 wrong distances in old surveys, most read by eye from glass plates',.007),('pipe','A computer program','5,449 wrong distances out of 314,844, Sloan survey',.004),('qn','A neural network','733 wrong distances out of 311,357, the same quasars',.005))
fig,ax=plt.subplots(3,1,figsize=(15,12.2),sharex=True,facecolor=BG); plt.subplots_adjust(left=.035,right=.985,top=.855,bottom=.085,hspace=.34)
lab=dict(people=[(.236,'carbon taken\nfor hydrogen'),(-.383,'carbon taken\nfor magnesium'),(-.592,'carbon taken\nfor magnesium'),(-.834,'hydrogen taken\nfor magnesium'),(.592,'magnesium taken\nfor carbon')],
 pipe=[(.236,'carbon taken\nfor hydrogen'),(.834,'magnesium taken\nfor hydrogen'),(-.592,'carbon taken\nfor magnesium'),(-.852,'magnesium taken\nfor hydrogen')],
 qn=[(.236,'carbon taken\nfor hydrogen'),(-.592,'carbon taken\nfor magnesium'),(-.383,'carbon taken\nfor magnesium'),(.592,'magnesium taken\nfor carbon'),(.834,'magnesium taken\nfor hydrogen')])
for a,(k,t,s,w) in zip(ax,R):
    v=q[k]; y=np.exp(-.5*((x[:,None]-v[None,:])/w)**2).sum(1) if len(v)<2000 else sum(np.exp(-.5*((x[:,None]-c[None,:])/w)**2).sum(1) for c in np.array_split(v,12)); y=y/y.max(); a.set_facecolor(BG)
    for lw,al in((9,.05),(5,.09),(2.6,.2)):
        for i in range(0,len(x)-6,6): a.plot(x[i:i+7],y[i:i+7],color=col(x[i]),lw=lw,alpha=al,solid_capstyle='round')
    a.add_collection(PolyCollection([[(x[i],0),(x[i],y[i]),(x[i+1],y[i+1]),(x[i+1],0)] for i in range(len(x)-1)],facecolors=[col(z) for z in x[:-1]],alpha=.55,lw=0))
    for i in range(0,len(x)-6,6): a.plot(x[i:i+7],y[i:i+7],color=col(x[i]),lw=1.5)
    a.set_ylim(0,1.6); a.set_xlim(x[0],x[-1]); a.set_yticks([]); [a.spines[z].set_visible(False) for z in('top','left','right')]; a.spines['bottom'].set_color('#333a4a'); a.axvline(0,color='#333a4a',lw=1,ls=(0,(3,4)))
    a.text(x[0]+.005,1.6,t,color=INK,fontsize=19,weight='bold',va='top'); a.text(x[0]+.005,1.42,s,color=MUT,fontsize=12.5,va='top')
    for u,l in lab[k]:
        j=(abs(x-u)<.022).nonzero()[0]; j=j[y[j].argmax()]; a.text(x[j]+(0 if k!='qn' else .03 if abs(u+.592)<.01 else -.03 if abs(u+.383)<.01 else 0),y[j]+.045,l,color=INK,fontsize=11.5,ha='center' if k!='qn' else 'right' if abs(u+.592)<.01 else 'left' if abs(u+.383)<.01 else 'center',va='bottom',linespacing=1.15)
    a.tick_params(colors=MUT,labelsize=13,length=5)
T=[1/3,.5,2/3,1,1.5,2,3]; ax[-1].set_xticks(np.log(T)); ax[-1].set_xticklabels(['÷3','÷2','÷1.5','right','x1.5','x2','x3'])
ax[-1].set_xlabel('How far off the stretching of the light was:  left = too near,  right = too far',color=INK,fontsize=14,labelpad=10)
fig.text(.035,.965,'The spectrum of mistakes',color=INK,fontsize=30,weight='bold',va='top'); fig.text(.035,.915,'How people, a program and a neural network get lost in the universe. Every spike is one element mistaken for another.',color=MUT,fontsize=15.5,va='top')
fig.text(.985,.012,'Data: Sloan DR16Q (Lyke and others 2020), Milliquas, SPHEREx. Chart: Brandon Lang with AI',color=MUT,fontsize=10,ha='right')
o='REPO/mixups/'; plt.savefig(o+'mistakes.png',dpi=110,facecolor=BG)
