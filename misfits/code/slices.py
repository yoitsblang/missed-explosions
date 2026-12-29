import sys,time,os
from concurrent.futures import ThreadPoolExecutor
from dl import q
S=open('q1.txt').read().strip(); os.makedirs('sl',exist_ok=True)
def one(a):
    f=f'sl/{a:03d}.csv'
    if os.path.exists(f): return
    t=time.time()
    for k in range(40):
        s=q(S+f' AND p.ra>={a} AND p.ra<{a+10}',600)
        if s.startswith('targetid'): open(f,'w',encoding='utf8').write(s); print(a,s.count('\n')-1,round(time.time()-t),'s',flush=True); return
        print(a,'try',k,s[:120].replace('\n',' '),round(time.time()-t),'s',flush=True); time.sleep(150 if '502' in s[:40] or '504' in s[:40] or '503' in s[:40] else 30)
A=[int(x) for x in sys.argv[2:]] or list(range(0,360,10))
with ThreadPoolExecutor(int(sys.argv[1])) as ex: list(ex.map(one,A))
