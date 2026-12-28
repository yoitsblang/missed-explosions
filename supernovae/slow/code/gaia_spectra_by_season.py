# Gaia's coarse red and blue spectra of one event, stacked by season. xps.py <gaia id> <name> t0 t1 t2 ...
import csv,sys,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; sys.path.insert(0,'F:/Clusters'); from xp import arr,pwl; csv.field_size_limit(10**9); G=np.arange(6,54,.5)
s,n=sys.argv[1:3]; B=[float(v) for v in sys.argv[3:]]; R=list(csv.DictReader(open(f'F:/Clusters/pn/exp/{s}.csv'))); f,ax=plt.subplots(1,2,figsize=(15,5.5)); out={}
for a,b in zip(ax,('bp','rp')):
    wl=np.arange(330,680,.5) if b=='bp' else np.arange(620,1080,.5); u=pwl(b,wl); o=np.argsort(u); W=np.interp(G,u[o],wl[o],np.nan,np.nan)
    for i,(lo,hi) in enumerate(zip(B,B[1:])):
        V=[];E=[]
        for r in R:
            if not r[b+'_flux'] or not r[b+'_obs_time']: continue
            t=2010+float(r[b+'_obs_time'])/365.25
            if not lo<=t<hi: continue
            p,F,e=arr(r[b+'_pseudo_wavelength']),arr(r[b+'_flux']),arr(r[b+'_flux_error']); q=np.argsort(p); g=np.isfinite(F[q])
            if g.sum()>30: V.append(np.interp(G,p[q][g],F[q][g],np.nan,np.nan)); E.append(np.interp(G,p[q][g],e[q][g],np.nan,np.nan))
        if len(V)<2: print(b,lo,hi,len(V)); continue
        V=np.array(V); md=np.nanmedian(V,0); sd=1.48*np.nanmedian(abs(V-md),0)+.3; V[abs(V-md)>5*np.maximum(sd,np.nanmedian(sd))]=np.nan; m=np.nanmean(V,0); er=np.nanstd(V,0,ddof=1)/np.sqrt(np.isfinite(V).sum(0)); g=np.isfinite(W)&((W>400)&(W<670) if b=='bp' else (W>630)&(W<1040)); c=plt.cm.viridis(i/max(1,len(B)-1)); a.errorbar(W[g],m[g],er[g],color=c,label=f'{lo:.2f}-{hi:.2f}, {len(V)} visits',lw=1.6,elinewidth=.6); out[f'{b}{lo}']=dict(w=list(W[g]),f=list(m[g]),e=list(er[g]))
    a.set_ylim(-1,1.15*max([max(x['f']) for k,x in out.items() if k[:2]==b] or [1])); a.legend(); a.axhline(0,color='#ccc'); a.set_title(n+' '+b)
import json; json.dump(out,open(f'F:/Clusters/nova/chance/xps_{n}.json','w')); plt.tight_layout(); plt.savefig(f'F:/Clusters/nova/chance/xps_{n}.png',dpi=70)
