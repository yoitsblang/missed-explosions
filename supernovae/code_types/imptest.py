# impostor test of T3_rules.md: rule 3 unchanged, on register objects whose type is not a supernova. One run.
import sys; sys.argv=['x']; src=open('F:/Clusters/nova/cls/v3/rule3.py',encoding='utf8').read().split("if __name__=='__main__':")[0]; exec(src)
T=bank(known3([c['id'] for c in json.load(open(HERE+'controls.json'))])); I=json.load(open(HERE+'big/imp.json',encoding='utf8')); O=[]
STARS=('CV','Varstar','Nova','LBV','M dwarf'); CORES=('AGN','QSO','TDE','Galaxy'); B={c['id'] for c in json.load(open(HERE+'controls.json'))}
for x in I:
    i=str(x['id']); ty=x.get('type') or x.get('ttype')
    if not os.path.exists(XP+i+'.csv'): O.append(dict(id=i,ty=ty,name=x.get('name'),sp=False)); continue
    try: q=judge3(load(i),T,i)
    except Exception as e: q=None
    O.append(dict(id=i,ty=ty,name=x.get('name'),sp=True,G=x.get('G') or x.get('mn'),inbank=i in B,**(q or dict(ok=False,type=None))))
json.dump(O,open(HERE+'big/imptest.json','w'),default=str)
def grp(t): return 'stars' if any(t==s or t.startswith('TDE')and 0 for s in STARS) else 'cores' if t in CORES or t.startswith('TDE') else 'other'
for g in('stars','cores','other'):
    A=[o for o in O if grp(o['ty'])==g and o['sp']]; k=[o for o in A if o['ok']]; print(g,'objects',sum(grp(o['ty'])==g for o in O),'with spectra',len(A),'judged',sum(o['type'] is not None for o in A),'ANSWERS',len(k),'= %.1f%%'%(100*len(k)/max(len(A),1)),dict(Counter(o['ty'] for o in A)))
    for o in k: print('   ',o['name'],o['ty'],'->',o['type'],'z',o['z'],'r',o['r'],'lr',o['lr'],'sn',o['sn'],'G',o['G'])
