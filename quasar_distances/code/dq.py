import json; from get import *
def one(a):
    for k in range(3):
        H,R=q('J/ApJ/964/69',**{'RA_ICRS':f'{a}..{a+10}','Gmag':'<18.4','-out':'GaiaDR3,objID,zQuaia,e_zQuaia,RA_ICRS,DE_ICRS,Gmag,BPmag,RPmag,W1mag,W2mag'})
        if R: break
    return H,R
with ThreadPoolExecutor(4) as ex: A=list(ex.map(one,range(0,360,10)))
H=[a[0] for a in A if a[0]][0]; R=[r for a in A for r in a[1]]; json.dump(dict(H=H,R=R),open('quaia.json','w')); print(H,len(R),'empty',sum(not a[1] for a in A),max(len(a[1]) for a in A))
