# aurora nights by the frozen rule, without the storm index -> aur.json
import numpy as np,json
z=np.load('lines.npz'); R=z['R']; n=[str(x) for x in z['names']]; I=n.index; grp=np.where(R[:,0]<=2,0,1)   # APO / LCO
out=[]; X=R[:,I('O6300')]; Y=R[:,I('N5199')]; q=R[:,I('O6364')]/np.where(X==0,np.nan,X); m=R[:,2]; F=np.full(len(R),np.nan); FN=F.copy(); B=F.copy()
for g in (0,1):
    G=np.where(grp==g)[0]; nt=np.unique(m[G]); med={t:np.median(X[G[m[G]==t]]) for t in nt}; mn={t:np.median(Y[G[m[G]==t]]) for t in nt}
    for t in nt:
        k=nt[np.argsort(abs(nt-t))]; k=k[k!=t][:30]
        if len(k)<20: continue
        b=np.median([med[u] for u in k]); bn=np.median([mn[u] for u in k]); s=G[m[G]==t]; F[s]=X[s]/b; FN[s]=Y[s]/max(bn,1); B[s]=b
ok=(F>=5)&(q>.25)&(q<.42)&(FN>1); from datetime import date,timedelta
nights=sorted({(int(grp[i]),int(m[i])) for i in np.where(ok)[0]}); print('spectra',len(R),'nights APO',len(np.unique(m[grp==0])),'LCO',len(np.unique(m[grp==1])),'aurora nights',len(nights))
for g,t in nights:
    s=np.where((grp==g)&(m==t))[0]; print('APO' if g==0 else 'LCO',t,date(1858,11,17)+timedelta(t),'plates',len(s),'passing',int(ok[s].sum()),'factor max %.1f'%np.nanmax(F[s]),'6300 %.0f'%X[s].max(),'ratio %.2f'%np.median(q[s]),'5199 x%.1f'%np.nanmax(FN[s]),'5577 %.0f'%R[s,I('O5577')].max(),'4278 %.0f'%R[s,I('N2p4278')].max())
c=(F>=3)&~ok; print('between 3 and 5 or failing a check',len({(int(grp[i]),int(m[i])) for i in np.where(c)[0]})); np.savez('aur.npz',F=F,FN=FN,B=B,q=q,ok=ok,grp=grp); json.dump(nights,open('aur.json','w'))
