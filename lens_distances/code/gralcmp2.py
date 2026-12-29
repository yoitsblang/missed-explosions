import json,math,glob,re
h,r=json.load(open('gral/gral.json'))[0]; ix={k:h.index(k) for k in ('Name','RAcdeg','DEcdeg','zsource','zdef','r_zsource','zmilli','TimeDelay','Author','Date','zqsocdr3')}
G={}
for x in r[1:]:
    n=x[ix['Name']]
    try: ra,de=float(x[ix['RAcdeg']]),float(x[ix['DEcdeg']])
    except: continue
    g=G.setdefault(n,dict(ra=ra,de=de))
    for k in ('zsource','zdef','zmilli','r_zsource','TimeDelay','Author','Date'):
        if x[ix[k]] and not g.get(k): g[k]=x[ix[k]]
print('GraL lenses',len(G),'with zdef',sum('zdef' in g for g in G.values()),'zsource',sum('zsource' in g for g in G.values()))
def near(ra,de,rad=8):
    b=None
    for n,g in G.items():
        d=math.hypot((ra-g['ra'])*math.cos(math.radians(de)),de-g['de'])*3600
        if d<rad and (b is None or d<b[0]): b=(d,n,g)
    return b
P=json.load(open('tpl/nozl.json')); M=[]
for x in json.load(open('spx/zl_new.json')): p=P[x['name']]; M.append((x['name'],p[0],p[1],x['zs'],x['zl'],x['lo'],x['hi'],x['gain'],'P5'))
T={'t6B%02d'%i:q for i,q in enumerate(json.load(open('tpl/t6.json'))['B'])}
for f in sorted(glob.glob('spx/t6B_?.jsonl')):
    for l in open(f): x=json.loads(l); q=T[x['id']]; M.append((x['name'],q[1],q[2],x['zs'],x['zl'],x['lo'],x['hi'],x['gain'],'P6'))
J={q[0]:q for q in json.load(open('tpl/t7.json'))}
for l in open('spx/t7_0.jsonl'): x=json.loads(l); q=J[x['id']]; M.append((x['name'],q[1],q[2],x['zs'],x['zl'],x['lo'],x['hi'],x['gain'],'P7'))
O={x['id']:x for x in json.load(open('spx/open_known.json'))}
for f in sorted(glob.glob('spx/zo_?.txt')):
    for l in open(f):
        m=re.match(r'(\S+)\s+zs ([\d.]+) (\S+) lead (\d+) galaxy z ([\d.]+) \(([\d.]+)-([\d.]+)\) (\S+) gain (\d+)',l)
        if not m: continue
        i=m[1]; o=O.get(i); 
        if not o: 
            try: c=json.load(open('spx/%s.json'%i)); ra,de=c.get('ra'),c.get('dec')
            except Exception as e: continue
        else: ra,de=o['ra'],o['dec']
        if ra is None: continue
        M.append((i,ra,de,float(m[2]),float(m[5]),float(m[6]),float(m[7]),int(m[9]),'open '+m[3]))
seen=set(); ok=bad=0; new=[]
print('--- given (gain>=1000, range<=0.12)')
for n,ra,de,zs,zl,lo,hi,g,k in sorted(M,key=lambda m:-m[7]):
    b=near(ra,de); z=b and b[2].get('zdef'); s=b and b[2].get('zsource')
    given=g>=1000 and hi-lo<=.1201
    if given or z:
        print('%-1s %-18s %-9s zs %5.3f zl %.2f (%.2f-%.2f) gain %5d | GraL %s zs %s zdef %s %s %s'%('*' if given else ' ',n,k,zs,zl,lo,hi,g,b and b[1],s,z,b and b[2].get('r_zsource','')[:60],'TD' if b and b[2].get('TimeDelay') else ''))
json.dump([[n,g] for n,g in G.items()],open('gral/lens.json','w'))
