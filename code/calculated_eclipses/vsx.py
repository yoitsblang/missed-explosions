# WARNING: takes a database fault of the server (STDB_ERR) for "not listed". Use viz.py instead. Kept as it was used.
import sys,urllib.request,time,re,json
from geo import *
def vs(ra,dec,r=10,src='B/vsx/vsx',out='Name,Type,Period,max,min,_r'):
    u=f'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source={src}&-c={ra:.5f}{dec:+.5f}&-c.rs={r}&-out={out}&-out.max=5'
    for k in range(3):
        try: x=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read().decode('utf8','replace');break
        except Exception as e: x=None;time.sleep(4)
    if x is None: return 'FAILED'
    L=[l for l in x.split('\n') if l.strip() and not l.startswith('#')];return [' | '.join(l.split('\t')) for l in L[3:]]
if __name__=='__main__':
    o=load();ix={i:k for k,i in enumerate(o['id'])};print('control',vs(310.17470,40.93096,400)[:2])
    for l in open(sys.argv[1]):
        if l[:1].isdigit(): i=int(l.split()[0]);k=ix[i];print(i,round(o['period'][k],1),vs(o['ra'][k],o['dec'][k]),flush=True);time.sleep(.5)
