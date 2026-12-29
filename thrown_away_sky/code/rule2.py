# rule 2 (fixed 29 Dec 2026, before the storm index of the newer nights was looked at) -> rule2.npz in the format of dst.py
import numpy as np; from datetime import date,timedelta
z=np.load('lines.npz'); R=z['R']; n=[str(x) for x in z['names']]; I=n.index; grp=np.where(R[:,0]<=2,0,1); X=R[:,I('O6300')]; Y=R[:,I('N5199')]; O=R[:,I('OH8885')]; q=R[:,I('O6364')]/np.where(X==0,np.nan,X); m=R[:,2]; F=np.full(len(R),np.nan); FN=F.copy()
for g in (0,1):
    G=np.where(grp==g)[0]; nt=np.unique(m[G]); M={k:{t:np.nanmedian(v[G[m[G]==t]]) for t in nt} for k,v in dict(X=X,Y=Y,O=O).items()}
    for t in nt:
        k=nt[np.argsort(abs(nt-t))]; k=k[k!=t][:30]
        if len(k)<20: continue
        s=G[m[G]==t]; b={a:np.nanmedian([M[a][u] for u in k]) for a in 'XYO'}; o=O[s]/b['O']; F[s]=X[s]/b['X']/np.where(o>1.5,o,1); FN[s]=Y[s]/max(b['Y'],1)
ok=(F>=9)&(q>.25)&(q<.42)&(FN>1); np.savez('rule2.npz',F=F,FN=FN,q=q,ok=ok,grp=grp)
for lo,hi,l in ((0,59000,'old'),(59000,1e6,'newer')):
    s=(m>=lo)&(m<hi); nt=sorted({(int(grp[i]),int(m[i])) for i in np.where(s&ok)[0]}); print(l,'spectra',s.sum(),'nights',len({(a,b) for a,b in zip(grp[s],m[s])}),'strong',len(nt))
    for g,t in nt: k=np.where((grp==g)&(m==t))[0]; j=k[np.nanargmax(F[k])]; print('  ','APO' if g==0 else 'LCO',t,date(1858,11,17)+timedelta(t),'x%.1f'%F[j],'6300 %.0f ratio %.2f'%(X[j],q[j]),'5199 x%.1f'%FN[j],'4278 %.0f 3914 %.0f'%(R[j,I('N2p4278')],R[j,I('N2p3914')]))
c=(F>=9)&~ok&(m>59000); print('strong but failing a check (newer):',[(int(m[i]),round(F[i],1),round(q[i],2),round(FN[i],1)) for i in np.where(c)[0]])
