# how far from the centre of its galaxy: mean place of the ZTF alerts against the Pan-STARRS stack centre (and Legacy if known).  off.py oid... -> off.json
import sys,json,csv,io,math,urllib.request,urllib.parse,numpy as np
F='off.json'
try: O=json.load(open(F))
except Exception: O={}
get=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read().decode()
for o in sys.argv[1:] or json.load(open('zlist.json')):
    try:
        D=[d for d in json.loads(get(f'https://api.alerce.online/ztf/v1/objects/{o}/detections')) if d.get('magpsf_corr') or d['magpsf']]; a=np.array([d['ra'] for d in D]); b=np.array([d['dec'] for d in D]); m=np.array([d['magpsf'] for d in D]); w=10**(-.8*(m-m.min())); c=math.cos(math.radians(b.mean())); ra,de=(a*w).sum()/w.sum(),(b*w).sum()/w.sum(); n=len(D); sr=math.sqrt((w*(a-ra)**2).sum()/w.sum())*c*3600; sd=math.sqrt((w*(b-de)**2).sum()/w.sum())*3600; ne=w.sum()**2/(w*w).sum()
        t=list(csv.DictReader(io.StringIO(get('https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/stack.csv?'+urllib.parse.urlencode(dict(ra=ra,dec=de,radius=2/3600,pagesize=20))+'&columns=[raStack,decStack,raMean,decMean,primaryDetection,rPSFMag,rKronMag,iKronMag,iPSFMag]')))); P=[(math.hypot((ra-float(x['raMean']))*c,de-float(x['decMean']))*3600,(ra-float(x['raMean']))*c*3600,(de-float(x['decMean']))*3600,x['rKronMag'],x['rPSFMag'],x['iKronMag'],x['iPSFMag']) for x in t if x['primaryDetection'] in('1','1.0')]; p=min(P) if P else None
        O[o]=dict(ra=round(ra,6),dec=round(de,6),n=n,scatter=round(math.hypot(sr,sd),2),err=round(math.hypot(sr,sd)/math.sqrt(ne),2),ps1=p and [round(x,2) for x in p[:3]]+list(p[3:])); print(o,O[o],flush=True)
    except Exception as e: print(o,repr(e)[:100],flush=True)
json.dump(O,open(F,'w'),indent=0)
