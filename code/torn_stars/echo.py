# infrared history (NEOWISE, 2014-2024) of many flares at once, looking for dust that glows after the flare.   echo.py STREAM NSTREAMS -> echo/v/<name>.json (visits)
import json,sys,os,math,numpy as np,time
from gator import up
k,n=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('echo/v',exist_ok=True); X=json.load(open('echo_list.json')); L=[x for x in X if not os.path.exists(f'echo/v/{x[0]}.json')]; C=[L[i:i+50] for i in range(0,len(L),50)][k::n]; print('to do',sum(map(len,C)),flush=True)
def visits(R):
    R=sorted(R); V=[]; g=[]
    for r in R+[(1e9,)*5]:
        if g and r[0]-g[-1][0]>20:
            o=[g[0][0],g[-1][0],len(g)]
            for j,z in((1,309.54e6),(3,171.79e6)):
                f=np.array([z*10**(-.4*x[j]) for x in g if x[j]==x[j]])
                if len(f)<3: o+=[None,None]; continue
                m=np.median(f); s=1.48*np.median(abs(f-m)); q=f[abs(f-m)<=max(4*s,.03*m)]; o+=[round(float(q.mean()),1),round(float(max(q.std(),.02*m)/len(q)**.5),1)]
            V.append(o); g=[]
        g.append(r)
    return V
for c in C:
    t=time.time()
    try: s=up([(x[0],x[1],x[2]) for x in c])
    except Exception as e: print('FAIL',repr(e)[:80],flush=True); time.sleep(30); continue
    H=None; O={x[0]:[] for x in c}
    for l in s.split('\n'):
        if l.startswith('|') and H is None: H=[h.strip() for h in l.split('|')[1:-1]]; W=[i for i,h in enumerate(l) if h=='|']; I={h:(W[j],W[j+1]) for j,h in enumerate(H)}
        if not l or l[0] in '|\\': continue
        g=lambda h:l[I[h][0]:I[h][1]].strip()
        fl=lambda h:float('nan') if g(h) in('null','') else float(g(h))
        if g('qual_frame') in('0','null') : continue
        if g('name_01') in O: O[g('name_01')].append((fl('mjd'),fl('w1mpro'),fl('w1sigmpro'),fl('w2mpro'),fl('w2sigmpro')))
    if sum(bool(R) for R in O.values())<len(c)/3: print('EMPTY ANSWER',s[:150].replace(chr(10),' '),flush=True); time.sleep(60); continue
    for o,R in O.items(): json.dump(visits(R) if R else [],open(f'echo/v/{o}.json','w'))
    print(len(c),sum(bool(v) for v in O.values()),round(time.time()-t),'s',flush=True)
print('END')
