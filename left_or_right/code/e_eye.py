# Euclid eye sample against the program, coin still on: limit from the first 150, error e and readable share f from the other 150
import re,numpy as np
from PIL import Image
from hand import score
L=open('eye_names.txt').read().split('\n'); A={int(a):b for l in open('eye_answers.txt') for a,b in re.findall(r'(\d+)([LR])',l.split(':',1)[1])}
E=[]
for i,n in enumerate(L): H,st,ba,a=score(np.array(Image.open(f'eye/{n[:-4]}.png').convert('L'))); E.append((i,H,st,{'L':1,'R':-1}.get(A.get(i),0)))
E=np.array(E); np.save('e_eye.npy',E); rd=E[:,3]!=0; bad=E[:,1]*E[:,3]<0
print('readable by eye',rd.sum(),'of',len(E),'"L"',(E[:,3]>0).sum(),'"R"',(E[:,3]<0).sum(),'| program coin on H>0:',(E[:,1]>0).mean().round(3)); lim=None
for nm,k in(('first 150 (setting)',E[:,0]<150),('other 150 (testing)',E[:,0]>=150)):
    print(nm,'readable',(k&rd).sum())
    for l in(.1,.2,.3,.4,.5,.6):
        u=k&(abs(E[:,1])>l); r=u&rd; w=(r&bad).sum(); s=w/max(r.sum(),1); f=r.sum()/max(u.sum(),1); print(f'  |H|>{l} kept {u.sum()} readable {r.sum()} wrong {w} = {100*s:.1f} % | readable share f {f:.3f} +- {(f*(1-f)/max(u.sum(),1))**.5:.3f}')
        if nm.startswith('first') and lim is None and s<=.03: lim=l
    if nm.startswith('first'): print('LIMIT BY THE RULE: |H| >',lim,'| strength limit S2: middle of readable',np.median(E[k&rd,2]).round(3))
print('opposite',[(int(e[0]),round(e[1],2)) for e in E[bad]])
