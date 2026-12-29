# part 6: galaxy in front, blind. tl6.py A|B|T k0 kn   (T = twins)
import sys,json,os; from two_light import *
p,k0,kn=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
if p=='7': json.dump([[l.split()[0],float(l.split()[1]),float(l.split()[2]),float(l.split()[3])] for l in open('tpl/t7.txt')],open('tpl/t7.json','w'))
K=[(q[0],q[0],q[3],None) for q in json.load(open('tpl/t7.json'))] if p=='7' else [('t6%s%02d'%(p,i),q[0],q[3],q[4]) for i,q in enumerate(json.load(open('tpl/t6.json'))[p])] if p in 'AB' else [('tw_'+q[0].replace('+','p').replace('-','m'),q[0],q[3],None) for q in json.load(open('tpl/tw.json')) if q[3]]
for n,name,zs,zt in K[k0::kn]:
    if not os.path.exists(f'spx/{n}.json'): continue
    try:
        b0,D=run(n,zs,gal=False); bb,_=run(n,zs,ZL=np.arange(.02,min(zs-.02,1.4),.03)); t=min(bb,key=lambda t:t[0]); b2,_=run(n,zs,ZL=np.arange(max(.01,t[1]-.06),min(zs,t[1]+.061),.01)); bb=bb+b2
    except Exception as e: print(json.dumps(dict(name=name,err=repr(e)[:80])),flush=True); continue
    t=min(bb,key=lambda t:t[0]); x=D[0]; sc=max(1,t[0]/(len(x)-15)); M={}
    for u in bb: M[round(u[1],2)]=min(M.get(round(u[1],2),1e9),u[0])
    al=[z for z in M if M[z]<t[0]+4*sc]; h=(x>1.6)&(x<2); g=t[3][0]*np.median(obs(G[t[2]],x,D[3],t[1])[h]); T=np.median(D[1][h]); q=sum(v*np.median(y[h]) for v,y in zip(t[3][1:11],D[4]))
    print(json.dumps(dict(id=n,name=name,zs=zs,zt=zt,zl=round(t[1],3),lo=min(al),hi=max(al),tpl=t[2],gain=round((b0[0][0]-t[0])/sc),galH=round(float(g),1),qsoH=round(float(q),1),totH=round(float(T),1),n=len(x),chi=round(t[0]/len(x),2))),flush=True)
