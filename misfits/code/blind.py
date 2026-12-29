# mixed, shuffled sheets: open ones + 60 ordinary control quasars. Candidate redshifts from my three own methods only. Key kept apart (key.json)
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,numpy as np,sys,fit,match
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter1d
F=lambda s:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',s); X=10**fit.G
G=json.load(open('groups.json')); R=json.load(open('fit.json')); L=json.load(open('lines.json')); ctl=[str(t) for t in np.load('control_ids.npy')]
SE=json.load(open('seeds.json')); T=[(k[-7:],z,match.shape(k)) for k,z in SE.items()]
MK=[('Lya',1216),('CIV',1549),('Al3',1857),('C3',1909),('F2',2382),('F2',2600),('Mg2',2800),('O2',3728),('K',3934),('Hg',4341),('Hb',4862),('O3',5008),('Ha',6564),('Na',5893)]
def cands(t,M):
    P=[(q[1],1.3*(1-q[0]/R[t]['chi0'])) for q in R[t]['best'][:3]]+[(q[0],(q[1]+.6*q[2])/3.2) for q in L.get(t,[])]+[(q[1],q[0]) for q in M]
    o=[]
    for z,s in sorted(P,key=lambda p:-p[1]):
        for c in o:
            if abs(np.log((1+z)/(1+c[0])))<.02: c[1]+=.6*s; break
        else: o.append([z,s])
    return sorted(o,key=lambda c:-c[1])[:4]
def panel(d,x0,y0,W,H,t,n,C):
    f,w=fit.spec(t); m=w>0; g=np.interp(X,X[m],f[m]); g=gaussian_filter1d(g,.9); g2=g[(X>3700)&(X<9600)]; lo,hi=np.percentile(g2,[.7,99.4]); lo=min(lo,0) if lo<.35*hi else lo-.15*(hi-lo); hi+=.12*(hi-lo)
    px=lambda l:x0+6+(l-3600)/(9824-3600)*(W-14); py=lambda v:y0+H-14-(np.clip(v,lo,hi)-lo)/(hi-lo)*(H-42)
    d.rectangle([px(7586),y0+26,px(7680),y0+H-14],fill='#eeeeee')
    for l in range(4000,9801,1000): d.line([px(l),y0+H-18,px(l),y0+H-14],fill='#888'); d.text((px(l)-10,y0+H-14),str(l//100),font=F(10),fill='#999')
    for (z,s),c,yy in zip(C[:2],('#d62728','#1a9641'),(15,26)):
        for nm,l in MK:
            l=l*(1+z)
            if 3620<l<9800: d.line([px(l),y0+yy+9,px(l),y0+yy+15],fill=c); d.text((px(l)-7,y0+yy-2),nm,font=F(10),fill=c)
    d.line([(px(a),py(b)) for a,b in zip(X,g)],fill='#1b4f9c',width=1)
    if lo<=0: d.line([px(3600),py(0),px(9824),py(0)],fill='#bbbbbb')
    d.text((x0+4,y0-1),f"{n}   "+'   '.join(f"{z:.3f} ({s:.1f})" for z,s in C),font=F(12),fill='#000')
def sheet(items,out,cols=2,W=780,H=172):
    rows=-(-len(items)//cols); im=Image.new('RGB',(cols*W,rows*H),'white'); d=ImageDraw.Draw(im)
    for i,(n,t,C) in enumerate(items): panel(d,(i%cols)*W,(i//cols)*H,W,H,t,n,C); d.line([(i%cols)*W,(i//cols)*H+H-1,(i%cols)*W+W,(i//cols)*H+H-1],fill='#ddd')
    im.save(out)
if __name__=='__main__':
    ids=G['open, nothing known']+G['open, other z known']+ctl; ids=sorted(set(ids)); np.random.default_rng(291226).shuffle(ids); json.dump(ids,open('key.json','w')); os.makedirs('sh',exist_ok=True); CC={}; it=[]
    for n,t in enumerate(ids): C=cands(t,match.corr(match.shape(t),[x for x in T if x[0]!=t[-7:]])); CC[t]=C; it.append((n+1,t,C))
    json.dump(CC,open('cands.json','w'))
    for s in range(0,len(it),24): sheet(it[s:s+24],f'sh/b{s//24+1:02d}.png')
    print(len(ids),-(-len(it)//24))
