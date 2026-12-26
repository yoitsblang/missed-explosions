# does the place also vary OUTSIDE the flare? all public ZTF photometry within 1.5" (IRSA) -> dr.json {oid:{...}}   drchk.py [n]
import json,urllib.request,urllib.parse,csv,io,math,time,os,collections,sys,numpy as np; from concurrent.futures import ThreadPoolExecutor
P='F:/Clusters/nova/unrep/'; J=json.load(open(P+'judged.json')); PS=json.load(open(P+'ps1.json')); LF={x['oid']:x for x in json.load(open(P+'left.json'))}; F=P+'dr.json'; O=json.load(open(F)) if os.path.exists(F) else {}
KL=json.load(open(P+'klass.json'))
for k_ in KL.values(): b_=k_['best']; k_['A']=bool(b_ and b_['rise']>=.5 and b_['fall']>=.5 and k_['nights']>=8 and not k_['point'])
EY=json.load(open(P+'eye.json')); N3={o for o in J if EY.get(o)=='ok' and o not in KL}
def pri(o):
    v=J[o]; q=[r for r in PS.get(o,[]) if r[0]<.6]; pt=bool(q) and (lambda r:max([r[i]-r[i+4] for i in(1,2,3) if r[i]>0 and r[i+4]>0] or [0])<.2)(q[0]); return (-1 if o in N3 else 0 if v['t0']>60850 else 1 if pt else 2 if KL.get(o,{}).get('A') else 3,v['pk'])
L=sorted((o for o,v in J.items() if not v['why'] and o not in O and EY.get(o)=='ok'),key=pri); L=L[:int(sys.argv[1])] if len(sys.argv)>1 else L; print(len(L),flush=True)
def f(o):
    v=J[o]
    for k in range(3):
        try: s=urllib.request.urlopen(urllib.request.Request('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?'+urllib.parse.urlencode(dict(POS=f"CIRCLE {v['ra']} {v['dec']} {1.5/3600}",BAD_CATFLAGS_MASK=32768,FORMAT='csv')),headers={'User-Agent':'research script'}),timeout=240).read().decode(); break
        except Exception as e: s=None; er=e; time.sleep(8)
    if s is None: print(o,repr(er)[:80],flush=True); return
    G=collections.defaultdict(list)
    for q in csv.DictReader(io.StringIO(s)): G[q['oid']+'_'+q['filtercode']].append((float(q['mjd']),float(q['mag']),float(q['magerr'])))
    a,b=LF[o]['firstmjd']-40,LF[o]['lastmjd']+200; R=[]
    for g,V in G.items():
        N=collections.defaultdict(list); [N[int(t)].append((m,e)) for t,m,e in V]; T=[(t,float(np.median([x[0] for x in w])),max(.03,float(np.median([x[1] for x in w]))/max(1,len(w))**.5)) for t,w in sorted(N.items())]
        out=[x for x in T if x[0]<a or x[0]>b]; ins=[x for x in T if a<=x[0]<=b]
        if len(out)<8: continue
        m=np.array([x[1] for x in out]); e=np.array([x[2] for x in out]); md=np.median(m); sc=1.48*np.median(abs(m-md)); up=[(x[0],round(x[1],2)) for x in out if x[1]<md-max(.3,4*x[2],3*sc)]
        R.append(dict(g=g,n=len(out),nin=len(ins),med=round(float(md),2),sc=round(float(sc),3),err=round(float(np.median(e)),3),chi=round(float(np.median(abs(m-md)/e))*1.48,2),up=up[:12],inmin=round(min([x[1] for x in ins],default=99),2)))
    O[o]=R; 
t=time.time()
with ThreadPoolExecutor(2) as E:
    for n,_ in enumerate(E.map(f,L)):
        if n%20==19: json.dump(dict(O),open(F,'w')); print(n+1,round(time.time()-t),flush=True)
json.dump(O,open(F,'w')); print('END',len(O))
