# elements against speed, winds chosen by C IV alone. Second column: corrected for light of the emission lines that the wind may not cover. ions2.py 5 <score> <first index> <last index>
from ions import *
a0,a1=(int(x) for x in sys.argv[3:5]) if len(sys.argv)>4 else (0,99999)
SM=lambda y:np.array([np.nanmedian(y[max(j-6,0):j+7]) if np.isfinite(y[max(j-6,0):j+7]).sum()>3 else np.nan for j in range(len(y))])
def cont(n,lam,u):          # power law through 1275-1290, 1320-1360, 1430-1480, 1600-1690 A
    y=np.where(u&(B[n]>0),B[n],np.nan); s=np.zeros(M,bool)
    for a,b in ((1275,1290),(1320,1360),(1430,1480),(1600,1690)): s|=(lam>a)&(lam<b)
    s&=np.isfinite(y); 
    if s.sum()<25: return np.ones(M)
    x=np.log(lam); p=np.polyfit(x[s],np.log(y[s]),1); r=np.log(y[s])-np.polyval(p,x[s]); k=abs(r)<2.5*1.48*np.median(abs(r-np.median(r)))+.02; p=np.polyfit(x[s][k],np.log(y[s][k]),1); f=np.nan_to_num(SM(y)/np.exp(np.polyval(p,x)),nan=1.); return np.clip(f,1,5)
def read(t,nm,cor):
    i=int(t[0]); n=pos[i]; q,e,u,m,lam=PC[i]; o=int(t[6])+WD[int(t[5])]//2+int(round(np.log(FULL[nm]/LN['CIV'])/db)); h=max(WD[int(t[5])]//2,2); 
    if o-h<8 or o+h>M-8: return np.nan
    sg=-np.sign(t[7]); s=np.arange(o-h,o+h+1); g=u[s]&(e[s]<.3)
    if g.mean()<.7: return np.nan
    sb=np.r_[np.arange(max(o-h-9,0),o-h-1),np.arange(o+h+2,min(o+h+10,M))]; gb=u[sb]&(e[sb]<.3)
    if gb.sum()<8: return np.nan
    v=np.average(q[s][g],weights=1/(e[s][g]**2+.0009))-np.average(q[sb][gb],weights=1/(e[sb][gb]**2+.0009)); 
    if cor: v*=np.median(CN[i][s])
    return v*sg
if __name__=='__main__':
    W={i:v for i,v in civ_only().items() if a0<=i<a1}; PC={};CN={}
    for i in W: n=pos[i]; PC[i]=prep(i,Q[n],E_[n],U[n],C[g[n]]); CN[i]=cont(n,PC[i][4],PC[i][2])
    print('winds',len(W)); rng=np.random.default_rng(3); el=('OVI','NV','Lya','SiIV','CIII','PV','SIV','CII'); TAB={}
    for cor in (0,1):
        print('corrected for emission lines' if cor else 'as measured')
        for lo,hi in ((.012,.03),(.03,.05),(.05,.075),(.075,.1),(.1,.13),(.13,.2)):
            P=[t for i,(t,b) in W.items() if lo<=b<hi]; c=np.array([read(t,'CIV',cor) for t in P]); o=[]
            for nm in el:
                v=np.array([read(t,nm,cor) for t in P]); k=np.isfinite(v)&np.isfinite(c); 
                if k.sum()<5: o.append(f"{nm}   --    "); continue
                r=v[k].sum()/c[k].sum(); bs=[(lambda j:v[k][j].sum()/c[k][j].sum())(rng.integers(0,k.sum(),k.sum())) for _ in range(400)]; o.append(f"{nm} {r:+.2f}±{np.std(bs):.2f}({k.sum()})"); TAB[f'{cor}_{lo}_{nm}']=(r,np.std(bs),k.sum())
            print(f"  {lo:.3f}-{hi:.3f} n={len(P):3d} C IV {np.nanmean(c):+.2f} "+' '.join(o))
    np.savez(f'ions_{a0}.npz',**TAB)
