# second round of holes: all checks for the ones with a confirmed dot -> r2.json
import json,hsum,lists,cross2,wise,absm,csv,math,sys
P='F:/Clusters/nova/holes/'; U=json.load(open(P+'sel.json')); N=json.load(open(P+'hnames.json')); I=[u for u in U if u['oid'] not in N and hsum.state(hsum.get(u['oid']))=='dot']; L=[(u['oid'],u['ra'],u['dec']) for u in I]
H,S=lists.check(L,10); print('in a list',len(H),list(H.items())[:12]); print('siblings',S)
A=cross2.run(L,P+'cross2.json'); v={o:A[o] for o,_,_ in L if A.get(o)}; print('VSX/Milliquas',len(v),v); print('not asked',sum(o not in A for o,_,_ in L))
wise.run(L); W=json.load(open(P+'wise.json')); 
sys.path.insert(0,'F:/Clusters/nova/unrep'); import importlib.util; sp=importlib.util.spec_from_file_location('ul','F:/Clusters/nova/unrep/lists.py'); ul=importlib.util.module_from_spec(sp); sp.loader.exec_module(ul); print('Garretson by name',[o for o,_,_ in L if o in ul.G])
pub=[]
for f in('supernovae/list.csv','filed_as_stars/list.csv','never_registered/list.csv','never_registered/possible.csv'):
    for r in csv.DictReader(open('../../'+f,encoding='utf8')): pub.append((f.split('/')[0]+':'+list(r.values())[0],float(r['ra_deg']),float(r['dec_deg'])))
O={}
for u in I:
    o=u['oid']; x=hsum.get(o); h=absm.host(o); w=W.get(o); near=[(n,round(s,2)) for n,a,d in pub for s in[math.hypot((a-u['ra'])*math.cos(math.radians(d)),d-u['dec'])*3600] if s<3]
    m=absm.snmag(u['f']); mh=min(q['mag'] for q in u['w']['H']); M=round(min(m or 99,mh)-absm.dm(h['z']),1) if h and h['z'] and h['z']>.005 and h['R']<=4 else None
    O[o]=dict(ra=u['ra'],dec=u['dec'],listed=H.get(o,[]),xm=v.get(o,[]),garr=o in ul.G,mine=near,wise=w,host=h,M=M,mh=mh,sn=x['sn'],off=round(math.hypot(x['e'],x['n']),2),kind=u['f']['kind'],ss=u['f'].get('ss'),b=u['w']['b'],n=u['w']['n'],neg=u['w']['neg'])
json.dump(O,open(P+'r2.json','w')); print(len(O),'mine too',{o:q['mine'] for o,q in O.items() if q['mine']}); print('wise>.5',[(o,round(q['wise'][0]-q['wise'][1],2),q['wise'][2]) for o,q in O.items() if q['wise'] and q['wise'][0] and q['wise'][1] and q['wise'][0]-q['wise'][1]>.5]); print('no host',sum(not q['host'] or q['host']['R']>4 for q in O.values()),'M',sorted(q['M'] for q in O.values() if q['M'])[::20])
