import sys; sys.path[:0]=['F:/Clusters/nova/sn']; from spec import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
i='4779395527741126272'; o=spec(i); f,ax=plt.subplots(1,2,figsize=(15,9))
for a,b in zip(ax,('bp','rp')):
    V=o[b]; print(b,[(round(v[0],2),v[1]) for v in V])
    for k,(t,n,s) in enumerate(V):
        w=W[b]; m=(np.isfinite(w))&(np.isfinite(s))&((w>380)&(w<660) if b=='bp' else (w>640)&(w<960)); q=np.nanpercentile(s[m],95) or 1; a.plot(w[m],s[m]/q-k*.7,lw=1.4); a.text(w[m].max(),-k*.7+.2,f'{t:.2f} n{n}',fontsize=8)
    a.grid(alpha=.3); a.set_title(b)
for x in (656.3,): [a.axvline(x,color='r',lw=.6) for a in ax]
plt.tight_layout(); plt.savefig('F:/Clusters/nova/sn/slow/sp.png',dpi=70)
