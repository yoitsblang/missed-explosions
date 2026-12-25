# all public + waiting events against VSX, Milliquas, Catalina CVs (VizieR mirror at Harvard) and SIMBAD (mirror).  xcheck_all.py <part>/<parts>  -> xcheck_all_<part>.json
import csv,json,sys,time,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor as TP
P='F:/Clusters/nova/sn/'; D='C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/'; p,n=map(int,sys.argv[1].split('/')); t0=time.time()
R=[(r['name'],r['ra_deg'],r['dec_deg']) for f in('list.csv','small_galaxies.csv') for r in csv.DictReader(open(D+f,encoding='utf8'))][p::n]
R=[('CONTROL 3C273','187.27792','2.05239'),('CONTROL SS Cyg','325.67842','43.58611')][p:p+1]+R
def get(u):
    for k in range(2):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=12).read().decode('utf8','replace')
        except Exception as e: er='FAIL '+repr(e)[:80]
    return er
def job(r):
    if time.time()-t0>58: return r[0],'FAIL not reached'
    t=get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':'B/vsx/vsx,VII/294/catalog,J/MNRAS/441/1186','-c':f'{r[1]} {r[2]}','-c.rs':5}))
    ok=t.startswith('FAIL') or '#' in t; return r[0],t if ok else 'FAIL odd answer '+t[:60]
with TP(2) as q: O=dict(q.map(job,R))
json.dump(O,open(P+f'xcheck_all_{p}.json','w'),indent=1); bad=[k for k,v in O.items() if v.startswith('FAIL')]
print('part',p,len(R),'asked, failed',bad,round(time.time()-t0),'s')
for k,v in O.items():
    b=[l for l in v.splitlines() if l.strip() and not l.startswith('#') and not set(l)<=set('- \t')]
    if b and k not in bad: print(k,' || '.join(b)[:700])
