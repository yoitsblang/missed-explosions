import urllib.request,urllib.parse,time,re
q="SELECT GAIA_HEALPIX_INDEX(3,source_id) AS h, COUNT(*) AS n, AVG(pmra) AS pa, AVG(pmdec) AS pd, AVG(phot_g_mean_mag) AS g FROM gaiadr3.gaia_source WHERE random_index<40000000 AND phot_g_mean_mag BETWEEN 14.5 AND 18 AND pm IS NOT NULL AND pm<100 GROUP BY h"
u='https://gea.esac.esa.int/tap-server/tap/async'
d=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',PHASE='RUN',QUERY=q)).encode()
r=urllib.request.urlopen(urllib.request.Request(u,data=d,headers={'User-Agent':'research script'}),timeout=100); j=r.geturl(); print(j,flush=True)
for i in range(60):
    p=urllib.request.urlopen(j+'/phase',timeout=60).read().decode(); 
    if p in('COMPLETED','ERROR','ABORTED'): break
    time.sleep(10)
print(p,flush=True)
s=urllib.request.urlopen(j+('/results/result' if p=='COMPLETED' else '/error'),timeout=100).read().decode(); open('pmmap.csv','w').write(s); print(s[:300],len(s))
