# SPHEREx cutouts for one place: sx1.py name ra dec bands -> sxb/<name>/*.fits (EPSF table dropped)
import sys,csv,io,os,re,time,urllib.request,urllib.parse; from concurrent.futures import ThreadPoolExecutor
name,ra,dec,bands=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4].split(','); O=f'sxb/{name}/'; os.makedirs(O,exist_ok=True); H={'User-Agent':'research script'}
from astropy.io import fits
def get(u,n=4):
    for k in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=120).read()
        except Exception as e: err=e; time.sleep(3+4*k)
    raise err
q=f"SELECT obs_id,obs_collection,energy_bandpassname,t_min,access_url FROM spherex.obscore WHERE CONTAINS(POINT('ICRS',{ra},{dec}),s_region)=1"
R=[r for r in csv.DictReader(io.StringIO(get('https://irsa.ipac.caltech.edu/TAP/sync?FORMAT=csv&QUERY='+urllib.parse.quote(q)).decode())) if r['energy_bandpassname'][-2:] in bands]
S={}
for r in R:   # same exposure in both releases: keep DR1
    k=(r['obs_id'],r['energy_bandpassname'][-2:]); 
    if k not in S or r['obs_collection']=='spherex_dr1': S[k]=r
def one(k):
    f=O+k[0]+'_'+k[1]+'.fits'
    if os.path.exists(f): return 0
    try:
        t=get(S[k]['access_url']).decode(); u=re.search(r'https://\S+?/level2_\S+?\.fits',t).group(0); b=get(f'{u}?center={ra},{dec}&size=0.17'); h=fits.open(io.BytesIO(b)); h=fits.HDUList([x for x in h if x.name not in('EPSF','PSF')]); h.writeto(f+'.tmp',overwrite=True); os.replace(f+'.tmp',f); return 1
    except Exception as e: print(k,repr(e)[:120],flush=True); return -1
t=time.time(); z=list(ThreadPoolExecutor(5).map(one,S)); print(name,len(S),'pictures; new',z.count(1),'faults',z.count(-1),'%.0f s'%(time.time()-t))
