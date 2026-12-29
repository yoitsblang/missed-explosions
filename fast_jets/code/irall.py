import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,json; sys.path.insert(0,'DATA/misfit'); src=open('DATA/misfit/irtest.py',encoding='utf8').read(); i=src.find("if __name__"); src=src if i<0 else src[:i]; exec(src.split("\nif __name__")[0] if i>=0 else '\n'.join(l for l in src.splitlines()[:45]))
from load import *; import os
os.chdir('DATA/misfit') if not os.path.exists('spx') else None
L=sorted([t for t in T if fl(t['beta-max']) and fl(t['beta-max'])>=15],key=lambda t:-fl(t['beta-max'])); E=json.load(open('DATA/fastjets/evid.json')); O={}
for k,t in enumerate(L,1):
    n='FJ_'+t['ID'].replace('+','p').replace('-','m')
    if not os.path.exists('DATA/lens/spx/'+n+'.json'): continue
    try: P=prep(n)
    except Exception as e: print(k,n,repr(e)[:80]); continue
    if not P: print(k,n,'no data'); continue
    z=fl(t['z']); r=test(P,z); f=free(P); O[t['ID']]=[r,f]; g=E[t['ID']].get('gaia') or ['']*5
    print(k,t['ID'],'beta',t['beta-max'],'z',z,'| at z:',r and (r['z'],r['sig']),{a:b for a,b in (r or {}).get('oth',{}).items()},'| free',f,'| gaia',g[1][:5],g[4])
json.dump(O,open('DATA/fastjets/ir.json','w'),default=float)
