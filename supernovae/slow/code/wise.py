import urllib.request,urllib.parse,csv,io,numpy as np,time
U='https://irsa.ipac.caltech.edu/TAP/async'
def q(s):
    d=urllib.parse.urlencode(dict(QUERY=s,LANG='ADQL',FORMAT='csv',PHASE='RUN',REQUEST='doQuery')).encode(); r=urllib.request.urlopen(urllib.request.Request(U,data=d,headers={'User-Agent':'research script'}),timeout=60); u=r.geturl()
    for _ in range(40):
        time.sleep(5); p=urllib.request.urlopen(u+'/phase',timeout=60).read().decode().strip()
        if p in('COMPLETED','ERROR','ABORTED'): break
    return urllib.request.urlopen(u+'/results/result',timeout=60).read().decode() if p=='COMPLETED' else p
o=q("select ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,qual_frame,cc_flags from neowiser_p1bs_psd where contains(point('ICRS',ra,dec),circle('ICRS',64.6795,-53.5449,0.0014))=1"); open('F:/Clusters/nova/sn/slow/neo.csv','w').write(o)
R=list(csv.DictReader(io.StringIO(o))); print(len(R)); f=lambda x:float(x) if x not in('','null') else np.nan
A=np.array([(2000+(f(r['mjd'])-51544.5)/365.25,f(r['w1mpro']),f(r['w2mpro']),f(r['w1sigmpro'])) for r in R]); k=np.round((A[:,0]-2014.2)*2)
for j in np.unique(k): m=k==j; print(round(np.median(A[m,0]),2),m.sum(),'W1 %.2f +- %.2f'%(np.nanmedian(A[m,1]),np.nanstd(A[m,1])/m.sum()**.5),'W2 %.2f (%d)'%(np.nanmedian(A[m,2]),np.isfinite(A[m,2]).sum()))
