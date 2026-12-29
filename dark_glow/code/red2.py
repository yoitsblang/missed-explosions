# the tiles still missing away from the Milky Way: red2.py <worker> <workers> <threads>   (same reading as red.py)
import sys,red,numpy as np
W=int(sys.argv[2]); o=red.order(); ra,de=red.nest2ang(32,o); l,b=red.gal(ra,de); L=[int(n) for n in o[abs(b)>19]]
done=set()
for f in red.glob.glob('out/s_*.npz'): done|=set(np.load(f)['n'].tolist())
L=[n for n in L if n not in done]; w=int(sys.argv[1]); P=L[w::W]; print('missing',len(L),'mine',len(P),flush=True)
th=int(sys.argv[3]); buf=[]; t0=red.time.time(); c=0
def save():
    global buf
    if buf: np.savez(f'out/s_{w+5}_{int(red.time.time())}.npz',**{k:np.array([r[k] for r in buf]) for k in buf[0]}); buf=[]
with red.T(th) as ex:
    Q=set(); it=iter(P); end=False
    while True:
        while not end and len(Q)<=th:
            try: Q.add(ex.submit(red.one,next(it)))
            except StopIteration: end=True
        if not Q or red.os.path.exists('STOP'): break
        d=next(red.as_completed(Q)); Q.remove(d)
        try: buf.append(d.result()); c+=1
        except Exception as e: print('ERR',repr(e)[:150],flush=True)
        if len(buf)>=40: save(); print(c,round((red.time.time()-t0)/c,2),'s/tile',red.time.strftime('%H:%M'),flush=True)
save(); print('end',c,round(red.time.time()-t0),flush=True)
