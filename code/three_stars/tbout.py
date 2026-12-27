# NOTE 27 December 2026: the depths printed here are for the TESS band, not for red light. Right depths for each colour: tbcor.py
# numbers for the page: passages 2027-2029 from both solutions, slow tipping of the pair's orbit, arrays for the picture
from tb import *
import csv
def passages(v,T):
    p=path(v,T);L=light(p,v[3:6],np.array([v[6],v[7],1-v[6]-v[7]]));s=np.minimum(np.hypot(*(p[:,0,:2]-p[:,2,:2]).T)-v[3],np.hypot(*(p[:,1,:2]-p[:,2,:2]).T)-v[4])-v[5];n=np.diff(np.r_[0,(s<0).astype(int),0]);return [(T[a+L[a:b].argmin()],1-L[a:b].min(),(b-a)*5/60,T[a],T[b-1],p[a,2,2]<p[a,0,2]) for a,b in zip(np.where(n==1)[0],np.where(n==-1)[0])]
z1,z2=np.load('tbm_1.npz'),np.load('tbm_2.npz');T=np.arange(61400,62500,5/1440);A=passages(z1['best'],T);B=passages(z2['best'],T);O=[]
for a in A:
    b=min(B,key=lambda e:abs(e[0]-a[0]))
    if a[1]<.01 or a[0]>62450: continue
    O.append(dict(mid_mjd_tdb=round(a[0],3),depth_percent=round(100*a[1],1),hours=round(a[2],1),begins=round(a[3],3),ends=round(a[4],3),bright_star='behind' if a[5] else 'in front',second_solution_mid=round(b[0],3),second_solution_depth=round(100*b[1],1)))
json.dump(O,open('tbout.json','w'))
for o in O: print(o)
# depth of the pair's own dips over the years, measured at every eclipse
v=z1['best']
for nm,v in(('one',z1['best']),('two',z2['best'])):
    T=np.arange(40000,90000,.02);p=path(v,T,.025);r=p[:,1,:2]-p[:,0,:2];d=np.hypot(*r.T);k=np.where((d[1:-1]<d[:-2])&(d[1:-1]<=d[2:]))[0]+1;beh=p[k,1,2]<p[k,0,2];dep=np.array([ (v[7]*cov1(x,v[4],v[3]) if b else v[6]*cov1(x,v[3],v[4]))/(1+v[10]) for x,b in zip(d[k],beh)]);np.savez(f'tbdep_{nm}.npz',t=T[k],d=dep,b=beh,sep=d[k])
    y=1858.88+T[k]/365.25
    for a in range(1985,2101,5): m=(y>a)&(y<a+1);print(nm,a,'deeper %.2f %% other %.2f %%  distance at mid-dip %.2f'%(100*dep[m&beh].mean(),100*dep[m&~beh].mean(),d[k][m].mean()),end=' ; ')
    print()
