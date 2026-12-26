import glob,json,numpy as np,sys
from fitsmin import hdus
Z={'uw1':18.95,'um2':18.54,'uw2':19.11,'uuu':19.36,'ubb':18.98,'uvv':17.88}; WL={'uw2':2055,'um2':2246,'uw1':2580,'uuu':3467,'ubb':4349,'uvv':5425}
def obs(f,ra,de,R=5):
    b=f[-13:-10]; S=np.zeros(4); mj=[]
    for H,d in hdus(f):
        if d is None or d.ndim!=2: continue
        cd=H['CDELT2']; x=H['CRPIX1']+(((ra-H['CRVAL1']+180)%360-180)*np.cos(np.radians(H['CRVAL2'])))/H['CDELT1']; y=H['CRPIX2']+(de-H['CRVAL2'])/cd
        Y,X=np.indices(d.shape); r=np.hypot(X+1-x,Y+1-y)*cd*3600; q=r<R; an=(r>12)&(r<30)
        if not (20<x<d.shape[1]-20 and 20<y<d.shape[0]-20) or d[an].mean()==0: continue
        v=d[an]; m=v.mean(); s=v.std(); v=v[abs(v-m)<3*s]; bg=v.mean(); S+=(d[q].sum(),bg*q.sum(),H['EXPOSURE'],1); mj.append(H['DATE-OBS'][:10])
    if not S[3]: return None
    n=S[0]-S[1]; e=np.sqrt(max(S[0],1)+(.03*S[1])**2); cr=n/S[2]; ec=e/S[2]; fl=10**(-.4*(Z[b]-23.9))*cr; ef=fl/cr*ec if cr else 10**(-.4*(Z[b]-23.9))*ec
    return b,mj[0],round(S[2]),round(fl,2),round(abs(ef),2)
if __name__=='__main__':
    ra,de=262.184041,25.549384; O=[]
    for f in sorted(glob.glob('swift/sw00013749*_sk.img.gz')):
        r=obs(f,ra,de)
        if r: O.append((f[8:19],)+r)
    json.dump(O,open('uv20.json','w'))
    for i in sorted({o[0] for o in O}): print(i,[o for o in O if o[0]==i][0][2],{o[1]:f'{o[4]}±{o[5]} ({o[3]}s)' for o in O if o[0]==i})
    for b in Z:
        L=[o for o in O if o[1]==b]; w=np.array([1/o[5]**2 for o in L]); f=np.array([o[4] for o in L]); print(b,WL[b],'mean flux %.2f ± %.2f µJy'%((f*w).sum()/w.sum(),w.sum()**-.5),'mag %.2f'%(23.9-2.5*np.log10((f*w).sum()/w.sum())))
