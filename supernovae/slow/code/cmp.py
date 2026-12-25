import sys; sys.path[:0]=['F:/Clusters/nova/sn']; from spec import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
A,B='4779395527741126272','1019051600243651712'; f,ax=plt.subplots(2,2,figsize=(16,13)); from scipy.ndimage import gaussian_filter1d as gf
for r,i in enumerate((A,B)):
    o=spec(i)
    for a,b in zip(ax[r],('bp','rp')):
        V=o[b]; w=W[b]
        # bins of about 4 months
        S=[v for v in V if not (i==A and abs(v[0]-2015.88)<.01)]; G_=[]
        for v in S:
            if G_ and v[0]-G_[-1][0][0]<.34: G_[-1].append(v)
            else: G_.append([v])
        for k,g in enumerate(G_):
            s=np.nansum([x[2]*x[1] for x in g],0)/sum(x[1] for x in g); m=np.isfinite(w)&np.isfinite(s)&((w>390)&(w<660) if b=='bp' else (w>640)&(w<960)); q=np.nanmedian(s[m]); a.plot(w[m],s[m]/q-k*1.0,lw=1.5); a.text(w[m].max()-6,-k+1.2,f'{g[0][0]:.2f}-{g[-1][0]:.2f} ({sum(x[1] for x in g)})',fontsize=8,ha='right')
            if b=='rp':
                z=(w>650)&(w<715)&np.isfinite(s); c=np.polyfit(np.r_[w[(w>645)&(w<655)],w[(w>712)&(w<725)]],np.r_[s[(w>645)&(w<655)],s[(w>712)&(w<725)]],1); y=np.clip(s-np.polyval(c,w),0,None)*z; y=np.nan_to_num(y); pk=w[np.argmax(y)]; cen=(y*w).sum()/y.sum() if y.sum() else 0; ew=np.nansum((s/np.polyval(c,w)-1)[z]*-np.gradient(w)[z] if np.gradient(w)[z].mean()<0 else (s/np.polyval(c,w)-1)[z]*np.gradient(w)[z])
                z2=(w>850)&(w<930)&np.isfinite(s); c2=np.polyfit(np.r_[w[(w>815)&(w<845)],w[(w>930)&(w<950)]],np.r_[s[(w>815)&(w<845)],s[(w>930)&(w<950)]],1); y2=np.nan_to_num(np.clip(s-np.polyval(c2,w),0,None)*z2); print(i[-5:],f'{g[0][0]:.2f}','Ha peak %.1f centroid %.1f EW %.0f nm'%(pk,cen,ew),'Ca peak %.1f centroid %.1f'%(w[np.argmax(y2)],(y2*w).sum()/max(1e-9,y2.sum())))
        a.grid(alpha=.3); a.set_title(('new one' if i==A else 'iPTF14hls')+' '+b)
        for x in ((656.3,866.) if b=='rp' else (486.1,589.3)): a.axvline(x*1.0344,color='r',lw=.7,ls='--')
plt.tight_layout(); plt.savefig('F:/Clusters/nova/sn/slow/cmp.png',dpi=62)
