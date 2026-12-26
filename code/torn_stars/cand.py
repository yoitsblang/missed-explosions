import json,csv,math,numpy as np,ser
O=json.load(open('off.json')); Z=json.load(open('zlist.json')); T=json.load(open('table.json')); LF={x['oid']:x for x in json.load(open(ser.P+'left.json'))}
def sx(a,d):
    h=a/15; H=int(h); M=int((h-H)*60); s=((h-H)*60-M)*60; g='-' if d<0 else '+'; d=abs(d); A=int(d); B=int((d-A)*60); C=((d-A)*60-B)*60; return f'{H:02d}:{M:02d}:{s:05.2f} {g}{A:02d}:{B:02d}:{C:04.1f}'
def lt(z,n=4000): x=(np.arange(n)+.5)*z/n; return (1/((1+x)*np.sqrt(.3*(1+x)**3+.7))).sum()*z/n*13.97
if __name__!="__main__": Z={}
yr=lambda t:2018+(t-58119)/365.25
for o in Z:
    R,s=ser.get(o,6); v=np.array(sorted([(*r,) for f in 'gr' for r in R[f]])); pk=T.get(o,{}).get('peak',30); tp=T.get(o,{}).get('tp'); 
    if tp is None: print(o,'no table'); continue
    # last time clearly dark, first time clearly bright before the peak
    b=[r for r in v if r[1]>4*r[2] and r[1]>.12*pk and tp-420<r[0]<=tp+5]; t1=b[0][0] if b else None
    for i in range(len(b)-1):
        if b[i+1][0]-b[i][0]>60 and b[i][0]<tp-60: t1=b[i+1][0]
    dk=[r[0] for r in v if r[0]<t1 and r[2]<.15*pk and r[1]<3*r[2]] if t1 else []
    z=Z[o].get('z'); print(o,sx(O[o]['ra'],O[o]['dec']),'| dark %.2f bright %.2f peak %.2f'%(yr(dk[-1]) if dk else 0,yr(t1),yr(tp)),'| z',z,'Gly',z and round(lt(z),1),'| first alert %.2f'%yr(LF[o]['firstmjd']) if o in LF else '', T[o].get('mag'),T[o].get('M'))
