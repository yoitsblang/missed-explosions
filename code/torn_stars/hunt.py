# every flare at the core of a galaxy (not infrared-AGN): full public ZTF history -> quiet before? one flare? slow blue fade?   hunt.py -> H/<oid>.npz, hunt.json
import json,os,csv,io,math,time,collections,urllib.request,urllib.parse,numpy as np; from concurrent.futures import ThreadPoolExecutor
P='../../unrep/'; J=json.load(open(P+'judged.json')); E=json.load(open(P+'eye.json')); S=json.load(open(P+'shape.json')); H=json.load(open(P+'host.json')); LF={x['oid']:x for x in json.load(open(P+'left.json'))}; F=P+'tde/hunt.json'; O=json.load(open(F)) if os.path.exists(F) else {}
L=[]
for o,v in J.items():
    if v['why'] and not any(k in v['why'] for k in('flicker','not like a supernova','weak')): continue
    h=v['host']
    if not h or h['s']>.7 or (h['r'] or 99)>22.6: continue
    w=h['w']
    if w and w[0]-w[1]>.62: continue
    if o not in O: L.append((0 if (w and w[0]<.35) else 1,o))
L=[o for _,o in sorted(L)]; print('to do',len(L),flush=True)
def get(o):
    f=P+f'tde/H/{o}.npz'
    if os.path.exists(f): return np.load(f)['a']
    v=J[o]; h=v['host']
    for k in range(3):
        try: s=urllib.request.urlopen(urllib.request.Request('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?'+urllib.parse.urlencode(dict(POS=f"CIRCLE {v['ra']} {v['dec']} {1.5/3600}",BAD_CATFLAGS_MASK=32768,FORMAT='csv')),headers={'User-Agent':'research script'}),timeout=200).read().decode(); break
        except Exception as e: s=None; er=e; time.sleep(6)
    if s is None: print('FAIL',o,repr(er)[:60],flush=True); return None
    a=np.array([(float(r['oid']),'zgzrzi'.index(r['filtercode'])//2,float(r['mjd']),float(r['mag']),float(r['magerr'])) for r in csv.DictReader(io.StringIO(s))]).reshape(-1,5); np.savez_compressed(f,a=a); return a
def meas(o,a):
    t0=LF[o]['firstmjd']; R={}
    for fl in(0,1,2):
        A=[]
        for g in np.unique(a[a[:,1]==fl,0]):
            v=a[(a[:,0]==g)]; b=v[:,2]<t0-120
            if b.sum()<15: b=(v[:,2]<t0-120)|(v[:,2]>t0+900)
            if b.sum()<15: continue
            f=10**(-.4*(v[:,3]-23.9)); e=f*v[:,4]/1.0857; m=np.median(f[b]); s=1.48*np.median(abs(f[b]-m)); A+=[(t,x-m,max(s,y)) for t,x,y in zip(v[:,2],f,e)]
        if len(A)<20: continue
        A=np.array(sorted(A)); N=collections.defaultdict(list); [N[int(t/20)].append((t,x,e)) for t,x,e in A]   # 20-day groups
        G=np.array([(np.mean([q[0] for q in w]),np.average([q[1] for q in w],weights=[q[2]**-2. for q in w]),max(sum(q[2]**-2. for q in w)**-.5,.25*np.median([q[2] for q in w])),len(w)) for k,w in sorted(N.items()) if len(w)>=2])
        if len(G)<8: continue
        pre=G[G[:,0]<t0-100]; q=G[(G[:,0]>t0-60)&(G[:,0]<t0+400)]
        if len(q)<2: continue
        i=q[:,1].argmax(); pk=q[i,1]; tp=q[i,0]; late=G[(G[:,0]>tp+150)&(G[:,0]<tp+500)]; vl=G[G[:,0]>tp+700]; av=lambda z:[round(float(np.average(z[:,1],weights=z[:,2]**-2.)),1),round(float((z[:,2]**-2.).sum()**-.5),1),len(z)] if len(z) else None
        R['gri'[fl]]=dict(pk=round(float(pk),1),ep=round(float(q[i,2]),1),tp=round(float(tp)),pre=av(pre),prmax=round(float((pre[:,1]).max()),1) if len(pre) else None,prrms=round(float((((pre[:,1])**2).mean())**.5),1) if len(pre) else None,late=av(late),vlate=av(vl),vmax=round(float(vl[:,1].max()),1) if len(vl) else None)
    return R
def f(o):
    a=get(o)
    if a is None: return
    try: O[o]=meas(o,a)
    except Exception as e: print(o,repr(e)[:100],flush=True)
if __name__=='__main__':
    t=time.time()
    with ThreadPoolExecutor(2) as X:
        for n,_ in enumerate(X.map(f,L)):
            if n%20==19: json.dump(dict(O),open(F,'w')); print(n+1,round(time.time()-t),flush=True)
    json.dump(O,open(F,'w')); print('END',len(O))
