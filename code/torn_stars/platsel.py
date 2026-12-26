# who keeps a steady blue leftover?  rule: level in year 3 (and at least one more of years 2..5) above the level before the flare in green AND red, blue, steady, place quiet before   -> platsel(x) True/False
import json,sys,numpy as np
def sel(x,smin=5,amin=5):
    g,r=x['g'],x['r']; g0,r0=x['g0'],x['r0']   # level, error, scatter, median error, n, span
    if g0[4]<8 or g0[5]<200: return 'no quiet years'
    if g0[2]>max(2.2*g0[3],4.) or g0[2]>.12*x['pk']: return 'not quiet'
    Y=[(a,b) for a,b in zip(g[1:],r[1:]) if a and b and a[2]>=5 and b[2]>=5]
    if len(Y)<2: return 'too few years'
    G=np.array([y[0][0] for y in Y]); GE=np.array([np.hypot(y[0][1],1) for y in Y]); Rr=np.array([y[1][0] for y in Y]); RE=np.array([np.hypot(y[1][1],1) for y in Y])
    mg,eg=np.average(G,weights=GE**-2.),(GE**-2.).sum()**-.5; mr,er=np.average(Rr,weights=RE**-2.),(RE**-2.).sum()**-.5
    if mg<amin or mr<.6*amin or (G<.5*mg).any() or (G>1.8*mg).any() : return 'no steady rest'
    if mg/np.hypot(eg,1.2)<smin*.7 or mg/mr<.85: return 'weak or red'
    if mg>.7*x['pk']: return 'did not fade'
    x['m']=(round(float(mg),1),round(float(np.hypot(eg,1.2)),1),round(float(mr),1),round(float(mg/mr),2),len(Y),[round(float(v),1) for v in G],[round(float(v),1) for v in Rr]); return 'PLATEAU'
if __name__=='__main__':
    import collections
    for c in sys.argv[1:]:
        O=json.load(open(f'plat_{c}.json')); C=collections.Counter(sel(x) for x in O.values()); t=sum(v for k,v in C.items() if k not in('no quiet years','not quiet','too few years')); print(c,len(O),'testable',t,'plateau',C['PLATEAU'],dict(C))
        if c in('tde','sne'):
            for o,x in O.items():
                if sel(x)=='PLATEAU': print('  ',o,x['pk'],2018+round((x['tp']-58119)/365.25,2),x['m'])
