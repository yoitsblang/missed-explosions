# VizieR (Harvard mirror) reader that does not take a server fault for "not listed". viz(...) returns rows, [] only if the server really searched, raises otherwise
import urllib.request,urllib.parse,time
class VizFault(Exception): pass
def raw(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=90).read().decode('utf8','replace')
def viz(src,ra,de,rs,out,tries=8,wait=3):
    u=f'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source={src}&-c='+urllib.parse.quote(f'{ra:.6f}{de:+.6f}')+f'&-c.rs={rs}&-out='+urllib.parse.quote(out,safe=',*');er=''
    for a in range(tries):
        try: t=raw(u)
        except Exception as e: er=str(e)[:80];time.sleep(wait*(a+1));continue
        # rule of soft_xrays/vz.py: a fault carries STDB_ERR or QUERY_STATUS=ERROR; a true empty answer still echoes the question (MaxTuples / Constraint)
        if 'STDB_ERR' in t or 'QUERY_STATUS=ERROR' in t or not ('MaxTuples' in t or '#Constraint' in t or '#Table' in t): er='server fault';time.sleep(wait*(a+1));continue
        L=[l for l in t.splitlines() if l and not l.startswith('#')];d=[n for n,l in enumerate(L) if l.startswith('---')]
        return [[x.strip() for x in l.split('\t')] for l in L[d[0]+1:]] if d else []
    raise VizFault(f'{src} {ra:.4f} {de:.4f}: {er}')
