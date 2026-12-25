import json,sys,statistics as st,clean,fade,strict,known,other,gal,absm
W=clean.table(); L=[]
for o,w in W.items():
    if w['H'] and w['neg']>=.97 and abs(w['b'])>=10:
        f=fade.one(o,w['ra'],w['dec'])
        if strict.ok1(o,f): L.append((o,w['ra'],w['dec'],w,f))
K=known.best([x[:3] for x in L],10); Q=other.near([x[:3] for x in L],10); kn=[x for x in L if x[0] in K or x[0] in Q]; import verdict; S={v['oid'] for v in verdict.all() if not v['why']}; un=[x for x in L if x[0] in S]
if len(sys.argv)>1: gal.run([x[:3] for x in kn],float(sys.argv[1]))
absm.G=None
for l,X in(('listed',kn),('unlisted',un)):
    M=[];R=[];D=[];E=[]
    for o,a,d,w,f in X:
        h=absm.host(o)
        if f.get('slope') is not None: E.append(f['slope'])
        if not h or h['R']>4: continue
        R.append(h['R']); D.append(h['r'])
        if h['z'] and h['z']>.005: M.append(min(absm.snmag(f) or 99,min(q['mag'] for q in w['H']))-absm.dm(h['z']))
    q=lambda v:[round(x,2) for x in st.quantiles(v,n=4)]; print(l,len(X),'on galaxy',len(R),'| true brightness',len(M),q(M),'| distance from centre in galaxy sizes',q(R),'| galaxy r',q(D),'| fade mag/100 d',q(E))
ty={}
for o,*_ in kn:
    t=(K.get(o) or [(0,'','','')])[0][3] or 'no type'; ty[t]=ty.get(t,0)+1
print(sorted(ty.items(),key=lambda x:-x[1]))
R={}
def med(X,k):
    v=[]
    for o,a,d,w,f in X:
        h=absm.host(o)
        if not h or h['R']>4: continue
        if k=='R': v.append(h['R'])
        elif h['z'] and h['z']>.005: v.append(min(absm.snmag(f) or 99,min(q['mag'] for q in w['H']))-absm.dm(h['z']))
    return v
qq=lambda v:[round(float(x),2) for x in st.quantiles(v,n=4)]
bad={'no type','Candidate',''}; typed={k:v for k,v in ty.items() if k not in bad}; sn=sum(v for k,v in typed.items() if k!='ILRT')
import fade as fd; P0=fd.P; X=json.load(open(P0+'ctl.json')); fd.P=P0+'slc/'; c=[fd.one(x[0],x[1],x[2]) for x in X]; fd.P=P0; c=[r for r in c if r and r.get('z')]; print('control pass',len({r['z'] for r in c if strict.ok(r)}),'of',len({r['z'] for r in c}))
json.dump(dict(listed=len(kn),unlisted=len(un),typed=sum(typed.values()),sn=sn,abs_l=qq(med(kn,'A')),abs_u=qq(med(un,'A')),off_l=qq(med(kn,'R'))[1],off_u=qq(med(un,'R'))[1],ctl=len({r['z'] for r in c})),open('cmp.json','w')); print(open('cmp.json').read())
