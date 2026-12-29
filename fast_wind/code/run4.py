from w4 import *
t0=time.time(); PART=int(sys.argv[1]); I,Q,E_,U,B=sets(sorted(glob.glob('q/*.npz'))[PART::3]); C=np.load('cal.npz')['C']; g=np.where(S[I,4]<55000,0,1); T=[];CX=[];H=[];RM=[]
for n,i in enumerate(I):
    q,e,u,m,lam=prep(i,Q[n],E_[n],U[n],C[g[n]]); X,G,_,SG=box(q,e,u,m,lam); h=(i,DD['Z'][i],S[i,7],S[i,6])
    for p,l in enumerate(('NV','SiIV','GAP','LINE')):
        T+=[(*h,*t,p) for t in pairs(X,G,SG,u,lam,SH[l],p)]
        for d in CT[l]: CX+=[(i,d,*t,p) for t in pairs(X,G,SG,u,lam,d,p)]
    for t in single(X,G,SG,m): H.append((*h,*t)); RM.append(comp(t,X,SG,lam))
T=np.array(T,float); CX=np.array(CX,float); np.savez(f'p{PART}_joint4.npz',T=T,C=CX); np.savez(f'p{PART}_hits4.npz',H=np.array(H),R=np.array(RM)); print(len(I),'pairs',round(time.time()-t0),'s; single bands',len(H))
