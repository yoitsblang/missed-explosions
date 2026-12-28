# checks made AFTER the verdict of zf.py (28 Dec 2026): does the answer hang on one control, on one half of the pictures, on the slope?
import io,contextlib,random
src=open('zf.py',encoding='utf8').read(); 
with contextlib.redirect_stdout(io.StringIO()): exec(src.split("G,T=tmpl(con,S)\nfor n in")[0])
def res(n,G,T):
    z,ch,df=fit(n,S,G,T); d=(ch-ch.min())/max(1,ch.min()/df); at=lambda v: d[abs(ZG-v).argmin()]; return z,at(.041),at(.048),at(.131)
print('all','%.3f worse .041 %.0f .048 %.0f .131 %.1f'%res('eye',*tmpl(con,S)))
for o in con: print('template without',o,'%.3f worse .041 %.0f .048 %.0f .131 %.1f'%res('eye',*tmpl([c for c in con if c!=o],S)))
near=[c for c in con if KN[c]<.08 and c!='c4']; far=[c for c in con if KN[c]>=.08]; print('template near ones only',near,'%.3f %.0f %.0f %.1f'%res('eye',*tmpl(near,S))); print('template far ones only',far,'%.3f %.0f %.0f %.1f'%res('eye',*tmpl(far,S))); print('template ring galaxy alone','%.3f %.0f %.0f %.1f'%res('eye',*tmpl(['pgc'],S)))
G,T=tmpl(con,S); raw=json.load(open(D+'eye_s.json')); random.seed(1); Z=[]
import tempfile; p=D+'eyeboot_s.json'
for k in range(60):
    json.dump([random.choice(raw) for _ in raw],open(p,'w')); S['eyeboot']=load('eyeboot'); Z.append(fit('eyeboot',S,G,T)[0])
os.remove(p); Z=np.array(Z); print('pictures redrawn 60 times: median %.3f, middle two thirds %.3f to %.3f, lowest %.3f, highest %.3f, below .06: %d'%(np.median(Z),*np.percentile(Z,[16,84]),Z.min(),Z.max(),(Z<.06).sum()))
for n in ['c0','c1','c2','c3','c5','c6','c7']:
    rw=json.load(open(D+n+'_s.json')); G2,T2=tmpl([m for m in con if m!=n],S); z=[]
    # controls made as faint and noisy as the Eye: noise added so that the scatter per value matches
    e_eye=np.median([x[2]/x[1] for x in raw if x[1]>0]); 
    for k in range(12):
        m=np.median([x[1] for x in rw]); q=random.sample(rw,min(len(rw),len(raw))); json.dump([[x[0],x[1]+random.gauss(0,e_eye*m),math.hypot(x[2],e_eye*m)] for x in q],open(p,'w')); S['b']=None; S['eyeboot']=load('eyeboot'); z.append(fit('eyeboot',S,G2,T2)[0])
    print(n,'true %.3f, as noisy as the Eye: median %.3f, spread %.3f to %.3f'%(KN[n],np.median(z),min(z),max(z)))
os.path.exists(p) and os.remove(p)
