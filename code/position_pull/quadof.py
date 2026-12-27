# which quarter of the ZTF camera sees a place on the sky (main grid fields)
import csv,math,numpy as np
_F=[(int(r['field']),float(r['ra']),float(r['dec'])) for r in csv.DictReader(open('../../unrep/two/f61.csv'))]
_R=list(csv.DictReader(open('../../unrep/two/quadmap.csv'))); _r0=np.mean([float(r['ra']) for r in _R]); _d0=np.mean([float(r['dec']) for r in _R])
def tan(ra,dec,r0,d0):
    ra,dec,r0,d0=[np.radians(x) for x in(ra,dec,r0,d0)]; c=np.sin(d0)*np.sin(dec)+np.cos(d0)*np.cos(dec)*np.cos(ra-r0)
    return np.degrees(np.cos(dec)*np.sin(ra-r0)/c),np.degrees((np.cos(d0)*np.sin(dec)-np.sin(d0)*np.cos(dec)*np.cos(ra-r0))/c),c
_Q={(int(r['ccdid'])-1)*4+int(r['qid'])-1:tan(float(r['ra']),float(r['dec']),_r0,_d0)[:2] for r in _R}
_x,_y=_Q[20]
def _inv(x,y,r0,d0):
    x,y,r0,d0=[math.radians(v) for v in(x,y,r0,d0)]; r=math.hypot(x,y); c=math.atan(r); d=math.asin(math.cos(c)*math.sin(d0)+y*math.sin(c)*math.cos(d0)/r); return math.degrees(r0+math.atan2(x*math.sin(c),r*math.cos(d0)*math.cos(c)-y*math.sin(d0)*math.sin(c))),math.degrees(d)
_C=np.array([(f,)+_inv(-_x,-_y,a,d) for f,a,d in _F])
def quads(ra,dec):
    x,y,c=tan(ra,dec,_C[:,1],_C[:,2]); o=[]
    for i in np.where((c>.99)&(abs(x)<3.7)&(abs(y)<3.7))[0]:
        for q,(a,b) in _Q.items():
            if abs(x[i]-a)<.43 and abs(y[i]-b)<.43: o.append((int(_C[i,0]),q))
    return o
if __name__=='__main__':
    import json,collections
    D=json.load(open('../../unrep/two/qdet.json')); g=b=0
    for o,v in list(D.items())[:400]:
        if not v: continue
        t=collections.Counter(z[2] for z in v if z[2] is not None).most_common(1)[0][0]; s=[q for f,q in quads(v[0][3],v[0][4])]; g+=t in s; b+=t not in s
    print('right',g,'wrong',b)
