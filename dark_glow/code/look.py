import sys; from final import *
w=sys.argv[1]; A,J=join('false'+w) if glob.glob(f'ff_false{w}_*.npz') else join('falsefirst'); I=infl(A,J); T,JT=join('true'+w); T,JT=T[:,0],JT[:,0]; z=T/JT/I; kn=np.array([bool(near(x)) for x in XG]); print(w,'scatter of the true halo over colours: all %.2f, without known lines %.2f'%(z.std(),z[~kn].std()),'mean %.2f'%z[~kn].mean())
o=np.argsort(-z); print('strongest, no known line:'); [print('  %.4f um  z %.2f  A %.2e  g would be %.1e'%(XG[i],z[i],T[i],1e-11*np.sqrt(max(T[i],0)/UX[i]))) for i in [i for i in o if not kn[i]][:10]]
print('strongest beside known lines:'); [print('  %.4f um  z %.2f '%(XG[i],z[i]),near(XG[i])) for i in [i for i in o if kn[i]][:8]]; print('most negative:',[('%.3f'%XG[i],round(z[i],1)) for i in o[-6:]])
G=1e-11*np.sqrt((np.maximum(T,0)+1.645*1.25*JT*I)/UX); print('limit: median %.1e, best %.1e at %.3f um'%(np.median(G[~kn]),G[~kn].min(),XG[~kn][G[~kn].argmin()])); np.savez(f'limit_{w}.npz',x=XG,G=G,z=z,known=kn,T=T,JT=JT)
for lo,hi in((.75,1.1),(1.1,1.65),(1.65,2.42),(2.42,3.8),(3.8,4.42),(4.42,5)): s=(XG>=lo)&(XG<hi)&~kn; print('  %.2f-%.2f um: %.1e'%(lo,hi,np.median(G[s])))
