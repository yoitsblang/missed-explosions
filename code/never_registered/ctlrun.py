# control sample through the same automatic steps as the list -> ctlres.json
import json,os,sys,math,collections; sys.path+=['F:/Clusters/nova/holes','F:/Clusters/nova/unrep','F:/Clusters']
import shape,cross2; P='F:/Clusters/nova/unrep/'; C=json.load(open(P+'ctl.json')); R={}
L=[o for o in C['other']+C['sn'] if os.path.exists(P+f'ctl/{o}.json')]
shape.P=P+'ctl_shape/'; os.makedirs(shape.P,exist_ok=True)
import shutil
if not os.path.exists(shape.P+'d'): shutil.copytree(P+'ctl',shape.P+'d')
for o in L:
    try: R[o]=shape.one(o)
    except Exception as e: R[o]=None; print(o,repr(e)[:80])
def good(r):
    if not r or r['neg']>.1 or r['sc']>.45: return False
    B=[z for z in r['b'].values() if 'chi' in z and z['chi']<6 and z['rms']<.16 and z['tf']<250 and z['after']]; return bool(B) and sum(z['n'] for z in r['b'].values())>=8
G=[o for o in L if good(R[o])]; json.dump(dict(R=R,G=G),open(P+'ctl_shape.json','w')); T=C['T']
k=lambda o:'SN' if T[o][0].startswith(('SN','SLSN')) else T[o][0]
print('asked',collections.Counter(map(k,L))); print('pass shape',collections.Counter(map(k,G)))
