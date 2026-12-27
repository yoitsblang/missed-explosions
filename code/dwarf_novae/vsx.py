import json,sys,os; os.chdir('holes'); sys.path.insert(0,'.'); import cross2
C=''; O=json.load(open(C+'cvlist.json')); K=json.load(open(C+'known.json'))
L=sorted([(o,v['ra'],v['dec']) for o,v in O.items() if o not in K],key=lambda x:-O[x[0]]['p']); print(len(L),flush=True)
import time
for k in range(6):
    r=cross2.run(L,C+'vsx.json',R=4,n=60)
    if len(r)>=len(L): break
    time.sleep(20)
print('END',len(r))
