# the line as a referee + part 9 B, the dark share
import json,math,numpy as np,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from dark2 import *
import dark_c
from two_light import run,G
def light(n,zs,zl):
    b,_=run(n,zs,ZL=[zl]); t=min(b,key=lambda t:t[0]); g,y=G[t[2]]; f=t[3][0]*float(np.interp(1.6,g,y)); d=Dc(zl)*(1+zl)*3.0857e24; return 4*math.pi*d*d*f*1e-29/(1+zl)/(4*math.pi*(3.0857e19)**2*10**(-.4*(4.66+48.6)))
sc=rc.std(ddof=2); print('referee: distance of each choice from the line, in units of the control scatter %.3f'%sc)
for nm,alt in (('J0152-2448',.22),('J0102+2445',.27),('J0123-0455',.674),('J0028+0631',.29),('J2305+3714',.473),('J2350+3654',.3038),('J1344+6200',.38),('J0501-4118',.27)):
    o=[o for o in O if o['name']==nm][0]; a=res((math.log10(light(o['id'],o['zs'],alt)),math.log10(sig(o['sep'],o['zs'],alt)))); print('  %-11s mine %.2f: %+.1f | other %.3f: %+.1f'%(nm,o['zl'],res(o['P'])/sc,alt,a/sc))
from scipy.special import gammainc
def share(o,ml):
    M=o['LH']*ml; Re=(10**.60 if o['zl']<.5 else 10**.42)*(M/5e10)**.75; Rk=o['sep']/2/206264.806*Dc(o['zl'])/(1+o['zl'])*1000; inn=gammainc(8,7.669*(Rk/Re)**.25); return Rk/Re,1-M*inn/o['ME'],Rk,Re
for ml in (.75,1.25):
    for nm,K in (('control',C),('new',N),('all',O)):
        X=np.array([share(o,ml)[:2] for o in K]); r=spearmanr(X[:,0],X[:,1]); q=np.argsort(X[:,0]); h=len(q)//3; print('M/L %.2f %-8s n %d dark share median %.2f (16-84%%: %.2f to %.2f); small rings %.2f, big rings %.2f; rank correlation %.2f p %.1e; below zero: %d'%(ml,nm,len(K),np.median(X[:,1]),*np.percentile(X[:,1],[16,84]),np.median(X[q[:h],1]),np.median(X[q[-h:],1]),r[0],r[1],(X[:,1]<0).sum()))
for o in O: o['share']=[share(o,.75)[1],share(o,1.25)[1]]; o['Rk'],o['Re']=share(o,.75)[2:4]
json.dump([{k:(v if not isinstance(v,tuple) else list(v)) for k,v in o.items()} for o in O],open('spx/dark3.json','w'))
