"""One entry per galaxy: group pairs whose positions lie within 1.5 arcsec, then count again."""
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
p=np.load("gal_pairs.npy"); a,d=np.radians(p[9]),np.radians(p[10])
X=np.column_stack([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)])
q=cKDTree(X).query_pairs(np.radians(1.5/3600),output_type="ndarray"); n=p.shape[1]
g=connected_components(coo_matrix((np.ones(len(q)),(q[:,0],q[:,1])),shape=(n,n)),directed=False)[1]
np.save("gal_group.npy",g); print("pairs",n,"galaxies",g.max()+1)
k=p[2]==0; r=(1+np.maximum(p[0],p[1]))/(1+np.minimum(p[0],p[1])); dis=k&(r>1.01)
print("clean pairs",k.sum(),"clean galaxies",len(np.unique(g[k])),"| disagree: pairs",dis.sum(),"galaxies",len(np.unique(g[dis])))
for nm,x in (("OII/Ha",6562.8/3728.5),("1.0121",1.0121),("1.3425",1.3425)):
    m=dis&(abs(np.log(r)-np.log(x))<np.log(1.004)); print(nm,"pairs",m.sum(),"galaxies",len(np.unique(g[m])))
    if nm=="OII/Ha":
        for u in np.unique(g[m]):
            w=np.where(k&(g==u))[0]
            if len(w)>1: print("  repeated:",[(round(float(p[0][i]),4),round(float(p[1][i]),4)) for i in w])
# why are they repeated: same DESI value or same SDSS value?
o=np.argsort(g,kind="stable"); s=g[o][1:]==g[o][:-1]; i,j=o[:-1][s],o[1:][s]
print("neighbours in a group: same DESI z %.3f, same SDSS z %.3f"%((p[0][i]==p[0][j]).mean(),(p[1][i]==p[1][j]).mean()))
rng=np.random.default_rng(20270101); w=rng.permutation(np.where(k)[0]); _,f=np.unique(g[w],return_index=True); keep=np.sort(w[f])
np.save("gal_pairs_one.npy",p[:,keep]); print("one clean pair per galaxy, drawn at random:",len(keep))
