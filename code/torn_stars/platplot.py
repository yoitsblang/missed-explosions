import json,sys,zipfile,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from mtest import read; from ser import bins
yr=lambda t:2018+(t-58119)/365.25; L=sys.argv[2:]; O=json.load(open('plat_unknown.json')); z=zipfile.ZipFile('lit/anil/unknown_sources.zip'); N={n.split('/')[-1][:-4]:n for n in z.namelist() if n.endswith('.csv') and '__MACOSX' not in n}
nc=4; nr=-(-len(L)//nc); F,X=plt.subplots(nr,nc,figsize=(17,2.7*nr),squeeze=False)
for a,o in zip(X.flat,L):
    H,t,y,e,fl=read(z,N[o]); x=O[o]
    for b,c in(('r','#d1495b'),('g','#2a9d50')):
        m=(fl==b+'.ztf')&np.isfinite(y)&(e>0)&(e<40); v=bins(t[m],y[m],e[m],15); v=v[v[:,2]<np.percentile(v[:,2],85)*1.4]; a.errorbar(yr(v[:,0]),v[:,1]-x[b+'0'][0],v[:,2],fmt='o',ms=2.8,lw=.6,color=c)
    a.axhline(0,color='k',lw=.6); a.set_ylim(-.15*x['pk'],1.15*x['pk']); a.set_xlim(2018,2025); a.set_title(o,fontsize=10,loc='left')
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=62)
