# control: ordinary sources 10-45" from the holes, same brightness, same light-curve test -> how often does "fades"/"gone" come out by chance?
import json,random,math,time,sys,os,collections,clean,objs,snad,fade
P='F:/Clusters/nova/holes/'; f=P+'ctl.json'; t0=time.time()
if not os.path.exists(f):
    W=clean.table(); C=[o for o,w in W.items() if w['H'] and w['neg']>=.97 and abs(w['b'])>=10 and os.path.exists(P+f'sl/{o}.json')]; random.seed(3); S=random.sample(C,90); X=[]
    import urllib.request
    src=open('objs.py',encoding='utf8').read().replace('0.000333','0.0125'); ns={}; exec(src.split("def run(")[0],ns)
    for k in range(0,90,30):
        r=ns['up']([(o,W[o]['ra'],W[o]['dec']) for o in S[k:k+30]]); G=collections.defaultdict(list)
        for x in r:
            o=x['hole']; s=math.hypot((float(x['zra'])-W[o]['ra'])*math.cos(math.radians(W[o]['dec'])),float(x['zdec'])-W[o]['dec'])*3600
            if s>10 and int(x['ngoodobs'])>=25 and x['medianmag'] and 18.3<float(x['medianmag'])<20.6 and int(x['field'])<1000: G[o].append((x['zoid'],float(x['zra']),float(x['zdec']),x['filtercode'],float(x['medianmag'])))
        for o,g in G.items(): random.shuffle(g); X+=[(o+'c'+str(i),)+tuple(q[1:]) for i,q in enumerate(g[:2])]
        print(k,len(X),round(time.time()-t0),flush=True)
    json.dump(X,open(f,'w'))
X=json.load(open(f)); snad.P=P+'slc/'; os.makedirs(P+'slc/sl',exist_ok=True); fade.P=P+'slc/'
for x in X:
    if time.time()-t0>float(sys.argv[1]): print('time up'); break
    snad.get(x[0],x[1],x[2]); time.sleep(.1)
R={x[0]:fade.one(x[0],x[1],x[2]) for x in X}; R={o:r for o,r in R.items() if r}; print(len(X),'done',len(R),collections.Counter(r['kind'] for r in R.values()))
for o,r in R.items():
    if r['kind'] in('fades','gone'): print(o,r)
