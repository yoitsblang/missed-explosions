# late plateau test on every flare of Anilkumar+ 2026: known torn stars, supernovae, active cores (calibration) and the 6,030 unknown ones.  level 2+ years after the peak minus level before the flare, year by year  -> plat_<class>.json
import json,zipfile,sys,numpy as np
from mtest import read; from ser import bins; from plateau import lev
def meas(R):
    g,r=R.get('g'),R.get('r')
    if g is None or r is None or len(g)<15 or len(r)<15: return
    w=np.array([np.average(r[max(0,i-1):i+2,1],weights=r[max(0,i-1):i+2,2]**-2.) for i in range(len(r))]); wg=np.array([np.average(g[max(0,i-1):i+2,1],weights=g[max(0,i-1):i+2,2]**-2.) for i in range(len(g))]); ok=g[:,2]<np.percentile(g[:,2],80)*1.5; i=int(np.where(ok,wg,-9e9).argmax()); tp,pk=g[i,0],wg[i]
    if pk<=0: return
    q0=np.median(g[g[:,0]<tp-200,1]) if (g[:,0]<tp-200).sum()>3 else 0; up=[k for k in range(i) if wg[k]-q0<.12*(pk-q0)]; t0=g[up[-1],0]-40 if up else tp-150; O=dict(tp=round(float(tp)),pk=round(float(pk),1))
    for b,v in(('g',g),('r',r)):
        a=lev(v,v[:,0]<t0)
        if a is None: return
        q=v[(v[:,0]<t0)]; O[b+'0']=[round(float(x),2) for x in(a[0],a[1],1.48*np.median(abs(q[:,1]-np.median(q[:,1]))),np.median(q[:,2]))]+[a[2],round(float(np.ptp(q[:,0])))]
        O[b]=[(lambda z:z and [round(float(z[0]-a[0]),1),round(float(np.hypot(z[1],a[1])),1),z[2]])(lev(v,(v[:,0]>tp+x)&(v[:,0]<tp+x+365))) for x in(365,730,1095,1460,1825)]
    return O
if __name__=='__main__':
    for c in sys.argv[1:]:
        z=zipfile.ZipFile(f'lit/anil/{c}_sources.zip'); N=[n for n in z.namelist() if n.endswith('.csv') and '__MACOSX' not in n]; O={}
        for k,n in enumerate(N):
            try: H,t,y,e,fl=read(z,n); R={b:bins(t[m],y[m],e[m],10) for b in 'gr' for m in[(fl==b+'.ztf')&np.isfinite(y)&(e>0)&(e<40)] if m.sum()>10}; x=meas(R)
            except Exception as ex: continue
            if x: O[n.split('/')[-1][:-4]]=x
            if k%500==0: print(c,k,len(N),len(O),flush=True)
        json.dump(O,open(f'plat_{c}.json','w')); print('END',c,len(N),len(O),flush=True)
