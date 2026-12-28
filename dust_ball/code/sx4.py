# rule S1, last line: band at another place, 3.31 to 3.80 in steps of 0.03, limit 5
import json,sys,numpy as np; sys.argv=['x']; from sx3 import fit
for n in('ball','g5','d103','d200'):
    D=json.load(open(f'sxb/{n}.json')); R=D['rows']; S=[[r[k] for r in R if r[k]] for k in range(len(D['C']))]; T=[]
    for l0 in np.arange(3.29,3.56,.03):
        F=[fit(s,l0) if len(s)>15 else None for s in S]; e=np.array([f[0] for f in F[1:] if f])
        if F[0] and len(e)>7: T.append((round(float(l0),2),round((F[0][0]-np.median(e))/max(np.std(e),1.4826*np.median(abs(e-np.median(e)))),1)))
    print(n,T)
