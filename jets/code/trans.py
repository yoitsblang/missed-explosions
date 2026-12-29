# TRANSPARENT: are the listed distances of the "impossible" photons wrong more often?
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,numpy as np; from tau import tau; from search import run,LZ,best; from sv2 import T
M={r['4FGL']:r for r in json.load(open('match.json'))}; O=json.load(open('cand.json')); f=lambda x:float(x) if x else 0
K=[dict(i=i,z=r['z'],e=f(r['Emax']),t=tau(f(r['Emax']),r['z']),c=r['Class'].lower(),desi=i in O,sv=i in T) for i,r in M.items() if r['z'] and r['z']>0 and f(r['Emax'])>10]
op=sorted([k for k in K if k['t']>1],key=lambda k:-k['t']); lo=[k for k in K if k['t']<.3]; used=set(); ctl=[]
for o in op:
    for c in sorted((k for k in lo if k['c']==o['c'] and k['i'] not in used),key=lambda k:abs(k['z']-o['z']))[:2]: used.add(c['i']); ctl.append(c)
print(len(K),'opaque',len(op),'control',len(ctl)); print('with DESI: opaque',sum(o['desi'] for o in op),'control',sum(o['desi'] for o in ctl),'| with SDSS-V',sum(o['sv'] for o in op),sum(o['sv'] for o in ctl),'| either',sum(o['sv'] or o['desi'] for o in op),sum(o['sv'] or o['desi'] for o in ctl))
json.dump(dict(op=op,ctl=ctl),open('trans_groups.json','w'))
if __name__=='__main__':
    for o in op: print(o['i'],'z',o['z'],'E %.0f'%o['e'],'tau %.2f'%o['t'],o['c'],'DESI' if o['desi'] else '-','SV' if o['sv'] else '-')
