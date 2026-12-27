import numpy as np,json,sys,collections
Z=np.load('ent.npz')['e']; M=json.load(open('ent.json')); c=np.load('../../data/cat.npy',mmap_mode='r'); N=np.load('../../data/names.npy',mmap_mode='r')
def load(tag):
    o=[]
    for g in(('ne','mb') if tag!='rest' else ('rn','rm')):
        for r in np.load(f'hits_{g}_{tag}.npy'):
            n,k=int(r[0]),int(r[1]); dl=r[2]; d=r[3:6]*206265; v=r[6:9]; hel=np.linalg.norm(r[9:12]); a,de=np.radians(Z[n,1:3]); e=np.array([-np.sin(a),np.cos(a),0]); b=np.array([-np.sin(de)*np.cos(a),-np.sin(de)*np.sin(a),np.cos(de)])
            u=np.array([np.cos(de)*np.cos(a),np.cos(de)*np.sin(a),np.sin(de)]); ca=np.clip((dl*dl+hel*hel-1)/(2*dl*hel),-1,1); ph=np.arccos(ca); t=np.tan(ph/2); H=c[k,6]; V=H+5*np.log10(dl*hel)-2.5*np.log10(.85*np.exp(-3.33*t**.63)+.15*np.exp(-1.87*t**1.22))
            o.append(dict(n=n,k=k,g=g,e=round(-d@e,2),nn=round(-d@b,2),dl=dl,r=hel,V=round(float(V),2),mag=Z[n,3],name=M[n][0],typ=M[n][1],src=M[n][2],rep=M[n][3],date=M[n][4],flt=M[n][5],inn=M[n][6],rock=N[k].decode()))
    return o
if __name__=='__main__':
    for tag in sys.argv[1:]:
        O=load(tag); s=np.array([np.hypot(x['e'],x['nn']) for x in O]); dm=np.array([x['mag']-x['V'] for x in O]); print(tag,len(O),'by distance',np.histogram(s,[0,2,4,6,8,10,12,14,16,18,20])[0],'mag ok',np.histogram(s[abs(dm)<1],[0,2,4,6,8,10,12,14,16,18,20])[0])
