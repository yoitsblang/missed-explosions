# centre effect: share within 2.5" of the core, missed vs announced at the time, brighter than G 19; logistic odds ratio at the same galaxy size, brightness, latitude
import json,math,numpy as np
P='F:/Clusters/nova/sn/'; C=json.load(open(P+'cand.json')); v=json.load(open(P+'verdict.json')); H=json.load(open(P+'tns_hit.json')); T={x['id']:x for x in json.load(open(P+'table.json'))}
MC={'4584235993385708416','1048679216654277376','1111742736860747008','3288591935255940992','4529488526309607040','1443723745830922752'}
SO=set(json.load(open(P+'seen_by_others.json'))); OU=set(json.load(open(P+'out.json')))
yr=lambda s:float(s[:4])+float(s[5:7])/12
def st(c):
    i=c['id']; h=[q for q in H.get(i,[]) if q[0]<3 and int(q[3][:4])<=2021]
    if i in SO: return 'known'
    if i in OU: return None
    if c['known'] or any(q[7]<'2026-12-01' for q in h): return 'known'
    if i in v and (v[i]['keep'] or (h and v[i]['both']!='no')): return 'missed'
R=[(st(c),c) for c in C if c['gal'] and c['id'] not in MC and c['mn']<19]; R=[r for r in R if r[0]]
print('missed',sum(s=='missed' for s,_ in R),'known',sum(s=='known' for s,_ in R))
for lo,hi in((0,16.5),(16.5,17.5),(17.5,18.3),(18.3,19)):
    f=lambda s:[c for q,c in R if q==s and lo<=c['mn']<hi]; a,b=f('missed'),f('known'); n=lambda L:sum(c['gal'][0]<=2.5 for c in L); print('G %.1f-%.1f missed centre %d/%d  known centre %d/%d'%(lo,hi,n(a),len(a),n(b),len(b)), 'share of all central events missed: %.0f%%, outer: %.0f%%'%(100*n(a)/max(1,n(a)+n(b)),100*(len(a)-n(a))/max(1,len(a)-n(a)+len(b)-n(b))))
def fit(R,cut=2.5):
    X=np.array([[1,c['gal'][0]<=cut,math.log(c['gal'][1]),c['mn']-18,(c['mn']-18)**2,abs(c['b'])<16] for _,c in R],float); y=np.array([s=='missed' for s,_ in R],float); b=np.zeros(X.shape[1])
    for _ in range(40):
        p=1/(1+np.exp(-X@b)); W=p*(1-p); A=X.T@(X*W[:,None]); b=b+np.linalg.solve(A,X.T@(y-p))
    se=np.linalg.inv(A)[1,1]**.5; return math.exp(b[1]),math.exp(b[1]-1.96*se),math.exp(b[1]+1.96*se)
print('odds ratio 2.5" %.1f (%.1f-%.1f)'%fit(R)); print('  1.5" %.1f (%.1f-%.1f)'%fit(R,1.5)); print('  published & "yes" only %.1f (%.1f-%.1f)'%fit([(s,c) for s,c in R if s=='known' or (c['id'] in v and v[c['id']]['both']=='yes')]))
print('  high latitude |b|>25 %.1f (%.1f-%.1f)'%fit([(s,c) for s,c in R if abs(c['b'])>25][:],2.5) if 0 else '')
