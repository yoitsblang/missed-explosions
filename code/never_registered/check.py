# the good ones: known stars / active cores, by HEASARC (VSX, Milliquas), our glare rule source list and the older supernova lists
import json,sys,math,csv; sys.path+=['F:/Clusters/nova/holes','F:/Clusters/nova/unrep']; import cross2,lists,dr2
P='F:/Clusters/nova/unrep/'; R=json.load(open(P+'shape.json')); G=json.load(open(P+'good.json')); L=[(o,R[o]['ra'],R[o]['dec']) for o in G]
C=cross2.run(L,P+'cross.json'); D=dr2.near(L,5); v=[o for o in G if any(x[0]=='aavsovsx' and x[1]<3 for x in C.get(o,[]))]; q=[o for o in G if any(x[0]=='milliquas' and x[1]<2 for x in C.get(o,[]))]
print('asked',len(C),'VSX',len(v),[C[o][0] for o in v][:12]); print('Milliquas',len(q),[(o,[x for x in C[o] if x[0]=='milliquas'][0][2:]) for o in q][:12]); print('ZTF Ia samples',len(D),dict(list(D.items())[:10]))
