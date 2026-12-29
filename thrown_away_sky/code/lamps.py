# street lamps in the night sky over Apache Point, per year; and the red glow with the Sun
import numpy as np,glob
N=int((np.log(10350)-np.log(3650.))/(1e-4*np.log(10)))+1; L=np.exp(np.log(3650.)+np.arange(N)*1e-4*np.log(10)); S=[];M=[]
for f in sorted(glob.glob('old/*.npz')):
    z=np.load(f); S+=list(z['s']); M+=list(z['k'][:,1])
for f in glob.glob('new/APO_*.npz'): z=np.load(f); S.append(z['s']); M.append(int(f.split('_')[1]))
S=np.array(S,'f4'); M=np.array(M); Y=2000+(M-51544)/365.25
def eq(a,b,c1,c2):  # line area over the neighbouring light
    i=(L>a)&(L<b); j=((L>c1[0])&(L<c1[1]))|((L>c2[0])&(L<c2[1])); c=np.nanmedian(S[:,j],1); d=np.gradient(L)[i]; return ((S[:,i]-c[:,None])*d).sum(1),c
q={'Na 4978+83 (high-pressure sodium)':(4970,4995,(4940,4960),(5030,5060)),'Na 5683+88':(5676,5702,(5640,5660),(5715,5735)),'Hg 4358':(4353,4366,(4320,4345),(4375,4395)),'Hg 5461':(5456,5469,(5440,5452),(5475,5490)),'Na 5890+96':(5884,5904,(5850,5865),(5925,5945)),'OI 6300':(6294,6310,(6270,6280),(6335,6350))}
R={k:eq(*v) for k,v in q.items()}; b=[np.nanmedian(S[:,(L>x-20)&(L<x+20)],1) for x in (4520,4800,5300)]; R['LED hump 4520/4800']=(b[0]/b[1]*0+b[0]/b[1],None); R['5300 dark sky']=(b[2],None)
yr=np.arange(2000,2027); print('year n '+' | '.join(R)); 
for y in yr:
    i=(Y>=y)&(Y<y+1)
    if i.sum()>4: print(y,i.sum(),' '.join('%9.3f'%np.nanmedian(v[0][i]) for v in R.values()))
np.savez('lamps.npz',M=M,**{k.split(' (')[0].replace(' ','_').replace('/','_').replace('+','_'):v[0] for k,v in R.items()})
