# second, independent galaxy distance: Pan-STARRS colours of the galaxy alone (Lemon 2018, table of A,B,G), corrected for our own dust. No SPHEREx inside.
import re,json,glob,urllib.request,urllib.parse,numpy as np; from two_light import G
t=open('lit/1803.07601.raw',encoding='utf8',errors='replace').read().replace('�','+-').split('\n'); M={}; cur=None
for l in t:
    m=re.match(r'^(J\d{4}[+-]\d{4}) A ',l)
    if m: cur=m[1]
    if l.startswith('G ') and cur:
        v=re.findall(r'(-?[\d.]+)\s*\+-\s*([\d.]+)|(--)',l); v=[(float(a),float(b)) if a else None for a,b,c in v]
        if len(v)==7: M[cur]=v[2:]
print(len(M),list(M)[:40])
C=json.load(open('gral/cam_rows.json')); P={}
for q in C:
    k=re.search(r'J\d{4}[+-]\d{4}',q[0]); 
    if k: P[k[0]]=(q[1],q[2],q[3],q[4])
W=[(.4866,.1167),(.6215,.1318),(.7545,.1243),(.8679,.0966),(.9633,.0615)]; RV=[3.17,2.27,1.68,1.32,1.09]
def col(T,z): g,y=T; return np.array([-2.5*np.log10(np.trapezoid(y[k],np.log(g[k]))/np.trapezoid(np.ones(k.sum()),np.log(g[k]))) for l,w in W for k in [(g*(1+z)>l-w/2)&(g*(1+z)<l+w/2)]])
Z=np.arange(.02,1.0,.01); TT={g:np.array([col(G[g],z) for z in Z]) for g in G}
try: EB=json.load(open('gral/ebv.json'))
except Exception: EB={}
def ebv(n,a,d):
    if n not in EB: s=urllib.request.urlopen('https://irsa.ipac.caltech.edu/cgi-bin/DUST/nph-dust?'+urllib.parse.urlencode(dict(locstr=f'{a} {d} equ j2000')),timeout=60).read().decode(); EB[n]=float(re.search(r'<meanValueSandF>\s*([\d.]+)',s)[1]); json.dump(EB,open('gral/ebv.json','w'))
    return EB[n]
def oz(n,a,d,fl=.08):
    e=ebv(n,a,d); I=[i for i in range(5) if M[n][i] and M[n][i][1]<.3]; m=np.array([M[n][i][0]-RV[i]*e for i in I]); s=np.hypot([M[n][i][1] for i in I],fl); best=[]
    for g,A in TT.items():
        D=m-A[:,I]; o=(D/s**2).sum(1)/(1/s**2).sum(); c=(((D-o[:,None])/s)**2).sum(1); best+=[(c[k],Z[k],g) for k in range(len(Z))]
    b=min(best); al=[z for c,z,g in best if c<b[0]+1*max(1,b[0]/3)]; return e,b,min(al),max(al),len(I)
if __name__=='__main__':
    S={}
    for f in glob.glob('spx/t6?_?.jsonl')+['spx/zl_new.json']:
        L=json.load(open(f)) if f.endswith('.json') else [json.loads(l) for l in open(f)]
        for r in L:
            if 'err' in r: continue
            k=re.search(r'J\d{4}[+-]\d{4}',r['name']); 
            if k: S[k[0]]=r
    for n in M:
        if n not in P: print(n,'no place'); continue
        e,b,lo,hi,k=oz(n,P[n][0],P[n][1]); r=S.get(n,{}); print('%s E %.2f | published %-8s | colours alone z %.2f (%.2f-%.2f) %s chi2 %.1f | SPHEREx %s gain %s (%s-%s)'%(n,e,P[n][3],b[1],lo,hi,b[2],b[0],r.get('zl'),r.get('gain'),r.get('lo'),r.get('hi')))
