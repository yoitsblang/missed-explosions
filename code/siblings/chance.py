import json,pickle,math,numpy as np,csv
T=pickle.load(open('tns.pkl','rb')); D=np.array([t[0] for t in T]); A=np.array([t[1] for t in T]); R='../../'; E={}
for f in('supernovae/list','supernovae/small_galaxies','hidden_2018/list','filed_as_stars/list','never_registered/list','never_registered/possible'):
    E[f]=[(float(r['ra_deg']),float(r['dec_deg'])) for r in csv.DictReader(open(R+f+'.csv',encoding='utf8'))]
def cnt(L,dx,dy,r0,r1):
    n=0
    for a,d in L:
        a2=a+dx/60/math.cos(math.radians(d)); d2=d+dy/60; p,q=np.searchsorted(D,[d2-r1/3600,d2+r1/3600]); s=np.hypot(((A[p:q]-a2+180)%360-180)*math.cos(math.radians(d2)),D[p:q]-d2)*3600; n+=bool(((s>=r0)&(s<r1)).any())
    return n
for f,L in E.items():
    for r in((2,10),(10,30),(30,60)):
        c=[cnt(L,x,y,*r) for x,y in((6,0),(-6,0),(0,6),(0,-6),(9,9),(-9,9),(9,-9),(-9,-9))]; print(f,len(L),r,'found',cnt(L,0,0,*r),'by chance %.1f'%np.mean(c))
