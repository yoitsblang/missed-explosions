# one light curve per flare, extra light in microjansky with the dust of our galaxy taken out.  source: Anilkumar and others 2026 (CC BY 4.0) if they have it, else public ZTF light curves (IRSA), else my own fits to ZTF photos
import json,os,zipfile,numpy as np
P='../../unrep/'; HP='../../holes/'; AX=dict(g=3.17,r=2.27,i=1.69); DU=json.load(open(P+'dust.json')); FP={'ZTF20abluzvg':'abluzvg','ZTF19aavvvza':'aavvvza','ZTF19aailksu':'aailksu'}; _z={}; LATE=dict(ZTF18aauefot=58750,ZTF18abwgaek=59400)
def bins(t,y,e,step,mn=1):
    q=np.floor(t/step); O=[]
    for k in np.unique(q):
        m=q==k
        if m.sum()>=mn: w=e[m]**-2.; O.append((t[m].mean(),(y[m]*w).sum()/w.sum(),max(w.sum()**-.5,.4)))
    return np.array(O).reshape(-1,3)
def get(o,step=10,src=None):
    if src in(None,'anil'):
        if not _z:
            z=_z['z']=zipfile.ZipFile(P+'tde/lit/anil/unknown_sources.zip'); _z['N']={n.split('/')[-1][:-4]:n for n in z.namelist() if n.endswith('.csv') and '__MACOSX' not in n}
        if o in _z['N']:
            from mtest import read
            H,t,y,e,fl=read(_z['z'],_z['N'][o]); R={}
            for b in 'gri':
                m=(fl==b+'.ztf')&np.isfinite(y)&(e>0)&(e<40)
                if m.sum()>3: R[b]=bins(t[m],y[m],e[m],step)
            for b in R:   # flare partly inside ZTF's reference photo: take the level of the quiet years after it as zero
                if o in LATE: v=R[b]; q=v[:,0]>LATE[o]; v[:,1]-=np.average(v[q,1],weights=v[q,2]**-2.) if q.sum()>5 else 0
            return R,'anil'
    if src in(None,'fp') and o in FP:
        R={}; t0={x['oid']:x for x in json.load(open(P+'left.json'))}[o]['firstmjd']
        for b in 'gri':
            p=HP+f'fp_{FP[o]}_z{b}.json'
            if os.path.exists(p):
                v=np.array(sorted((r['mjd'],r['flux']*.3631,r['err']*.3631) for r in json.load(open(p)).values())); q=(v[:,0]<t0-60)|(v[:,0]>t0+900); c=np.average(v[q,1],weights=v[q,2]**-2.) if q.sum()>3 else 0; v[:,1]-=c; v[:,1:]*=10**(.4*AX[b]*(DU.get(o) or 0)); R[b]=v
        return R,'fp'
    from plh import series
    R,_=series(o,step)
    for b in R: R[b][:,1:]*=10**(.4*AX[b]*(DU.get(o) or 0))
    return R,'irsa'
