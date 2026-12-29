import numpy as np; from tw import *
def sig(s,m):   # expected scatter between two copies, from the artificial strings
    sm=np.interp(s,[.4,.6,.8,1.,1.5,2,3],[.16,.14,.11,.08,.05,.045,.03])*np.interp(m,[22,24.5,25.2],[.9,1,1.25]); sa=np.interp(s,[.4,.6,.8,1.5,3],[.2,.12,.1,.1,.08])*np.interp(m,[22,24.5,25.2],[.85,1,1.25]); se=np.interp(s,[.4,.8,1.5,3],[.2,.13,.12,.10])*np.interp(m,[22,24.5,25.2],[.9,1,1.2]); su=np.full(np.shape(s),.13); return sm,sa,se,su
def chi(D,r=None):
    r=r or diff(D); s=D['s']; sm,sa,se,su=sig(s,r['m']); q=[(r['dm']/np.hypot(sm,r['sm']))**2,(r['da']/sa)**2,(r['de']/se)**2/2*1.0,((r['dmu']+.0)/su)**2]
    for b in 'yjh': q.append((r['c'+b]/np.hypot(r['sc'+b],.10*abs(r['q'+b])))**2)
    q=np.array(q); q=np.where(np.isfinite(q),q,1.); return q,r
if __name__=='__main__':
    o=np.load('inj.npz')['o']; f=o[:,2]==1; F={'s':o[f,0]}; m=o[f,3]; sm,sa,se,su=sig(o[f,0],m); c=(o[f,4]/sm)**2+(o[f,5]/sa)**2+(o[f,6]/se)**2/2+(o[f,7]/su)**2
    D=rd(range(0,768,20)); q,r=chi(D); g=q[:4].sum(0); cc=q[4:].sum(0); A=sum(len(np.load(f'pairs/{i:04d}.npz')['cu']) for i in range(0,760,20)); 
    area=0
    for i in range(0,760,20): z=np.load(f'pairs/{i:04d}.npz'); u=z['cu']; dec=u%10000/10-90+.05; n=z['cc']; area+=(np.cos(np.radians(dec))*.01*np.minimum(1,n/np.median(n))).sum()
    print('area deg2',round(area,1),'pairs',len(g),'per deg2',len(g)/area)
    for M in (24.5,25.2):
        for C in (4,6,8,12):
            for lo,hi in((.35,.55),(.55,.9),(.9,1.25),(1.25,1.75),(1.75,2.5),(2.5,4)):
                k=(r['m']<M)&(D['s']>lo)&(D['s']<hi)&(g<C); kk=k&(cc<9); ki=(o[f,0]>lo)&(o[f,0]<hi)&(m<M); ko=(o[:,0]>lo)&(o[:,0]<hi)&(o[:,1]<M); print(M,C,(lo,hi),'twins/deg2 shape %.1f shape+colour %.1f'%(k.sum()/area,kk.sum()/area),'efficiency(shape) %.2f'%(((c<C)&ki).sum()/max(1,ko.sum())))
