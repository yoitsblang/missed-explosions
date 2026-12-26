# very soft X-ray sources that appeared or faded between the first eROSITA scan and the sum of three (DR2), whole western sky.  -> xs/xsoft.json
import csv,glob,math,json,numpy as np
K=1.074e12
def load(pat,cols):
    A=[];N=[]
    for f in sorted(glob.glob(pat)):
        for r in csv.DictReader(open(f),delimiter='\t'):
            try: A.append([float(r[k].strip() or 'nan') for k in cols]); N.append(r['IAUName'].strip())
            except Exception: pass
    X=np.array(A); X,ix=np.unique(X,axis=0,return_index=True); N=[N[i] for i in ix]; i=np.argsort(X[:,1],kind='stable'); return X[i],[N[k] for k in i]
X1,N1=load('ero/ra_*.tsv',('RA_ICRS','DE_ICRS','posErr','EXTLike','DetLike0','MLcts1','MLFlux1','MLctsP1','MLctsP2','MLctsP3','MLctsP4','MJD'))
X3,N3=load('ero3/ra_*.tsv',('RA_ICRS','DE_ICRS','posErr','ExtLike','DetLike0','MLcts1','MLExp1','MLctsP1','MLctsP2','MLctsP3','MLctsP4')); print(len(X1),len(X3))
def near(X,a,d,r):
    j,k=np.searchsorted(X[:,1],[d-r/3600,d+r/3600]); Y=X[j:k]; s=np.hypot((Y[:,0]-a)*math.cos(math.radians(d)),Y[:,1]-d)*3600; m=np.where(s<r)[0]
    return [(j+q,float(s[q])) for q in m[np.argsort(s[m])]]
b=np.nan_to_num(X3[:,7:11]); T=b.sum(1); H=b[:,2]+b[:,3]
S=np.where((X3[:,3]==0)&(X3[:,5]>=12)&(T>0)&(H<=np.maximum(.06*T,1.0))&(X3[:,4]>=15))[0]; print('soft in DR2',len(S)); R=[]
for i in S:
    z=X3[i]; p=near(X1,z[0],z[1],max(12,3*z[2])); c1=0;e1=z[6]/3;mj=None;s1=None;n1=''
    if p: y=X1[p[0][0]]; c1=y[5]; e1=y[5]/(y[6]*K) if y[6]>0 else z[6]/3; mj=y[11]; s1=p[0][1]; n1=N1[p[0][0]]
    e1=min(e1,.8*z[6]); early=c1/e1; late=max(0,z[5]-c1)/(z[6]-e1); sg=(late-early)/math.sqrt(max(c1,2)/e1**2+max(z[5]-c1,2)/(z[6]-e1)**2)
    R.append(dict(n=N3[i],ra=float(z[0]),dec=float(z[1]),err=float(z[2]),like=float(z[4]),c3=float(z[5]),exp3=float(z[6]),b=[round(float(x),1) for x in b[i]],n1=n1,s1=s1,c1=float(c1),exp1=float(e1),mjd1=mj and float(mj),early=float(early),late=float(late),sig=float(sg)))
json.dump(R,open('xs/xsoft.json','w'))
up=[r for r in R if r['sig']>=2.6 and r['late']>3*r['early']]; dn=[r for r in R if r['sig']<=-2.6 and r['early']>3*r['late']]
print('appeared',len(up),'faded',len(dn),'steady',len(R)-len(up)-len(dn)); print('of the appeared not in the first scan at all',sum(r['c1']==0 for r in up))
