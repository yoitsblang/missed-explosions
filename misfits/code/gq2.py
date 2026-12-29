import json,sys,urllib.request,urllib.parse,os,time; from concurrent.futures import ThreadPoolExecutor
R={r['n']:r for r in json.load(open('rows.json'))+json.load(open('rows2.json'))}; O=json.load(open('gaiaq.json')) if os.path.exists('gaiaq.json') else {}
def one(r):
    k=str(r['n'])
    if k in O: return
    out={}
    for c,cols in (('I/356/qsocand','Source,z,PQSO'),):
        u='https://vizier.idia.ac.za/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':c,'-c':f"{r['ra']:.6f} {r['dec']:+.6f}",'-c.rs':1.2,'-out':cols})
        for a in range(3):
            try: t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=40).read().decode(); L=[l for l in t.splitlines() if l and l[0]!='#']; out[c]=[L[0].split('\t'),[x.split('\t') for x in L[3:]]] if len(L)>3 else None; break
            except Exception as e: time.sleep(3)
        else: return
    O[k]=out
if len(sys.argv)>1: L=[R[int(x)] for x in sys.argv[1:]]
else: L=list(R.values())
with ThreadPoolExecutor(3) as ex:
    for i,_ in enumerate(ex.map(one,L)):
        if i%40==39: json.dump(O,open('gaiaq.json','w')); print(i+1,len(O),flush=True)
json.dump(O,open('gaiaq.json','w')); print(len(O))
if len(sys.argv)>1: [print(x,O.get(x)) for x in sys.argv[1:]]
