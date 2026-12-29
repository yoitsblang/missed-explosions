# which elements change, as a function of speed? Winds chosen by C IV ALONE, so that no other element is favoured.
from stack import *
h=np.load('hits4.npz'); H,R=h['H'],h['R']; kS,kN=NAM.index('SiIV'),NAM.index('NV'); mins=float(sys.argv[2]) if len(sys.argv)>2 else 7.
def civ_only():
    out={}
    for t,m in sorted(zip(H,R),key=lambda x:-abs(x[0][9])):
        c=t[10]; b=beta(c/LN['CIV'])
        if not(1262<c<1531) or abs(t[9])<mins: continue
        # could it be another line of a slower wind? Si IV (1397), C II (1335), N V red side: then C IV changes at the matching place
        if c<1400 and np.isfinite(m[kS,0,1]) and m[kS,0,1]>3: continue
        i=int(t[0]); 
        if i in out: continue
        out[i]=(t,b)
    return out
if __name__=='__main__':
    W=civ_only(); print('winds chosen by C IV alone',len(W)); res={}
    for lo,hi in ((.01,.03),(.03,.05),(.05,.075),(.075,.1),(.1,.13),(.13,.19)):
        P=[(i,0,0,0,0,t[5],t[6],t[7]) for i,(t,b) in W.items() if lo<=b<hi]; 
        if len(P)<4: continue
        O=stack(P,6,5,7); a={n:boot(O[n]) for n in FULL}; c=a['CIV'][1]; res[(lo,hi)]=a
        print(f"{lo:.3f}-{hi:.3f}c n={len(P):3d} C IV {c:+.3f} | "+' '.join(f"{n} {a[n][1]/c:+.2f}+-{a[n][2]/abs(c):.2f}({a[n][0]})" for n in ('OVI','NV','Lya','SiIV','CIII','PV','CII')))
