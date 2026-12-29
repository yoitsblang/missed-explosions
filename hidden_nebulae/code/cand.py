# candidates -> date check. cand.py [max per round]; keeps ex/<name>.json and dates.jsonl
import json,glob,sys,os,time,csv,numpy as np; sys.path.insert(0,'DATA/glow'); from hpx import *; from scipy.spatial import cKDTree
V=lambda a,d:np.c_[np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]; AS=np.pi/648000
def tsv(f):
    L=[l.rstrip('\n').split('\t') for l in open(f,encoding='utf8') if l.strip() and l[0]!='#']; H=L[0]; return H,[r for r in L[3:] if len(r)==len(H)]
def hms(a,b): 
    p=[float(x) for x in a.split()]; q=b.strip(); s=-1 if q[0]=='-' else 1; q=[abs(float(x)) for x in q.split()]; return 15*(p[0]+p[1]/60+p[2]/3600),s*(q[0]+q[1]/60+q[2]/3600)
def known():
    K=[(k[0],k[1],k[2],0.) for k in json.load(open('../pn/known2.json'))]
    H,R=tsv('../pn/J_ApJS_212_1_wisecat.tsv'); 
    ir=[i for i,h in enumerate(H) if h.lower().startswith('rad') or h=='Rad'][:1]; ia=[i for i,h in enumerate(H) if 'RA' in h][0]; i2=[i for i,h in enumerate(H) if 'DE' in h][0]
    for r in R:
        try: a,d=(float(r[ia]),float(r[i2])) if ' ' not in r[ia].strip() else hms(r[ia],r[i2]); K.append(('WISE HII '+r[2 if len(r)>2 else 0],a,d,float(r[ir[0]]) if ir else 0.))
        except Exception: pass
    for f in glob.glob('cat/*.tsv'):
        try: H,R=tsv(f); ia,i2=H.index('_RAJ2000'),H.index('_DEJ2000')
        except Exception: continue
        nm=os.path.basename(f)[:-4]
        for r in R:
            try: a,d=(float(r[ia]),float(r[i2])) if ' ' not in r[ia].strip() else hms(r[ia],r[i2]); rad=0.
            except Exception: continue
            if nm=='snr': rad=30*float(r[H.index('MajDiam')] or 0)
            if nm=='simpson_bubbles': rad=60*float(r[H.index('Reff')] or 0)
            K.append((nm+' '+(r[H.index('Name')] if 'Name' in H else r[2]),a,d,rad))
    return K
def pick(zmin=5,red=False,files='out/c_*.jsonl'):
    C=[]
    for f in glob.glob(files):
        for l in open(f):
            for c in json.loads(l)['c']:
                r=c['B']/max(c['P'],1e-3)
                if (c['m']=='both' and min(c['zp'],c['zb'])>zmin and 1.1<r<25) or (red and c['m']=='red' and c['zb']>8 and c['zp']>2.5 and r<40): C.append(c)
    if not C: return []
    K=known(); kr=np.array([k[1] for k in K]); kd=np.array([k[2] for k in K]); rad=np.maximum(np.array([k[3] for k in K]),60)*AS; X=V(np.array([c['ra'] for c in C]),np.array([c['de'] for c in C])); Y=V(kr,kd); d,j=cKDTree(Y).query(X); hit=[[] for _ in C]
    for k,q in enumerate(cKDTree(X).query_ball_point(Y,rad)):
        for i in q: hit[i].append(k)
    out=[]; used=np.zeros((0,3))
    for i in sorted(range(len(C)),key=lambda i:-min(C[i]['zp'],C[i]['zb'])):
        c=C[i]; c['known']=[K[k][0] for k in sorted(hit[i],key=lambda k:rad[k])][:3]; c['nd']=round(float(d[i]/AS)); c['name']='J%09.5f%+09.5f'%(c['ra'],c['de'])
        if len(used) and (((used-X[i])**2).sum(1)<(60*AS)**2).any(): continue
        used=np.vstack([used,X[i]]); out.append(c)
    return out
def ok(P,B):   # the glow on two dates at least 60 days apart
    D={}
    for L,w in ((P,0),(B,1)):
        for t,n,a,e in L: k=min(D,key=lambda q:abs(q-t)) if D and min(abs(q-t) for q in D)<30 else t; D.setdefault(k,[0,0]); D[k][w]=a/e
    g={k:(v[0]+v[1])/2**.5 for k,v in D.items()}; s=sorted(g); good=[k for k in s if g[k]>3]; return bool(good and good[-1]-good[0]>60),{round(k):[round(x,1) for x in v] for k,v in D.items()}
if __name__=='__main__':
    from two import run,line; from judge import judge,verdict; os.makedirs('ex',exist_ok=True); done=set(json.loads(l)['name'] for f in glob.glob('dates.jsonl')+glob.glob('dates_w*.jsonl') for l in open(f) if l.strip().endswith('}')); w,W=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,1); C=pick(); N=[c for c in C if not c['known']]; print(time.strftime('%H:%M'),'candidates',len(C),'at known objects',len(C)-len(N),'to check',len([c for c in N if c['name'] not in done]),flush=True)
    for c in [c for c in N if c['name'] not in done and int(c['ra']*1e5)%W==w][:int(sys.argv[1]) if len(sys.argv)>1 else 40]:
        try: L,e=run(c['name'],c['ra'],c['de'])
        except Exception as x: print(c['name'],'no list',repr(x)[:80],flush=True); continue
        D=judge(L); v,r,s=verdict(D); c.update(v=v,r2=r,S=s,nexp=len(L)); open('dates_w%d.jsonl'%w,'a').write(json.dumps(c)+'\n'); print(v,c['name'],'z',c['zp'],c['zb'],'S',s,'ratio',r,'nearest listed %d"'%c['nd'],flush=True)
