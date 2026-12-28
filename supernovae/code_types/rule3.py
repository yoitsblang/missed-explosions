# FROZEN RULE, version 3 (T2_rules.md). Bank: all 181 known supernovae of exam 1 and before, types from the official register
import sys; sys.path.insert(0,'F:/Clusters/nova/cls'); from frozen import *
def official(t):
    t=(t or '').replace('SN ','').strip()
    if t.startswith('Ia') and 'CSM' not in t: return 'Ia'
    if t in('IIb','Ib','Ic','Ib/c','Ic-BL','Ib-pec','Ic-pec','SLSN-I','Ic-Ca-rich','Ib-Ca-rich','Ibn','Icn'): return 'Ibc'
    if t in('II','IIP','IIL','IIn','II-pec','SLSN-II','IIn-pec'): return 'II'
    return None
TZ={x['id']:x for x in json.load(open(HERE+'typed_z.json'))}
def known3(ids,zmax=.2):
    C=[]
    for i in ids:
        x=TZ[i]; ty=official(x.get('ttype'))
        if not ty or 'z' not in x or not x.get('disc') or not .0005<x['z']<zmax or not os.path.exists(XP+i+'.csv'): continue
        C.append(dict(id=i,type=ty,raw=x['ttype'].replace('SN ',''),z=x['z'],t0=yr(x['disc']),mn=x['mn'],name=x['name'],L=load(i)))
    return C
def judge3(L,T,skip=None):
    r=judge(L,T,skip)
    if r: r['lr']=round(r['margin']/max(1-r['r'],.01),3); r['ok']=bool(r['ok'] and r['lr']>=.2)
    return r
def right(r): return r['type']==r['true'] or (r['raw']=='IIb' and r['type']=='II')
def table(O):
    P=[r for r in O if r['ok']]; n=len(P); k=sum(right(r) for r in P); D=[abs(r['z']-r['zt']) for r in P]; print('events',len(O),'answers',n,'type right %d = %.1f%%'%(k,100*k/max(n,1)),'| distance within 0.02: %d of %d = %.1f%%, median error %.3f'%(sum(d<=.02 for d in D),n,100*sum(d<=.02 for d in D)/max(n,1),np.median(D)))
    M={a:Counter(r['type'] for r in P if r['true']==a) for a in('Ia','II','Ibc')}; A={a:sum(r['true']==a for r in O) for a in M}; mix={'Ia':.70,'II':.22,'Ibc':.08}; print('   true type -> answers',{a:(A[a],dict(M[a])) for a in M})
    for b in('Ia','II','Ibc'):
        w={a:mix[a]*M[a][b]/max(A[a],1) for a in M}; s=sum(w.values()); print('   answer',b,': right in this sample %d of %d; in a natural mix %.0f%%'%(sum(right(r) for r in P if r['type']==b),sum(r['type']==b for r in P),100*w[b]/s if s else 0))
if __name__=='__main__':
    ids=[c['id'] for c in json.load(open(HERE+'controls.json'))]; C=known3(ids); T=bank(C); print('bank',len(C),Counter(c['type'] for c in C),'templates',len(T['D']),'galaxies',len(T['B']))
    if len(sys.argv)>1 and sys.argv[1]=='exam':
        E=known3([c['id'] for c in json.load(open(HERE+'controls2.json'))]); O=[]
        for c in E:
            r=judge3(c['L'],T,c['id'])
            if r: r.update(true=c['type'],raw=c['raw'],zt=c['z'],name=c['name'],G=c['mn'],id=c['id']); O.append(r)
        json.dump(O,open(HERE+'v3/exam2.json','w')); print('EXAM 2: usable',len(E))
    else:
        O=[]
        for c in C:
            r=judge3(c['L'],T,c['id'])
            if r: r.update(true=c['type'],raw=c['raw'],zt=c['z'],name=c['name'],G=c['mn'],id=c['id']); O.append(r)
        G=[judge3(L,T,i) for i,_,z,L,sn,sub in galaxies()]; print('plain galaxies passing',sum(bool(g and g['ok']) for g in G),'of',len(G))
    table(O)
    for lo,hi in((0,16.5),(16.5,17.5),(17.5,18.5),(18.5,21)): print('G',lo,hi,end=': '); table([r for r in O if lo<=r['G']<hi])
    for r in O:
        if r['ok'] and (not right(r) or abs(r['z']-r['zt'])>.02): print('MISS',r['name'],r['raw'],'->',r['type'],'z',round(r['zt'],3),r['z'],{k:r[k] for k in('r','margin','lr','gain','gal','a','sn','nsp','G')})
