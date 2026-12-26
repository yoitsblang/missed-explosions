# the same yes/no rule as in mtest.py on my own flares (full public ZTF history, dust taken off)
import json,os,numpy as np,sys,collections; from mtest import feat,passes; from plh import series
P='../../unrep/'; J=json.load(open(P+'judged.json')); E=json.load(open(P+'eye.json')); DU=json.load(open(P+'dust.json')); A=json.load(open(P+'anil.json')); H=[f[:-4] for f in os.listdir('H')]; C=collections.Counter(); O={}
for o in H:
    try: R,t0=series(o,20)
    except Exception as e: C['ERR']+=1; continue
    if 'g' not in R or 'r' not in R: C['one colour only']+=1; continue
    ax=DU.get(o) or 0; G={'g':R['g']*[1,10**(.4*3.17*ax),10**(.4*3.17*ax)],'r':R['r']*[1,10**(.4*2.27*ax),10**(.4*2.27*ax)]}; x=feat(G); p=passes(x); C[p]+=1; O[o]=(p,x)
print(len(H),dict(C.most_common())); json.dump(O,open('sel2.json','w'),default=float)
for o,(p,x) in sorted(O.items(),key=lambda q:-(q[1][1]['c2'] or 0) if q[1][1] else 0):
    if p=="PASS" and o in J: v=J[o]; h=v['host']; print(o,'pk',round(x['pk'],1),'sn',round(x['sn'],1),'pre',round(x['prms'],2),round(x['pmax'],2),'g/r',round(x['c1'],2),round(x['c2'],2),'late',round(x['lr'],2),round(x['ls'],1),'| r',h['r'] and round(h['r'],1),'W',h['w'],'z',v.get('z') and round(v['z'],2),'M',v.get('M'),'|',v['why'][:30] or 'ok','|','A '+A[o].get('TDE_prob_PRF','-')[:4] if o in A else '','G' if v['garr'] else '')
