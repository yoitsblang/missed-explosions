# VSX (variable stars), Milliquas (active cores), Catalina variables within 5" -> cross.json {oid:text or 'FAIL..'}.  cross.py <seconds> <file [[oid,ra,dec]]>
import csv,json,sys,time,os,urllib.request,urllib.parse
P='F:/Clusters/nova/holes/'; f=P+'cross.json'; O=json.load(open(f)) if os.path.exists(f) else {}; t0=time.time()
def get(a,d):
    for k in range(2):
        try:
            t=urllib.request.urlopen(urllib.request.Request('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':'B/vsx/vsx,VII/294/catalog,J/MNRAS/441/1186','-c':f'{a} {d}','-c.rs':5}),headers={'User-Agent':'research script'}),timeout=15).read().decode('utf8','replace')
            return t if '#RESOURCE' in t or '#INFO' in t or '#Name' in t or '#' in t else 'FAIL odd answer '+t[:60]
        except Exception as e: er='FAIL '+repr(e)[:80]; time.sleep(1)
    return er
def rows(t): return [l for l in t.splitlines() if l.strip() and not l.startswith(('Content-','DocumentRef')) and not l.startswith('#') and not set(l)<=set('- \t')]
if __name__=='__main__':
    L=[('CONTROL 3C273',187.27792,2.05239),('CONTROL SS Cyg',325.67842,43.58611)]+[tuple(x) for x in json.load(open(sys.argv[2]))]; L=[x for x in L if O.get(x[0],'FAIL').startswith('FAIL')]
    for o,a,d in L:
        if time.time()-t0>float(sys.argv[1]): print('time up'); break
        t=get(a,d); O[o]=t if t.startswith('FAIL') else '\n'.join(rows(t))
    json.dump(O,open(f+'.t','w')); os.replace(f+'.t',f); print('have',len(O),'failed',sum(v.startswith('FAIL') for v in O.values()),round(time.time()-t0),'s')
    for o,v in O.items():
        if v and not v.startswith('FAIL'): print(o,v.replace('\n',' || ')[:330])
