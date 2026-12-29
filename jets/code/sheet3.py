import json,numpy as np,os; from search import *; from sheet2 import panel; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
O=json.load(open('cand_sv.json')); Q=np.load('sdssv/sv.npz'); ix={str(a):k for k,a in enumerate(Q['I'])}; F,V=Q['F'],Q['V']; rng=np.random.default_rng(31); N=json.load(open('newlist.json')); have={x[0] for k in('firm','lim') for x in N[k]}
U=[(i,o,None) for i,o in O.items() if o['typ'] and not o['known']>0 and i not in have]; KN=[(i,o,None) for i,o in O.items() if o['typ'] and o['known']>0]; FA=[(i,q,q) for i,o in O.items() for q in o['false'] if q['typ']]; J=U+[KN[k] for k in rng.choice(len(KN),25,replace=False)]+FA; rng.shuffle(J); print('to look at',len(J),'new',len(U),'false',len(FA)); os.makedirs('sh3',exist_ok=True); key=[]
for s in range(0,len(J),12):
    fig,ax=plt.subplots(6,2,figsize=(22,17))
    for k,(a,(i,o,fl)) in enumerate(zip(ax.T.ravel(),J[s:s+12])):
        tm=T0 if fl is None else T0[::-1]; el=EL if fl is None else [(n,l,w) for (n,_,w),l in zip(EL,o['el'])]; al=AL if fl is None else [(n,l,w) for (n,_,w),l in zip(AL,o['al'])]; j=ix[O[i]['sid']]; panel(a,F[j].astype(float),V[j].astype(float),o['z'],tm,el,al,str(s+k+1)); key.append(dict(k=s+k+1,i=i,false=fl is not None,z=o['z']))
    plt.tight_layout(h_pad=.3,w_pad=.5); plt.savefig(f'sh3/e{s//12+1:02d}.png',dpi=72); plt.close(fig)
json.dump(key,open('key3.json','w'))
