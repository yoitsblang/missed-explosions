import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,sys,numpy as np,fit; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy.ndimage import gaussian_filter1d
K=json.load(open('key.json'));K2=json.load(open('key2.json')); n=int(sys.argv[2]); zs=[float(a) for a in sys.argv[3:]]; t=K[n-1] if n<500 else K2[n-501]; X=10**fit.G; f,w=fit.spec(t); m=w>0; g=gaussian_filter1d(np.interp(X,X[m],f[m]),2)
fig,ax=plt.subplots(3,1,figsize=(18,12))
L=(('Lya',1215.7),('NV',1240.8),('SiII',1260.4),('OI',1303.5),('CII',1335.3),('SiIV',1393.8),('SiIV',1402.8),('NIV]',1486),('SiII',1526.7),('CIV',1549),('FeII',1608),('HeII',1640),('OIII]',1665),('AlII',1670.8),('AlIII',1857.7),('CIII]',1908.7),('FeIII',2073),('FeII2344',2344.2),('FeII2382',2382.8),('FeII2600',2600.2),('MgII',2799.1),('NeV',3426.8),('OII',3728.8),('CaK',3934.8),('Hb',4862.7),('OIII',5008.2))
for a,(l,h) in zip(ax,((3600,5700),(5600,7700),(7600,9820))):
    i=(X>l)&(X<h); a.plot(X[i],f[i],c='#ccc',lw=.5); a.plot(X[i],g[i],c='#257de0'); a.set_ylim(min(0,g[i].min()),np.percentile(g[i],99.8)*1.12); a.set_xlim(l,h)
    for z,c,v in zip(zs,('#d62728','#1a9641'),('top','bottom')):
        for nm,q in L:
            x=q*(1+z)
            if l<x<h: a.axvline(x,c=c,lw=.7); a.text(x,a.get_ylim()[1],nm,fontsize=8,color=c,va=v)
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=65)
