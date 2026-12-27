import json,numpy as np,collections,sys,os
sys.path.insert(0,'.'); from ggaia import up
R={o:v for o,v in json.load(open('qdet.json')).items() if v}; L=json.load(open('qso_list.json')); G=json.load(open('qso_gaia.json')) if os.path.exists('qso_gaia.json') else {}
M=[o for o in R if o not in G]
if M:
    s=up([(o,L[o][0],L[o][1]) for o in M],rad=3.5,t=110); l=[x for x in s.split('\n') if x and x[0]!='\\']; h=[x.strip() for x in l[0].split('|')][1:-1]; pos=[i for i,c in enumerate(l[0]) if c=='|']
    for x in l:
        if x[0]=='|': continue
        d={k:x[a:b].strip() for k,a,b in zip(h,pos,pos[1:])}; g=(float(d['ra']),float(d['dec']),float(d['phot_g_mean_mag'] or 'nan') if d['phot_g_mean_mag']!='null' else None,d['pm'],float(d['dist_x']))
        if d['name_01'] not in G or g[4]<G[d['name_01']][4]: G[d['name_01']]=g
    for o in M: G.setdefault(o,None)
    json.dump(G,open('qso_gaia.json','w'))
B=collections.defaultdict(list)
for o,D in R.items():
    g=G.get(o)
    if not g or g[2] is None: continue
    c=np.cos(np.radians(g[1]))
    for t,f,q,ra,de,m,s,rb,dn in D:
        x,y=(ra-g[0])*c*3600,(de-g[1])*3600
        if q is not None and abs(x)<4 and abs(y)<4: B[q].append((t,f,x,y,m-g[2],s,rb,o))
json.dump(B,open('qbins.json','w')); print('quasars',len(R),'detections',sum(map(len,B.values())))
for q in range(64):
    b=B.get(q,[]); 
    if not b: print(q,'-'); continue
    A=np.array([(v[0],v[2],v[3],v[4],v[5]) for v in b]); T=A[:,0]>58800; P=A[:,4]>0; md=lambda k:'%+.2f(%d)'%(np.median(A[k,1]),k.sum()) if k.sum()>4 else '  -  '
    print('%2d'%q,len({v[7] for v in b}),'before',md(~T&P),'after+',md(T&P),'after+ faint',md(T&P&(A[:,3]>1.2)),'after-',md(T&~P),'dec','%+.2f'%np.median(A[T&P,2]) if (T&P).sum() else '')
