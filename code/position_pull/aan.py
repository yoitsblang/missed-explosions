# active cores in visible galaxies: same test as for quasars. positions of cores: Gaia DR3 -> abins.json
import json,os,sys,numpy as np,collections
sys.path.insert(0,'.'); from ggaia import up
R={o:v for o,v in json.load(open('adet_snap.json')).items() if v}; L=json.load(open('agn_list.json')); F='agn_gaia.json'; G=json.load(open(F)) if os.path.exists(F) else {}
M=[o for o in R if o not in G]
if M:
    s=up([(o,L[o][0],L[o][1]) for o in M],rad=3,t=110); l=[x for x in s.split('\n') if x and x[0]!='\\']; h=[x.strip() for x in l[0].split('|')][1:-1]; pos=[i for i,c in enumerate(l[0]) if c=='|']
    for x in l:
        if x[0]=='|': continue
        d={k:x[a:b].strip() for k,a,b in zip(h,pos,pos[1:])}; g=(float(d['ra']),float(d['dec']),float(d['phot_g_mean_mag']) if d['phot_g_mean_mag'] not in('','null') else None,d['pm'],float(d['dist_x']))
        if d['name_01'] not in G or g[4]<G[d['name_01']][4]: G[d['name_01']]=g
    for o in M: G.setdefault(o,None)
    json.dump(G,open(F,'w'))
B=collections.defaultdict(list)
for o,D in R.items():
    g=G.get(o)
    if not g or g[2] is None: continue
    c=np.cos(np.radians(g[1]))
    for t,f,q,ra,de,m,s,rb,dn in D:
        x,y=(ra-g[0])*c*3600,(de-g[1])*3600
        if q is not None and abs(x)<4 and abs(y)<4 and t>58781: B[q].append((t,f,x,y,m-g[2],s,rb,o))
json.dump(B,open('abins.json','w')); print('cores',len(R),'with Gaia',sum(1 for o in R if G.get(o)),'detections',sum(map(len,B.values())))
Q=json.load(open('qmap.json'))
for q in(20,21,22,23,29,32,33,34,35,48,49,50,0,7,2,4,43,52,59,27,36,19,56,15):
    b=[v for v in B.get(q,[]) if v[5]>0 and 1.5<=10**(.4*v[4])<6]
    if len({v[7] for v in b})<4: continue
    pr={}; [pr.setdefault(v[7],[]).append(v[2]) for v in b]; pn={}; [pn.setdefault(v[7],[]).append(v[3]) for v in b]
    print(q,'cores',len(pr),'alerts',len(b),'pull E %+.2f N %+.2f'%(np.median([np.median(z) for z in pr.values()]),np.median([np.median(z) for z in pn.values()])),'quasars',Q.get(f'after{q}up',{}).get('e'),'share >0.5" EW %.2f NS %.2f'%(np.mean([abs(v[2])>.5 for v in b]),np.mean([abs(v[3])>.5 for v in b])))
