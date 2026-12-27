# 1) VSX (VizieR copy) within 12 arcsec for all 119 stars; 2) ALeRCE: do past eclipses show up as alerts of missing light?
import csv,json,urllib.request,urllib.parse,time,os
P='../../../';R=lambda f:list(csv.DictReader(open(P+f,encoding='utf8')))
S={}
for f in('calculated_eclipses/stars.csv','second_witness/second_witness.csv'):
    for r in R(f): S.setdefault(r['gaia_dr4'],(float(r['ra']),float(r['dec']),f[:4]))
def get(u,n=4):
    for k in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read().decode('utf8','replace')
        except Exception as e: er=e;time.sleep(4*(k+1))
    return 'ERR '+str(er)
def vsx(ra,de):
    t=get(f'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=B/vsx/vsx&-c={ra:.6f}%20{de:%2B.6f}&-c.rs=12&-out.add=_r&-out=OID,Name,Type,Period,RAJ2000,DEJ2000'.replace('{de:%2B.6f}','').replace(' ','%20') if 0 else 'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=B/vsx/vsx&-c='+urllib.parse.quote(f'{ra:.6f} {de:+.6f}')+'&-c.rs=12&-out.add=_r&-out=OID,Name,Type,Period')
    if t.startswith('ERR'): return t
    return [l.split('\t') for l in t.splitlines() if l and not l.startswith('#')][3:]
if __name__=='__main__':
    O=json.load(open('web.json')) if os.path.exists('web.json') else {}
    print('self-test, SV CMi:',vsx(112.7853,5.9801),flush=True)
    for i,(ra,de,w) in S.items():
        o=O.setdefault(i,{'w':w})
        if 'vsx' not in o or str(o['vsx']).startswith('ERR'): o['vsx']=vsx(ra,de)
        if 'al' not in o:
            t=get(f'https://api.alerce.online/ztf/v1/objects?ra={ra}&dec={de}&radius=2.5&page_size=20')
            if t.startswith('ERR'): print(i,t);continue
            A=[]
            for x in json.loads(t)['items']:
                q=json.loads(get(f"https://api.alerce.online/ztf/v1/objects/{x['oid']}/lightcurve"));A+=[(x['oid'],z['mjd'],z['fid'],z['magpsf'],z['sigmapsf'],z['isdiffpos'],z.get('magpsf_corr'),z.get('distnr'),z.get('has_stamp')) for z in q['detections']]
            o['al']=A
        json.dump(O,open('web.json','w'))
    print('END',len(O))
