import json,sys; from get import *
def one(a):
    for k in range(3):
        H,R=q('VII/294/catalog',**{'RAJ2000':f'{a}..{a+5}','Rmag':'<18.3','-out':'RAJ2000,DEJ2000,Name,Type,Rmag,Bmag,z,rName,rz'})
        if R: break
    return H,R
with ThreadPoolExecutor(4) as ex: A=list(ex.map(one,range(0,360,5)))
H=[a[0] for a in A if a[0]][0]; R=[r for a in A for r in a[1]]; json.dump(dict(H=H,R=R),open('mq.json','w')); print(H,len(R),'chunks empty',sum(not a[1] for a in A),'max chunk',max(len(a[1]) for a in A))
