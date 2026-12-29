import sys,csv,io; sys.path.insert(0,'DATA/zaudit')
import urllib.request,urllib.parse
def viz(src,cons,out,mx=5000):
    p=[('-source',src),('-out.max',str(mx)),('-out',out)]+[(k,v) for k,v in cons.items()]
    u='https://vizier.idia.ac.za/viz-bin/asu-tsv?'+urllib.parse.urlencode(p); t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=100).read().decode('utf8','replace')
    L=[l for l in t.splitlines() if l and l[0]!='#']; return [l.split('\t') for l in L]
