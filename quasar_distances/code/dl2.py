import json,sys; from get2 import *
def mq(a):
    for k in range(3):
        H,R=q('VII/294/catalog',**{'RAJ2000':f'{a}..{a+5}','Rmag':'18.0..19.6','rz':'!=DR16Q','-out':'RAJ2000,DEJ2000,Name,Type,Rmag,Bmag,z,rName,rz','-out.max':90000})
        if R: break
    return H,R
def qu(a):
    for k in range(3):
        H,R=q('J/ApJ/964/69',**{'RA_ICRS':f'{a}..{a+10}','Gmag':'18.4..19.05','-out':'GaiaDR3,objID,zQuaia,e_zQuaia,RA_ICRS,DE_ICRS,Gmag,BPmag,RPmag,W1mag,W2mag'})
        if R: break
    return H,R
f,st,o={'mq':(mq,5,'mq2.json'),'qu':(qu,10,'quaia2.json')}[sys.argv[1]]
with ThreadPoolExecutor(2 if sys.argv[1]=='mq' else 1) as ex: A=list(ex.map(f,range(0,360,st)))
H=[a[0] for a in A if a[0]][0]; R=[r for a in A for r in a[1]]; json.dump(dict(H=H,R=R),open(o,'w')); print(H,len(R),'empty',sum(not a[1] for a in A),'max',max(len(a[1]) for a in A))
