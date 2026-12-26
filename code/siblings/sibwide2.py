import json,pickle,math,numpy as np,csv,datetime as dt,collections
T=pickle.load(open('tns.pkl','rb')); D=np.array([t[0] for t in T]); A=np.array([t[1] for t in T]); L=json.load(open('../../unrep/left.json')); J=json.load(open('../../unrep/judged.json')); R='../../'; own=set()
for p in('list','possible'): own|={r['ztf_object'] for r in csv.DictReader(open(R+f'never_registered/{p}.csv',encoding='utf8'))}
iso=lambda m:dt.date.fromordinal(int(m)+678576).isoformat(); O=[]; C=collections.Counter()
for x in L:
    a,d=x['meanra'],x['meandec']; p,q=np.searchsorted(D,[d-25/3600,d+25/3600]); s=np.hypot(((A[p:q]-a+180)%360-180)*math.cos(math.radians(d)),D[p:q]-d)*3600
    H=sorted((round(float(s[k]),1),*T[p+k][2:9],T[p+k][1],T[p+k][0]) for k in np.where((s<25)&(s>1.5))[0])
    if not H: continue
    C['all']+=1; O.append(dict(oid=x['oid'],ra=a,dec=d,n=x['ndet'],t0=iso(x['firstmjd']),t1=iso(x['lastmjd']),span=round(x['lastmjd']-x['firstmjd']),st=x['stellar'],p=round(x.get('probability') or 0,2),why=(J.get(x['oid']) or {}).get('why','-'),own=x['oid'] in own,H=H))
json.dump(O,open('sibtns.json','w')); print(C, 'short',sum(o['span']<250 for o in O),'classified partner',sum(any(h[2].startswith('SN') for h in o['H']) for o in O)); print(collections.Counter(str(o['why'])[:40] for o in O).most_common(12))
S=[o for o in O if not o['own'] and not o['st'] and o['span']<250 and o['n']>=5]; print(len(S))
for o in sorted(S,key=lambda o:o['H'][0][0]): print(o['oid'],'%.5f %+.5f'%(o['ra'],o['dec']),'n',o['n'],o['t0'],o['span'],o['p'],str(o['why'])[:34],'|',[(h[0],h[1],h[2],h[3],h[4],h[5]) for h in o['H'][:2]])
