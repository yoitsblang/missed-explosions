import json,sys,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
nm=sys.argv[1]; a=np.array([l[:3] for l in json.load(open(f'spx/{nm}.json'))]); x,f,e=a.T; F=f/x**2*1e0  # ~W/m2/um shape
LN={'[S III]':.9069,'[S III] ':.9531,'He I':1.0833,'Paβ':1.2818,'[Fe II]':1.644,'Paα':1.8751,'He I ':2.0587,'H2':2.1218,'Brγ':2.1661,'Brβ':2.6259,'PAH':3.29,'Pfγ':3.7406,'Brα':4.0523,'[Mg IV]':4.487,'[Ar VI]':4.529,'Pfβ':4.6538}
R=np.where(x<1.11,41,np.where(x<1.64,41,np.where(x<2.42,41,np.where(x<3.82,35,np.where(x<4.42,110,130)))))
s=x/R/2.355; T=[]; names=[]
for n,l in LN.items(): T.append(np.exp(-.5*((x-(l if n!='PAH' else 3.29))/np.hypot(s,.02 if n=='PAH' else 0))**2)); names.append(n)
K=np.linspace(np.log(.74),np.log(5.02),9); B=[np.interp(np.log(x),K,np.eye(len(K))[i]) for i in range(len(K))]; A=np.array(T+B).T; w=1/np.hypot(e,.05*abs(f)+20)
for _ in range(6): c,*_=np.linalg.lstsq(A*w[:,None],f*w,rcond=None); r=(f-A@c)*w; sc=1.4826*np.median(abs(r-np.median(r))); w=np.where(abs(r)>5*sc,0,1/np.hypot(e,.05*abs(f)+20))
C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]))*max(1,sc**2)
for n,l,p,q in zip(names,LN.values(),c,np.diag(C)**.5):
    i=np.argmin(abs(x-l)); W=2.5066*l/R[i]/2.355; I=p*1e-29*2.998e14/l**2*W; dI=q/p*I if p else 0; print(f'{n:9s}{l:7.4f} peak {p:8.0f} +- {q:5.0f} uJy  {p/q:6.1f} s   {I*1e3*1e0:.3e} erg/s/cm2 +- {abs(dI)*1e3:.1e}  near points {(abs(x-l)<l/R[i]).sum()}')
fig,ax=plt.subplots(figsize=(15,6)); ax.errorbar(x,f,e,fmt='o',ms=3,lw=.6,color='#257de0'); g=np.argsort(x); ax.plot(x[g],(A@c)[g],color='#f47230',lw=1); ax.set_xscale('log'); ax.set_ylim(0,np.percentile(f,99.5)*1.15)
for n,l in LN.items(): ax.axvline(l,color='#bbb',lw=.7); ax.text(l,ax.get_ylim()[1],n,rotation=90,va='top',ha='right',fontsize=8)
ax.set_xticks([.8,1,1.5,2,2.5,3,4,5]); ax.set_xticklabels([.8,1,1.5,2,2.5,3,4,5]); fig.savefig(f'spx/{nm}.png',dpi=80,bbox_inches='tight')
