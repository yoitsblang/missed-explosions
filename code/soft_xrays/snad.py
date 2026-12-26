# ZTF data-release light curves from the SNAD copy (no IRSA needed): cone search, clean points only
import urllib.request,json,sys,time
import numpy as np
def cone(ra,dec,r=1.5):
    for dr in ('latest','dr23','dr17'):
        u=f'https://db.ztf.snad.space/api/v3/data/{dr}/circle/full/json?ra={ra}&dec={dec}&radius_arcsec={r}'
        for k in range(3):
            try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60))
            except Exception as e: err=e; time.sleep(3*(k+1))
    return {'err':repr(err)}
def series(j):
    out={}
    for o,v in j.items():
        if not isinstance(v,dict): continue
        m=v['meta']; out.setdefault(m['filter'],[]).append((o,m,[(p['mjd'],p['mag'],p['magerr']) for p in v['lc'] if p.get('catflags',0)==0]))
    return out
def show(ra,dec,step=30,r=1.5):
    j=cone(ra,dec,r)
    if 'err' in j: print(j); return
    for f,L in sorted(series(j).items()):
        for o,m,p in L:
            p=np.array(p); 
            if len(p)<5: continue
            print(' ',f,o,len(p),'pts field',m.get('fieldid'),'median %.2f'%np.median(p[:,1]))
        P=np.array(sorted(x for o,m,q in L for x in q)); 
        for a in np.arange(58180,P[:,0].max()+step,step):
            w=P[(P[:,0]>=a)&(P[:,0]<a+step)]
            if len(w): print('   %s %d n%d med %.2f min %.2f (%.1f)'%(f,a,len(w),np.median(w[:,1]),w[:,1].min(),w[w[:,1].argmin(),0]))
if __name__=='__main__': show(float(sys.argv[1]),float(sys.argv[2]))
