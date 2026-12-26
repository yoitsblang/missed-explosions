import urllib.request,urllib.parse,time,re,sys,gzip
B='https://gea.esac.esa.int/tap-server/tap/async'; U={'User-Agent':'research script'}
class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): return None
op=urllib.request.build_opener(NR)
def job(q,out):
    d=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',PHASE='RUN',QUERY=q)).encode()
    try: r=op.open(urllib.request.Request(B,d,U),timeout=90); loc=r.headers.get('Location')
    except urllib.error.HTTPError as e: loc=e.headers.get('Location'); print(e.code,loc,flush=True)
    t=time.time()
    while time.time()-t<3000:
        time.sleep(8)
        try: p=urllib.request.urlopen(urllib.request.Request(loc+'/phase',headers=U),timeout=60).read().decode().strip()
        except Exception as e: print(repr(e)[:80],flush=True); continue
        if p not in('EXECUTING','QUEUED','PENDING'): break
    print(out,p,round(time.time()-t),flush=True)
    if p=='COMPLETED':
        s=urllib.request.urlopen(urllib.request.Request(loc+'/results/result',headers=U),timeout=900).read()
        if s[:2]==b'\x1f\x8b': s=gzip.decompress(s)
        open(out,'wb').write(s); print(out,len(s),s.count(b'\n'),flush=True)
    else: print(urllib.request.urlopen(urllib.request.Request(loc+'/error',headers=U),timeout=60).read()[:500],flush=True)
C='source_id,ra,dec,pmra,pmdec,parallax,phot_g_mean_mag AS g,phot_bp_mean_mag AS bp,phot_rp_mean_mag AS rp,ruwe'
import os
def rng(a,b):
    f=f'pp_{a}_{b}.csv'
    if not(os.path.exists(f) and open(f,'rb').read().count(b'\n')<=50000):
        job(f'SELECT {C} FROM gaiadr3.gaia_source WHERE pm>={a} AND pm<{b}',f)
    if open(f,'rb').read().count(b'\n')>50000: os.remove(f); m=round((a+b)/2,3); rng(a,m); rng(m,b)
for a,b in((200,250),(175,200),(162,175),(150,162),(140,150),(131,140),(123,131),(117,123),(112,117),(107,112),(103,107),(100,103)): rng(a,b)
print('END')
